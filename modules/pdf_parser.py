import re

class PDFParser:
    def __init__(self):
        self.skills_keywords = [
            'python', 'java', 'javascript', 'typescript', 'c++', 'c', 'go', 'rust',
            'html', 'css',
            'react', 'angular', 'vue', 'next.js',
            'node.js', 'express', 'django', 'flask', 'spring', 'fastapi',
            'sql', 'mysql', 'postgres', 'sqlite', 'nosql', 'mongodb', 'redis',
            'aws', 'gcp', 'azure', 'docker', 'kubernetes', 'terraform', 'jenkins',
            'machine learning', 'artificial intelligence', 'deep learning', 'nlp',
            'data science', 'pandas', 'numpy', 'scikit-learn', 'pytorch', 'tensorflow',
            'project management', 'agile', 'scrum', 'ci/cd'
        ]
        self.heading_synonyms = {
            'education': ['education', 'academics', 'qualifications', 'education & certifications', 'education and certifications'],
            'experience': ['experience', 'work experience', 'professional experience', 'employment', 'career history'],
            'projects': ['projects', 'personal projects', 'academic projects', 'key projects', 'selected projects']
        }

    def parse_pdf(self, pdf_path):
        """Extract information from PDF resume"""
        text = self.extract_raw_text(pdf_path)
        
        # Extract basic information
        email = self._extract_email(text)
        name = self._extract_name(text)
        skills = self._extract_skills(text)
        education = self._extract_education(text)
        experience = self._extract_experience(text)
        projects = self._extract_projects(text)
        phone = self._extract_phone(text)
        
        return {
            'name': name,
            'email': email,
            'phone': phone,
            'skills': skills,
            'education': education,
            'experience': experience,
            'projects': projects
        }

    def _extract_email(self, text):
        """Extract email from text using regex"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(email_pattern, text)
        return match.group(0) if match else ''

    def _extract_name(self, text):
        """Extract name from the beginning of the resume"""
        lines = text.split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if line and not re.search(r'@|[0-9]', line):  # Avoid email/phone
                return line
        return ''

    def _extract_skills(self, text):
        """Extract skills based on keywords"""
        found_skills = []
        for skill in self.skills_keywords:
            if re.search(r'\b' + re.escape(skill) + r'\b', text.lower()):
                found_skills.append(skill)
        return found_skills

    def _extract_education(self, text):
        """Extract education information"""
        education_section = self._extract_section_any(text, 'education')
        return education_section

    def _extract_experience(self, text):
        """Extract work experience information"""
        experience_section = self._extract_section_any(text, 'experience')
        return experience_section

    def _extract_projects(self, text):
        """Extract projects information"""
        idx = self._find_project_start_index(text)
        if idx is not None:
            projects_section = text[idx:].strip()
        else:
            projects_section = self._extract_section_any(text, 'projects')
        return projects_section

    def _extract_section_any(self, text, section_key):
        """Extract a section using heading variants anchored at line starts, stopping at next heading line."""
        if not text:
            return ''
        proj_idx = self._find_project_start_index(text) if section_key != 'projects' else None
        variants = self.heading_synonyms.get(section_key, [section_key])
        # Build anchored regex for start headings (beginning of line, case-insensitive)
        start_headings = r"|".join([re.escape(v) for v in variants])
        start_pattern = re.compile(rf"(?im)^\s*(?:{start_headings})\b.*$", re.MULTILINE)
        # Build anchored regex for any headings to find the next section start
        all_heading_variants = []
        for k, vs in self.heading_synonyms.items():
            all_heading_variants.extend(vs)
        # Exclude current section variants from end candidates
        end_variants = [h for h in all_heading_variants if h.lower() not in [v.lower() for v in variants]]
        end_headings = r"|".join([re.escape(v) for v in end_variants]) if end_variants else ""
        end_pattern = re.compile(rf"(?im)^\s*(?:{end_headings})\b.*$", re.MULTILINE) if end_headings else None
        # Locate start at line-begin
        start_iter = list(start_pattern.finditer(text))
        if not start_iter:
            return ''
        start_match = start_iter[0]
        start_idx = start_match.start()
        # Find the next heading after start, anchored at line begins
        end_idx = None
        if end_pattern is not None:
            for m in end_pattern.finditer(text):
                if m.start() > start_idx:
                    end_idx = m.start()
                    break
        if proj_idx is not None and proj_idx > start_idx and (end_idx is None or proj_idx < end_idx):
            end_idx = proj_idx
        section = text[start_idx:end_idx] if end_idx is not None else text[start_idx:]
        return section.strip()

    def _find_project_start_index(self, text):
        if not text:
            return None
        variants = self.heading_synonyms.get('projects', ['projects', 'project'])
        head = r"|".join([re.escape(v) for v in variants])
        pattern = re.compile(rf"(?im)^\s*(?:{head})\b.*$", re.MULTILINE)
        m = pattern.search(text)
        if m:
            return m.start()
        word = re.search(r"(?i)\bproject(s)?\b", text)
        return word.start() if word else None

    def _extract_phone(self, text):
        """Extract a contact phone number from text using robust patterns"""
        normalized = re.sub(r'[\u00A0\s]+', ' ', text)
        patterns = [
            r"\+\d{1,3}[\s-]?\(?\d{2,4}\)?[\s-]?\d{3,4}[\s-]?\d{3,4}",
            r"\(\d{3}\)[\s-]?\d{3}[\s-]?\d{4}",
            r"\b\d{3}[\s-]?\d{3}[\s-]?\d{4}\b",
            r"\b\d{10}\b"
        ]
        for pat in patterns:
            m = re.search(pat, normalized)
            if m:
                return re.sub(r"[^+\d]", "", m.group(0))
        return ''

    def extract_raw_text(self, pdf_path):
        """Return raw text from the PDF for AI analysis"""
        try:
            from pdfminer.high_level import extract_text
            return extract_text(pdf_path)
        except Exception:
            try:
                # Try PyPDF2
                import PyPDF2
                text = ""
                with open(pdf_path, "rb") as f:
                    reader = PyPDF2.PdfReader(f)
                    for page in reader.pages:
                        text += (page.extract_text() or "") + "\n"
                return text.strip()
            except Exception:
                try:
                    # Try pypdf
                    import pypdf
                    text = ""
                    with open(pdf_path, "rb") as f:
                        reader = pypdf.PdfReader(f)
                        for page in reader.pages:
                            text += (page.extract_text() or "") + "\n"
                    return text.strip()
                except Exception:
                    # As a last resort, return an empty string to avoid crashing
                    return ""
