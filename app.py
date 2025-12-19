from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from werkzeug.exceptions import HTTPException
import os
import re

from dotenv import load_dotenv
from modules.ai_service import AIService
from modules.linkedin_scraper import LinkedInScraper
from modules.profile_analyzer import ProfileAnalyzer
from modules.recommendation_engine import RecommendationEngine
from modules.messaging_service import MessagingService
from modules.news_scraper import NewsScraper
from modules.section_analyzer import analyze_sections

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# Load environment variables (explicit .env path at project root)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/companies')
def companies():
    return render_template('companies.html')

@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

@app.route('/tech-feed')
def tech_feed():
    try:
        scraper = NewsScraper()
        items_by_topic = scraper.fetch_kdnuggets_top_by_topic()
        return render_template('tech_feed.html', items=items_by_topic)
    except Exception as e:
        return render_template('tech_feed.html', items=[], error=str(e))

@app.route('/chatbot/analyze', methods=['POST'])
def chatbot_analyze():
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file part'}), 400
        jd_text = request.form.get('jd', '').strip()
        if not jd_text:
            return jsonify({'success': False, 'error': 'Job Description (JD) is required'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No selected file'}), 400
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        from modules.pdf_parser import PDFParser
        parser = PDFParser()
        profile_text = parser.extract_raw_text(filepath)

        ai = AIService()
        result_text = ai.analyze_profile_vs_jd(profile_text, jd_text)
        sim = ai.compute_similarity(profile_text, jd_text)
        resume_example = None
        if sim.get('score_pct', 0) < 49:
            resume_example = ai.build_resume_example(jd_text)

        os.remove(filepath)

        return jsonify({'success': True, 'result': result_text, 'score_pct': sim.get('score_pct', 0), 'resume_example_html': resume_example})
    except Exception as e:
        if isinstance(e, HTTPException):
            return jsonify({'success': False, 'error': e.description}), e.code
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/submit_form', methods=['POST'])
def submit_form():
    try:
        form_data = {
            'name': request.form.get('name'),
            'email': request.form.get('email'),
            'skills': request.form.get('skills').split(','),
            'experience': request.form.get('experience'),
            'education': request.form.get('education'),
            'projects': request.form.get('projects'),
            'job_profile': request.form.get('job_profile')
        }
        
        analyzer = ProfileAnalyzer()
        rating = analyzer.analyze_profile(form_data)
        
        recommendation_engine = RecommendationEngine()
        recommendations = recommendation_engine.get_recommendations(form_data, rating)
        
        # Build JD proxy terms from job profile config for section analysis
        job_cfg = analyzer.job_profiles.get(rating['job_profile'], {})
        jd_terms = {
            'required_skills': job_cfg.get('required_skills', []),
            'experience_keywords': job_cfg.get('experience_keywords', job_cfg.get('required_skills', [])),
            'project_keywords': job_cfg.get('project_keywords', job_cfg.get('required_skills', [])),
        }
        section_analysis = analyze_sections(form_data, jd_terms)
        
        return jsonify({
            'success': True,
            'rating': rating,
            'recommendations': recommendations,
            'section_analysis': section_analysis
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/upload_pdf', methods=['POST'])
def upload_pdf():
    if 'pdf' not in request.files:
        return jsonify({'success': False, 'error': 'No file uploaded'})
    
    file = request.files['pdf']
    job_profile = request.form.get('job_profile')
    
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'})
    
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            from modules.pdf_parser import PDFParser
            pdf_parser = PDFParser()
            profile_data = pdf_parser.parse_pdf(filepath)
            profile_data['job_profile'] = job_profile
            # Derive skills from text if empty
            if not profile_data.get('skills'):
                analyzer_tmp = ProfileAnalyzer()
                req_skills = analyzer_tmp.job_profiles.get(job_profile, {}).get('required_skills', [])
                text_blob = f"{profile_data.get('experience','')} {profile_data.get('projects','')}".lower()
                derived = []
                for s in req_skills:
                    if re.search(r'\b' + re.escape(s.lower()) + r'\b', text_blob):
                        derived.append(s)
                profile_data['skills'] = derived
            
            analyzer = ProfileAnalyzer()
            rating = analyzer.analyze_profile(profile_data)
            
            recommendation_engine = RecommendationEngine()
            recommendations = recommendation_engine.get_recommendations(profile_data, rating)
            
            job_cfg = analyzer.job_profiles.get(rating['job_profile'], {})
            jd_terms = {
                'required_skills': job_cfg.get('required_skills', []),
                'experience_keywords': job_cfg.get('experience_keywords', job_cfg.get('required_skills', [])),
                'project_keywords': job_cfg.get('project_keywords', job_cfg.get('required_skills', [])),
            }
            section_analysis = analyze_sections(profile_data, jd_terms)

            # Send backend-only guidance message if phone found
            try:
                phone = profile_data.get('phone')
                if phone:
                    template_url = f"{request.host_url}static/templates/{job_profile}.md"
                    msg_service = MessagingService()
                    msg_service.send_resume_guidance(phone, job_profile, template_url)
            except Exception:
                pass


            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'rating': rating,
                'recommendations': recommendations,
                'section_analysis': section_analysis,
                
            })
        except Exception as e:
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'success': False, 'error': str(e)})

@app.route('/linkedin_profile', methods=['POST'])
def linkedin_profile():
    linkedin_url = request.form.get('linkedin_url')
    job_profile = request.form.get('job_profile')
    
    if not linkedin_url:
        return jsonify({'success': False, 'error': 'LinkedIn URL is required'})
    
    try:
        scraper = LinkedInScraper()
        profile_data = scraper.scrape_profile(linkedin_url)
        profile_data['job_profile'] = job_profile
        
        analyzer = ProfileAnalyzer()
        rating = analyzer.analyze_profile(profile_data)
        
        recommendation_engine = RecommendationEngine()
        recommendations = recommendation_engine.get_recommendations(profile_data, rating)
        
        job_cfg = analyzer.job_profiles.get(rating['job_profile'], {})
        jd_terms = {
            'required_skills': job_cfg.get('required_skills', []),
            'experience_keywords': job_cfg.get('experience_keywords', job_cfg.get('required_skills', [])),
            'project_keywords': job_cfg.get('project_keywords', job_cfg.get('required_skills', [])),
        }
        section_analysis = analyze_sections(profile_data, jd_terms)
        
        return jsonify({
            'success': True,
            'rating': rating,
            'recommendations': recommendations,
            'section_analysis': section_analysis
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.errorhandler(HTTPException)
def handle_http_exception(e):
    return jsonify({'success': False, 'error': e.description}), e.code

@app.errorhandler(Exception)
def handle_exception(e):
    return jsonify({'success': False, 'error': str(e)}), 500



if __name__ == '__main__':
    app.run(debug=True, port=5001)
