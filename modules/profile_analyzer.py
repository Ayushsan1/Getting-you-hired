class ProfileAnalyzer:
    def __init__(self):
        self.job_profiles = {
            'software_developer': {
                'required_skills': [
                    'python', 'java', 'javascript', 'html', 'css', 'sql',
                    'git', 'algorithms', 'data structures'
                ],
                'project_keywords': [
                    'web app', 'frontend', 'backend', 'full stack', 'api',
                    'microservice', 'performance', 'scalability', 'deployment',
                    'testing', 'integration', 'authentication', 'authorization'
                ],
                'weights': {
                    'skills': 0.4,
                    'experience': 0.3,
                    'projects': 0.2,
                    'education': 0.1
                }
            },
            'data_scientist': {
                'required_skills': [
                    'python', 'r', 'sql', 'machine learning', 'statistics',
                    'data visualization', 'deep learning', 'numpy', 'pandas',
                    'scikit-learn', 'tensorflow', 'pytorch', 'big data',
                    'data mining', 'nlp', 'computer vision'
                ],
                'experience_keywords': [
                    'data scientist', 'machine learning', 'data analysis',
                    'statistical analysis', 'predictive modeling', 'deep learning',
                    'natural language processing', 'computer vision', 'data mining',
                    'feature engineering', 'model deployment', 'a/b testing'
                ],
                'project_keywords': [
                    'machine learning', 'deep learning', 'neural networks',
                    'data analysis', 'prediction', 'classification', 'regression',
                    'clustering', 'nlp', 'computer vision', 'time series',
                    'recommendation system'
                ],
                'weights': {
                    'skills': 0.35,
                    'experience': 0.25,
                    'projects': 0.25,
                    'education': 0.15
                }
            },
            'devops_engineer': {
                'required_skills': [
                    'docker', 'kubernetes', 'aws', 'jenkins', 'terraform',
                    'linux', 'python', 'shell scripting', 'ci/cd'
                ],
                'project_keywords': [
                    'pipeline', 'ci/cd', 'infrastructure as code', 'iac',
                    'monitoring', 'observability', 'deployment', 'automation',
                    'containerization', 'orchestration', 'scalability'
                ],
                'weights': {
                    'skills': 0.35,
                    'experience': 0.3,
                    'projects': 0.25,
                    'education': 0.1
                }
            },
             'data_analyst': {
                 'required_skills': [
                     'sql', 'excel', 'python', 'data visualization', 'tableau',
                     'power bi', 'analytics', 'statistics', 'dashboarding', 'reporting'
                 ],
                 'project_keywords': [
                     'dashboard', 'report', 'data pipeline', 'etl', 'kpi',
                     'visualization', 'insights', 'analysis', 'segmentation',
                     'forecast', 'trend','Prediction', 'model'
                 ],
                 'weights': {
                     'skills': 0.35,
                     'experience': 0.3,
                     'projects': 0.2,
                     'education': 0.15
                 }
             }
        }

    def analyze_profile(self, profile_data):
        """
        Analyze profile and return rating based on job profile
        """
        job_profile = profile_data.get('job_profile', 'software_developer')
        if job_profile not in self.job_profiles:
            job_profile = 'software_developer'  # default to software developer
            
        profile_scores = {
            'skills': self._analyze_skills(profile_data['skills'], job_profile),
            'experience': self._analyze_experience(profile_data['experience'], job_profile),
            'projects': self._analyze_projects(profile_data['projects'], job_profile),
            'education': self._analyze_education(profile_data['education'], job_profile)
        }
        
        # Calculate weighted average
        weights = self.job_profiles[job_profile]['weights']
        final_score = sum(score * weights[category] 
                         for category, score in profile_scores.items())
        
        # Convert to percentage and round to 2 decimal places
        final_score = round(final_score * 100, 2)
        
        return {
            'overall_score': final_score,
            'category_scores': profile_scores,
            'job_profile': job_profile
        }

    def _analyze_skills(self, skills, job_profile):
        """Analyze skills match with required skills for job profile"""
        if not skills:
            return 0
            
        required_skills = set(skill.lower() for skill in self.job_profiles[job_profile]['required_skills'])
        user_skills = set(skill.lower() for skill in skills)
        
        # Calculate skill match ratio
        if not required_skills:
            return 0
            
        matches = len(required_skills.intersection(user_skills))
        score = matches / len(required_skills)
        
        # Bonus points for additional relevant skills
        bonus_skills = len(user_skills - required_skills) * 0.05
        score = min(score + bonus_skills, 1.0)
        
        return score

    def _analyze_experience(self, experience, job_profile):
        """Analyze work experience relevance"""
        if not experience:
            return 0
            
        if job_profile == 'data_scientist':
            # Handle both structured lists and plain text
            if isinstance(experience, list) and experience and isinstance(experience[0], dict):
                score = 0
                max_score = 0
                keywords = self.job_profiles[job_profile]['experience_keywords']
                
                for exp in experience:
                    title_score = 0
                    title = (exp.get('title', '')).lower()
                    if 'senior' in title or 'lead' in title:
                        title_score = 0.3
                    elif 'data scientist' in title:
                        title_score = 0.25
                    elif 'machine learning' in title or 'ml' in title:
                        title_score = 0.2
                    elif 'data' in title and ('analyst' in title or 'engineer' in title):
                        title_score = 0.15
                    
                    desc_text = ' '.join(exp.get('description', [])).lower()
                    keyword_matches = sum(1 for keyword in keywords if keyword in desc_text)
                    desc_score = min(keyword_matches / len(keywords), 0.7)
                    
                    exp_score = title_score + desc_score
                    score += exp_score
                    max_score += 1
                
                return min(score / max_score if max_score > 0 else 0, 1.0)
            else:
                # Fallback: treat as plain text
                exp_text = str(experience).lower()
                keywords = self.job_profiles[job_profile]['experience_keywords']
                keyword_matches = sum(1 for keyword in keywords if keyword in exp_text)
                return min(keyword_matches / max(len(keywords), 1), 1.0)
        else:
            exp_text = str(experience).lower()
            required_skills = self.job_profiles[job_profile]['required_skills']
            skill_mentions = sum(1 for skill in required_skills 
                               if skill.lower() in exp_text)
            return min(skill_mentions / len(required_skills), 1.0)

    def _analyze_projects(self, projects, job_profile):
        """Analyze projects relevance"""
        if not projects:
            return 0
            
        if job_profile == 'data_scientist':
            if isinstance(projects, list) and projects and isinstance(projects[0], dict):
                score = 0
                max_score = 0
                keywords = self.job_profiles[job_profile]['project_keywords']
                
                for project in projects:
                    proj_text = (project.get('name', '') + ' ' + project.get('description', '')).lower()
                    keyword_matches = sum(1 for keyword in keywords if keyword in proj_text)
                    keyword_score = min(keyword_matches / len(keywords), 0.6)
                    
                    tech_score = 0
                    tech_keywords = ['python', 'r', 'tensorflow', 'pytorch', 'scikit-learn']
                    technologies = [t.lower() for t in project.get('technologies', [])]
                    tech_matches = sum(1 for tech in tech_keywords if tech in technologies)
                    tech_score = min(tech_matches / len(tech_keywords), 0.4)
                    
                    proj_score = keyword_score + tech_score
                    score += proj_score
                    max_score += 1
                
                return min(score / max_score if max_score > 0 else 0, 1.0)
            else:
                # Fallback: treat as plain text
                projects_text = str(projects).lower()
                keywords = self.job_profiles[job_profile]['project_keywords']
                keyword_matches = sum(1 for keyword in keywords if keyword in projects_text)
                return min(keyword_matches / max(len(keywords), 1), 1.0)
        else:
            projects_text = str(projects).lower()
            required_skills = self.job_profiles[job_profile]['required_skills']
            skill_mentions = sum(1 for skill in required_skills 
                               if skill.lower() in projects_text)
            return min(skill_mentions / len(required_skills), 1.0)

    def _analyze_education(self, education, job_profile):
        """Analyze education background"""
        if not education:
            return 0
            
        score = 0
        
        relevant_keywords = {
            'software_developer': [
                'computer science', 'software engineering', 'information technology',
                'computer engineering'
            ],
            'data_scientist': [
                'data science', 'machine learning', 'artificial intelligence',
                'statistics', 'mathematics', 'computer science', 'analytics'
            ],
            'devops_engineer': [
                'computer science', 'information technology', 'system administration',
                'cloud computing'
            ],
            'data_analyst': [
                'statistics', 'mathematics', 'economics', 'business analytics',
                'data analytics', 'information systems'
            ]
        }
        degree_scores = {
            'ph.d.': 1.0,
            'm.s.': 0.8,
            'b.s.': 0.6,
            'msc': 0.8,
            'ms': 0.8,
            'bsc': 0.6,
            'b.tech': 0.6,
            'btech': 0.6
        }
        
        keywords = relevant_keywords.get(job_profile, relevant_keywords['software_developer'])
        
        if isinstance(education, list) and education and isinstance(education[0], dict):
            for edu in education:
                degree_score = 0
                degree_lower = (edu.get('degree', '')).lower()
                for degree_type, score_value in degree_scores.items():
                    if degree_type in degree_lower:
                        degree_score = score_value
                        break
                
                edu_text = (edu.get('degree', '') + ' ' + edu.get('school', '')).lower()
                keyword_matches = sum(1 for keyword in keywords if keyword in edu_text)
                field_score = min(keyword_matches / len(keywords), 1.0)
                
                edu_score = (degree_score * 0.6) + (field_score * 0.4)
                score = max(score, edu_score)
            return score
        else:
            # Fallback: treat as plain text
            edu_text = str(education).lower()
            degree_score = 0
            for degree_type, score_value in degree_scores.items():
                if degree_type in edu_text:
                    degree_score = max(degree_score, score_value)
            keyword_matches = sum(1 for keyword in keywords if keyword in edu_text)
            field_score = min(keyword_matches / len(keywords), 1.0)
            return (degree_score * 0.6) + (field_score * 0.4)
