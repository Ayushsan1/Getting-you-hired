import hashlib
import random

class LinkedInScraper:
    def __init__(self):
        self.data_science_skills = [
            'Python', 'R', 'SQL', 'Machine Learning', 'Deep Learning',
            'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas', 'NumPy',
            'Data Visualization', 'Statistical Analysis', 'A/B Testing',
            'Big Data', 'Spark', 'Natural Language Processing',
            'Computer Vision', 'Time Series Analysis', 'Feature Engineering',
            'Data Mining', 'Tableau', 'Power BI', 'AWS', 'Azure ML'
        ]
        
        self.data_science_companies = [
            'Google AI', 'Microsoft Research', 'Amazon Science',
            'Facebook AI Research', 'IBM Research', 'DeepMind',
            'OpenAI', 'Netflix', 'Uber AI Labs', 'Apple ML',
            'Intel AI', 'NVIDIA AI', 'Salesforce Einstein',
            'Twitter', 'LinkedIn AI'
        ]
        
        self.data_science_projects = [
            {
                'name': 'Customer Churn Prediction',
                'description': 'Developed ML models to predict customer churn with 85% accuracy',
                'technologies': ['Python', 'Scikit-learn', 'XGBoost']
            },
            {
                'name': 'NLP-based Sentiment Analysis',
                'description': 'Built deep learning model for real-time sentiment analysis',
                'technologies': ['Python', 'TensorFlow', 'BERT']
            },
            {
                'name': 'Computer Vision for Quality Control',
                'description': 'Implemented CV system for manufacturing defect detection',
                'technologies': ['Python', 'PyTorch', 'OpenCV']
            },
            {
                'name': 'Recommendation Engine',
                'description': 'Created collaborative filtering system for product recommendations',
                'technologies': ['Python', 'Spark', 'AWS']
            },
            {
                'name': 'Time Series Forecasting',
                'description': 'Developed models for sales forecasting using LSTM networks',
                'technologies': ['Python', 'Keras', 'Prophet']
            }
        ]
        
        self.universities = [
            'Stanford University',
            'MIT',
            'UC Berkeley',
            'Carnegie Mellon University',
            'Georgia Tech',
            'University of Washington',
            'University of Illinois',
            'University of Michigan',
            'Cornell University',
            'Columbia University'
            'Delhi Skill and Entrepreneurship University'
            'DSEU'
        ]

    def scrape_profile(self, linkedin_url):
        """
        Generate varied mock profile data based on URL hash
        """
        # Use URL hash to generate consistent but varied data
        url_hash = int(hashlib.md5(linkedin_url.encode()).hexdigest(), 16)
        random.seed(url_hash)
        
        # Generate varied number of skills
        num_skills = random.randint(8, 15)
        skills = random.sample(self.data_science_skills, num_skills)
        
        # Generate varied experience
        num_experiences = random.randint(2, 4)
        experience = []
        for i in range(num_experiences):
            company = random.choice(self.data_science_companies)
            years = random.randint(1, 5)
            
            # Vary titles and responsibilities based on experience level
            if i == 0:  # Current role
                if random.random() < 0.3:
                    title = f"Senior Data Scientist at {company}"
                    level = "senior"
                else:
                    title = f"Data Scientist at {company}"
                    level = "mid"
            else:
                if random.random() < 0.4:
                    title = f"Data Analyst at {company}"
                    level = "junior"
                else:
                    title = f"Machine Learning Engineer at {company}"
                    level = "mid"
            
            # Generate relevant descriptions based on level
            descriptions = self._generate_experience_descriptions(level)
            
            experience.append({
                'title': title,
                'company': company,
                'years': years,
                'description': descriptions
            })
        
        # Generate varied projects
        num_projects = random.randint(2, 4)
        projects = random.sample(self.data_science_projects, num_projects)
        
        # Generate education background
        education = []
        degrees = []
        
        # Randomly decide highest degree
        r = random.random()
        if r < 0.2:  # 20% chance of PhD
            degrees = ['Ph.D. in Data Science', 'M.S. in Computer Science', 'B.S. in Statistics']
        elif r < 0.6:  # 40% chance of Masters
            degrees = ['M.S. in Data Science', 'B.S. in Computer Science']
        else:  # 40% chance of Bachelors only
            degrees = ['B.S. in Data Science']
        
        for degree in degrees:
            education.append({
                'degree': degree,
                'school': random.choice(self.universities),
                'year': 2015 + random.randint(0, 8)
            })
        
        return {
            'skills': skills,
            'experience': experience,
            'projects': projects,
            'education': education,
            'job_profile': 'data_scientist'  # Since we're focusing on data scientist profiles
        }

    def _generate_experience_descriptions(self, level):
        """Generate relevant experience descriptions based on seniority level"""
        descriptions = []
        
        if level == "senior":
            descriptions.extend([
                "Led a team of data scientists in developing and deploying machine learning models",
                "Architected end-to-end ML pipeline for real-time predictions",
                "Mentored junior data scientists and established best practices",
                "Collaborated with stakeholders to define project scope and success metrics"
            ])
        elif level == "mid":
            descriptions.extend([
                "Developed and deployed machine learning models for production",
                "Conducted A/B tests to validate model performance",
                "Collaborated with cross-functional teams to implement ML solutions",
                "Optimized existing models to improve accuracy by 25%"
            ])
        else:  # junior
            descriptions.extend([
                "Performed data cleaning and feature engineering",
                "Assisted in model development and validation",
                "Created data visualizations and reports",
                "Conducted exploratory data analysis"
            ])
        
        # Randomly select 2-3 descriptions
        return random.sample(descriptions, random.randint(2, 3))