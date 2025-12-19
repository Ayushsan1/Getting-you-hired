# Resume Analyzer and Career Recommendation System

This project is a web-based application that analyzes resumes and provides career recommendations based on the user's profile and target job role. The system supports multiple input methods including form-based input, PDF resume upload, and LinkedIn profile analysis.

## Features

- Multiple input methods:
  - Form-based resume information
  - PDF resume upload and parsing
  - LinkedIn profile analysis
- Profile analysis based on target job role
- Skill gap analysis
- Personalized recommendations for improvement
- Score-based profile evaluation
- Modern and responsive web interface

## Supported Job Profiles

- Software Developer
- Data Scientist
- DevOps Engineer

## Prerequisites

- Python 3.7+
- pip (Python package installer)
- Virtual environment (recommended)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd resume-analyzer
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your LinkedIn API credentials:
```
LINKEDIN_API_KEY=your_api_key
LINKEDIN_API_SECRET=your_api_secret
```

## Running the Application

1. Start the Flask development server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

1. Choose your preferred input method:
   - Fill out the form with your resume information
   - Upload a PDF resume
   - Provide your LinkedIn profile URL

2. Select your target job profile from the available options

3. Submit your information for analysis

4. Review your profile score and personalized recommendations

## Project Structure

```
resume-analyzer/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .env                  # Environment variables (create this)
├── modules/
│   ├── pdf_parser.py         # PDF resume parsing module
│   ├── linkedin_scraper.py   # LinkedIn profile scraping module
│   ├── profile_analyzer.py   # Profile analysis module
│   └── recommendation_engine.py  # Recommendation generation module
├── templates/
│   └── index.html        # Web interface template
└── uploads/              # Temporary storage for uploaded files
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Flask web framework
- Bootstrap for UI components
- PDFMiner for PDF parsing
- LinkedIn API for profile integration