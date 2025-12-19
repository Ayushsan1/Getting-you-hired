class RecommendationEngine:
    def __init__(self):
        self.job_profile_recommendations = {
            'software_developer': {
                'skills': {
                    'python': [
                        'Free course: Python for Everybody — https://www.freecodecamp.org/learn/python/',
                        'Tutorial: Real Python — https://realpython.com/learning-paths/',
                        'Practice algorithmic problems (LeetCode, Hackerrank)',
                        'Build REST APIs with Flask or FastAPI',
                        'Write unit tests and improve code quality'
                    ],
                    'javascript': [
                        'Free course: freeCodeCamp JavaScript — https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/',
                        'Guide: MDN Web Docs JavaScript — https://developer.mozilla.org/docs/Web/JavaScript',
                        'Build a React or Vue project',
                        'Learn modern ES6+ features and async patterns',
                        'Write tests using Jest or Vitest'
                    ],
                    'data_structures': [
                        'Free course: Algorithms on Khan Academy — https://www.khanacademy.org/computing/computer-science/algorithms',
                        'Curriculum: MIT OpenCourseWare — https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/',
                        'Review arrays, linked lists, trees, graphs, and hash maps',
                        'Practice time-space complexity analysis',
                        'Implement common algorithms from scratch'
                    ]
                },
                'projects': [
                    'Build a full-stack app with authentication',
                    'Create a personal portfolio website with projects',
                    'Contribute to open-source projects'
                ],
                'experience': [
                    'Participate in coding competitions (e.g., Codeforces, LeetCode contests)',
                    'Find internships or freelance gigs to gain practical experience',
                    'Review system design basics'
                ]
            },
            'data_scientist': {
                'skills': {
                    'python': [
                        'Free micro-course: Kaggle Learn Pandas — https://www.kaggle.com/learn/pandas',
                        'Free micro-course: Kaggle Learn NumPy — https://www.kaggle.com/learn/numpy',
                        'Complete data science projects using pandas and numpy',
                        'Build machine learning models using scikit-learn',
                        'Create data visualizations using matplotlib and seaborn'
                    ],
                    'machine_learning': [
                        'Free course: Google Machine Learning Crash Course — https://developers.google.com/machine-learning/crash-course',
                        'Free course: fast.ai Practical Deep Learning — https://course.fast.ai/',
                        'Participate in Kaggle competitions',
                        'Implement various ML algorithms from scratch',
                        'Complete the Deep Learning specialization on Coursera'
                    ],
                    'statistics': [
                        'Free course: Khan Academy Statistics and Probability — https://www.khanacademy.org/math/statistics-probability',
                        'Free resource: StatQuest video guide — https://statquest.org/video-links/',
                        'Practice statistical analysis with real-world datasets',
                        'Complete Statistics with Python specialization'
                    ]
                },
                'projects': [
                    'Build an end-to-end machine learning project',
                    'Create a data visualization dashboard',
                    'Develop a predictive analytics solution'
                ],
                'experience': [
                    'Participate in data science competitions',
                    'Contribute to data science open-source projects',
                    'Write technical blog posts about data science'
                ]
            },
            'devops_engineer': {
                'skills': {
                    'docker': [
                        'Free tutorial: Docker Get Started — https://docs.docker.com/get-started/',
                        'Interactive lab: Play with Docker — https://labs.play-with-docker.com/',
                        'Build and deploy containerized applications',
                        'Create efficient Dockerfiles and compose files',
                        'Complete Docker certification'
                    ],
                    'kubernetes': [
                        'Tutorial: Kubernetes Basics — https://kubernetes.io/docs/tutorials/kubernetes-basics/',
                        'Tutorials: Kubernetes official docs — https://kubernetes.io/docs/tutorials/',
                        'Set up a Kubernetes cluster from scratch',
                        'Deploy applications on Kubernetes',
                        'Complete Kubernetes certification (CKA)'
                    ],
                    'ci_cd': [
                        'Guide: GitHub Actions — https://docs.github.com/actions',
                        'Guide: GitLab CI/CD — https://docs.gitlab.com/ee/ci/',
                        'Set up CI/CD pipelines using Jenkins or GitLab',
                        'Automate deployment processes',
                        'Implement infrastructure as code using Terraform'
                    ]
                },
                'projects': [
                    'Create an automated deployment pipeline',
                    'Set up monitoring and logging infrastructure',
                    'Implement infrastructure as code for cloud resources'
                ],
                'experience': [
                    'Deploy and manage cloud infrastructure',
                    'Implement security best practices',
                    'Optimize application performance'
                ]
            },
            'data_analyst': {
                'skills': {
                    'sql': [
                        'Interactive: SQLBolt — https://sqlbolt.com/',
                        'Tutorial: Mode SQL Tutorial — https://mode.com/sql-tutorial/',
                        'Free micro-course: Kaggle Learn SQL — https://www.kaggle.com/learn/sql',
                        'Practice complex SQL queries and window functions',
                        'Complete a SQL certification (e.g., Mode, Khan Academy, DataCamp)',
                        'Optimize queries and learn indexing on real datasets'
                    ],
                    'excel': [
                        'Microsoft Learn: Excel — https://learn.microsoft.com/training/browse/?products=excel',
                        'Tutorial: Excel Easy — https://www.excel-easy.com/',
                        'Master pivot tables, VLOOKUP/XLOOKUP, and Power Query',
                        'Build dynamic dashboards with charts and slicers',
                        'Automate reporting with macros or Office Scripts'
                    ],
                    'data_visualization': [
                        'Microsoft Learn: Power BI — https://learn.microsoft.com/training/powerplatform/power-bi/',
                        'Tableau: Free training videos — https://www.tableau.com/learn/training',
                        'Free course: freeCodeCamp Data Visualization with D3 — https://www.freecodecamp.org/learn/data-visualization/',
                        'Create dashboards in Tableau or Power BI',
                        'Tell compelling data stories with clear visuals',
                        'Follow best practices from Storytelling with Data'
                    ],
                    'python': [
                        'Free course: freeCodeCamp Data Analysis with Python — https://www.freecodecamp.org/learn/data-analysis-with-python/',
                        'Free micro-course: Kaggle Learn Pandas — https://www.kaggle.com/learn/pandas',
                        'Use pandas for data cleaning and analysis',
                        'Automate recurring reporting tasks',
                        'Build small ETL scripts to process CSV/Excel files'
                    ],
                    'statistics': [
                        'Free course: Khan Academy Statistics and Probability — https://www.khanacademy.org/math/statistics-probability',
                        'Free resource: StatQuest video guide — https://statquest.org/video-links/',
                        'Review descriptive stats, hypothesis testing, and confidence intervals',
                        'Apply A/B testing frameworks to real scenarios',
                        'Learn regression and time-series basics for business forecasting'
                    ]
                },
                'projects': [
                    'Build a KPI dashboard for a business domain (sales, ops, marketing)',
                    'Analyze a public dataset and publish a data story',
                    'Create a data cleaning pipeline and documentation for reproducibility'
                ],
                'experience': [
                    'Shadow a reporting cycle and automate one manual step',
                    'Contribute to a community dataset analysis and share insights',
                    'Take on a freelance dashboard/reporting project'
                ]
            }
        }

    def get_recommendations(self, profile_data, profile_rating):
        """
        Generate recommendations based on profile analysis and job requirements,
        ensuring at least one course/resource link is included when available.
        """
        job_profile = profile_data.get('job_profile', 'software_developer')
        if job_profile not in self.job_profile_recommendations:
            job_profile = 'software_developer'  # default

        category_scores = profile_rating['category_scores']
        
        # Find the weakest areas
        sorted_scores = sorted(category_scores.items(), key=lambda x: x[1])
        weakest_areas = sorted_scores[:2]  # Get the two weakest areas
        
        # Collect skill recommendations and extract course/resource links
        skill_recs_missing = self._get_skill_recommendations(job_profile, profile_data.get('skills', []))
        course_links = [r for r in skill_recs_missing if 'http' in r]
        
        ordered = []
        # Prefer to include one course/resource link first if available
        if course_links:
            ordered.append(course_links[0])
        
        # Add recommendations by weakest areas
        for area, _score in weakest_areas:
            if area == 'skills':
                ordered.extend(skill_recs_missing)
            elif area == 'projects':
                ordered.extend(self._get_project_recommendations(job_profile))
            elif area == 'experience':
                ordered.extend(self._get_experience_recommendations(job_profile))
        
        # De-duplicate while preserving order
        seen = set()
        deduped = []
        for item in ordered:
            if item not in seen:
                deduped.append(item)
                seen.add(item)
        
        # Guarantee at least one course link in the final 3 if available
        final = deduped[:3]
        if not any('http' in r for r in final) and course_links:
            # Replace the last item with a course link for visibility
            if final:
                final[-1] = course_links[0]
            else:
                final.append(course_links[0])
        
        return final

    def _get_skill_recommendations(self, job_profile, current_skills):
        """Get recommendations for improving skills"""
        profile_skills = self.job_profile_recommendations[job_profile]['skills']
        current_skills_lower = [skill.lower() for skill in current_skills]
        
        recommendations = []
        for skill, skill_recs in profile_skills.items():
            if skill not in current_skills_lower:
                recommendations.extend(skill_recs)
        
        return recommendations

    def _get_project_recommendations(self, job_profile):
        """Get recommendations for project improvements"""
        return self.job_profile_recommendations[job_profile]['projects']

    def _get_experience_recommendations(self, job_profile):
        """Get recommendations for gaining relevant experience"""
        return self.job_profile_recommendations[job_profile]['experience']