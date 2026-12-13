
from django.http import JsonResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

import fitz
import re
from docx import Document


# HOME API
def home(request):
    return JsonResponse({
        "message": "Welcome to ResumePulse AI!",
        "status": "Backend connected successfully"
    })


# EXTRACT TEXT FROM PDF
def extract_pdf_text(file):
    pdf = fitz.open(stream=file.read(), filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text


# EXTRACT TEXT FROM DOCX
def extract_docx_text(file):
    document = Document(file)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


# SKILL DETECTION

def extract_skills(text):

    skills_list = [
        # Programming Languages
        "Python", "Java", "C", "C++", "C#", "JavaScript",
        "TypeScript", "PHP", "Ruby", "Go", "R", "Kotlin",
        "Swift",

        # Web Development
        "HTML", "CSS", "React", "Angular", "Vue.js",
        "Node.js", "Express.js", "Django", "Flask",
        "FastAPI", "Next.js", "Bootstrap", "Tailwind CSS",
        "REST API",

        # Databases
        "SQL", "MySQL", "PostgreSQL", "MongoDB",
        "SQLite", "Oracle", "Firebase", "Redis",

        # AI and Data Science
        "Machine Learning", "Artificial Intelligence",
        "Deep Learning", "Data Science", "Data Analytics",
        "Natural Language Processing", "Computer Vision",
        "TensorFlow", "PyTorch", "Pandas", "NumPy",
        "Scikit-learn",

        # Computer Science
        "Data Structures", "Algorithms", "Object Oriented Programming",
        "Operating Systems", "Computer Networks",
        "Cybersecurity", "Cloud Computing",

        # Tools and Platforms
        "Git", "GitHub", "GitLab", "VS Code",
        "Linux", "Windows", "Docker", "Kubernetes",
        "AWS", "Microsoft Azure", "Google Cloud",
        "Jupyter Notebook", "Postman",

        # Software Development and Testing
        "Agile", "Scrum", "Software Development",
        "Software Testing", "Unit Testing",
        "Debugging", "CI/CD",

        # Design and Business Tools
        "Excel", "Power BI", "Tableau", "Figma",
        "Canva", "Microsoft Office",

        # Professional Skills
        "Communication", "Teamwork", "Problem Solving",
        "Leadership", "Time Management", "Critical Thinking",
        "Adaptability", "Creativity", "Project Management",
        "Collaboration"
    ]

    found_skills = []

    for skill in skills_list:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


# RESUME SCORING SYSTEM


def calculate_resume_score(text, skills):
    text_lower = text.lower()

    breakdown = {
        "Contact Information": 0,
        "Skills": 0,
        "Education": 0,
        "Projects": 0,
        "Experience": 0,
        "Professional Summary": 0
    }

    # Helper function to detect standard resume headings
    def has_heading(pattern):
        return bool(re.search(pattern, text, re.IGNORECASE | re.MULTILINE))

    # 1. Contact Information: 15 points
    if re.search(r'[\w.+-]+@[\w-]+\.[\w.-]+', text):
        breakdown["Contact Information"] += 8

    if re.search(r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)', text):
        breakdown["Contact Information"] += 7

    # 2. Skills: 25 points
    skills_heading = has_heading(
        r'^\s*(technical\s+skills|skills|core\s+competencies)\s*:?\s*$'
    )

    if skills_heading:
        breakdown["Skills"] = min(10 + len(skills) * 2, 25)

    # 3. Education: 20 points
    education_heading = has_heading(
        r'^\s*(education|academic\s+background|educational\s+qualifications)\s*:?\s*$'
    )

    if education_heading:
        breakdown["Education"] = 20

    # 4. Projects: 15 points
    projects_heading = has_heading(
        r'^\s*(projects|academic\s+projects|personal\s+projects|key\s+projects)\s*:?\s*$'
    )

    if projects_heading:
        breakdown["Projects"] = 10

        project_evidence = [
            "developed", "implemented", "designed",
            "built", "created", "achieved"
        ]

        evidence_count = sum(
            1 for word in project_evidence if word in text_lower
        )

        breakdown["Projects"] += min(evidence_count, 5)

    # 5. Experience: 15 points
    experience_heading = has_heading(
        r'^\s*(experience|work\s+experience|professional\s+experience|internships?)\s*:?\s*$'
    )

    if experience_heading:
        breakdown["Experience"] = 15

    # 6. Professional Summary: 10 points
    summary_heading = has_heading(
        r'^\s*(professional\s+summary|summary|career\s+objective|objective|profile|about\s+me)\s*:?\s*$'
    )

    if summary_heading:
        breakdown["Professional Summary"] = 10

    # Calculate total score
    score = sum(breakdown.values())

    # Generate improvement feedback
    feedback = []

    for section, points in breakdown.items():
        if points == 0:
            feedback.append(
                f"Add or improve your {section} section."
            )

    if 0 < breakdown["Skills"] < 25:
        feedback.append(
            "Add more relevant skills and organize them clearly."
        )

    if 0 < breakdown["Projects"] < 15:
        feedback.append(
            "Include project achievements and measurable results."
        )

    return {
        "score": score,
        "feedback": feedback,
        "breakdown": breakdown
    }


def analyze_ats_compatibility(text):
    checks = []
    text_lower = text.lower()

    # 1. Email address check
    has_email = bool(
        re.search(r'[\w.+-]+@[\w-]+\.[\w.-]+', text)
    )

    checks.append({
        "name": "Email Address",
        "passed": has_email,
        "message": (
            "Email address detected."
            if has_email
            else "Add a valid email address."
        )
    })

    # 2. Phone number check
    has_phone = bool(
        re.search(r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)', text)
    )

    checks.append({
        "name": "Phone Number",
        "passed": has_phone,
        "message": (
            "Phone number detected."
            if has_phone
            else "Add a valid 10-digit phone number."
        )
    })

    # Professional Summary Check
    has_summary = bool(re.search(
        r'\b(professional summary|summary|career objective|objective|profile|about me)\b',
        text_lower
    ))

    checks.append({
        "name": "Professional Summary",
        "passed": has_summary,
        "message": (
            "Professional summary detected."
            if has_summary
            else "Add a professional summary or career objective."
        )
    })


    # 3. Standard resume sections
   
    # 3. Standard resume section heading detection
    sections = {
        "Education": r'^\s*(education|academic background|educational qualifications)\s*:?\s*$',
        "Skills": r'^\s*(skills|technical skills|core competencies)\s*:?\s*$',
        "Projects": r'^\s*(projects|academic projects|personal projects|key projects)\s*:?\s*$',
        "Experience": r'^\s*(experience|work experience|professional experience|internships?)\s*:?\s*$',
    }

    for section, pattern in sections.items():
        found = bool(
            re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
        )

        checks.append({
            "name": f"{section} Section",
            "passed": found,
            "message": (
                f"{section} heading detected."
                if found
                else f"Add a clearly labelled {section} heading."
            )
        })




    # 4. Bullet point usage
    has_bullets = bool(
        re.search(r'(?m)^\s*[-•*]\s+', text)
    )

    checks.append({
        "name": "Bullet Points",
        "passed": has_bullets,
        "message": (
            "Bullet points detected."
            if has_bullets
            else "Use bullet points to organize achievements."
        )
    })

    # 5. Resume length
    word_count = len(text.split())
    suitable_length = 200 <= word_count <= 1000

    checks.append({
        "name": "Resume Length",
        "passed": suitable_length,
        "message": (
            f"Resume contains {word_count} words."
            if suitable_length
            else f"Resume contains {word_count} words. Review its length."
        )
    })

    passed_count = sum(
        1 for check in checks if check["passed"]
    )

    return {
        "checks": checks,
        "passed": passed_count,
        "total": len(checks),
        "score": round((passed_count / len(checks)) * 100)
    }
def generate_suggestions(text, skills):
    import re

    suggestions = []
    text_lower = text.lower()

    def add_suggestion(category, title, description):
        suggestions.append({
            "category": category,
            "title": title,
            "description": description
        })

    # 1. Professional summary analysis
    summary_keywords = [
        "professional summary",
        "summary",
        "career objective",
        "profile",
        "about me"
    ]

    if not any(word in text_lower for word in summary_keywords):
        add_suggestion(
            "Critical",
            "Add a professional summary",
            "Your resume does not appear to contain a professional summary. Add 2-3 lines describing your background, strengths and career goals."
        )

    # 2. Project analysis
    project_keywords = ["projects", "academic projects", "personal projects"]

    if not any(word in text_lower for word in project_keywords):
        add_suggestion(
            "Critical",
            "Include relevant projects",
            "No clear project section was detected. Add academic or personal projects that demonstrate your practical skills."
        )
    else:
        action_verbs = [
            "developed", "created", "designed", "implemented",
            "built", "programmed", "integrated", "automated",
            "engineered", "deployed"
        ]

        if not any(word in text_lower for word in action_verbs):
            add_suggestion(
                "Important",
                "Strengthen your project descriptions",
                "Your project descriptions could use stronger action verbs such as Developed, Designed, Implemented and Built."
            )

        impact_words = [
            "improved", "reduced", "increased", "achieved",
            "optimized", "saved", "users", "accuracy"
        ]

        if not any(word in text_lower for word in impact_words):
            add_suggestion(
                "Improvement",
                "Show the impact of your projects",
                "Explain what your projects achieved. Include measurable results, performance improvements or the problem your project solved."
            )

    # 3. Skills analysis
    if len(skills) < 5:
        add_suggestion(
            "Important",
            "Expand your skills section",
            "Your resume contains fewer than five detected skills. Include relevant programming languages, frameworks, databases and tools you know."
        )

    # 4. Experience analysis
    experience_keywords = [
        "internship", "work experience", "professional experience",
        "employment", "intern", "worked at"
    ]

    if not any(word in text_lower for word in experience_keywords):
        add_suggestion(
            "Improvement",
            "Highlight practical experience",
            "Add internships, technical workshops, volunteering or relevant practical experience, if available."
        )

    # 5. Contact and profile analysis
    if "linkedin" not in text_lower:
        add_suggestion(
            "Important",
            "Add your LinkedIn profile",
            "Include your LinkedIn profile URL so recruiters can learn more about your professional background."
        )

    if "github" not in text_lower:
        add_suggestion(
            "Important",
            "Add your GitHub profile",
            "Include your GitHub profile to showcase your programming work and projects."
        )

    # 6. Achievement analysis
    number_pattern = r"\b\d+%|\b\d+\+?\s*(users|projects|students|hours|days|months)\b"

    if not re.search(number_pattern, text_lower):
        add_suggestion(
            "Improvement",
            "Include measurable achievements",
            "Your resume could benefit from measurable results. Add numbers, percentages or statistics to demonstrate your contributions."
        )

    # 7. Bullet point analysis
    weak_phrases = [
        "responsible for",
        "worked on",
        "helped with",
        "involved in",
        "participated in"
    ]

    if any(phrase in text_lower for phrase in weak_phrases):
        add_suggestion(
            "Improvement",
            "Use stronger action statements",
            "Some descriptions use passive phrases. Replace them with specific action verbs that explain exactly what you accomplished."
        )

    # 8. Resume length check
    if len(text.split()) < 150:
        add_suggestion(
            "Formatting",
            "Add more relevant details",
            "Your resume appears quite short. Include relevant education details, projects, technical skills and achievements where applicable."
        )

    return suggestions




# RESUME UPLOAD AND ANALYSIS API


@api_view(['POST'])
def upload_resume(request):

    if 'resume' not in request.FILES:
        return Response(
            {"error": "Please upload a resume."},
            status=status.HTTP_400_BAD_REQUEST
        )

    resume = request.FILES['resume']
    filename = resume.name.lower()

    try:

        # EXTRACT RESUME TEXT
        if filename.endswith(".pdf"):
            extracted_text = extract_pdf_text(resume)

        elif filename.endswith(".docx"):
            extracted_text = extract_docx_text(resume)

        else:
            return Response(
                {"error": "Only PDF and DOCX files are allowed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # CHECK EXTRACTED TEXT
        if not extracted_text.strip():
            return Response(
                {"error": "No text found in the resume."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # DETECT SKILLS
        skills = extract_skills(extracted_text)

        # GENERATE SUGGESTIONS
        suggestions = generate_suggestions(extracted_text, skills)

        # CALCULATE RESUME SCORE
        analysis = calculate_resume_score(
            extracted_text,
            skills
        )
        ats_analysis = analyze_ats_compatibility(extracted_text)
        ats_analysis["checks"].append({
    "name": "Resume File Type",
    "passed": filename.endswith((".pdf", ".docx")),
    "message": (
        "Supported resume file format."
        if filename.endswith((".pdf", ".docx"))
        else "Use PDF or DOCX format."
    )
})


        # Recalculate ATS results
        ats_analysis["total"] = len(ats_analysis["checks"])

        ats_analysis["passed"] = sum(
            1 for check in ats_analysis["checks"] if check["passed"]
        )

        ats_analysis["score"] = round(
            (ats_analysis["passed"] / ats_analysis["total"]) * 100
        )

        # RETURN ANALYSIS RESULTS
        return Response({
            "message": "Resume analyzed successfully!",
            "filename": resume.name,
            "character_count": len(extracted_text),
            "skills": skills,
            "total_skills": len(skills),
            "score": analysis["score"],
            "feedback": analysis["feedback"],
            "breakdown": analysis["breakdown"],
            "suggestions": suggestions,
            "extracted_text": extracted_text,
            "ats_analysis": ats_analysis,
        }, status=status.HTTP_200_OK)

    except Exception as error:
        return Response(
            {"error": f"Could not process resume: {str(error)}"},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['POST'])
def match_job_description(request):

    resume_text = request.data.get("resume_text", "")
    job_description = request.data.get("job_description", "")

    if not resume_text.strip() or not job_description.strip():
        return Response(
            {"error": "Resume text and job description are required."},
            status=status.HTTP_400_BAD_REQUEST
        )

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    if len(job_skills) > 0:
        match_score = round(
            (len(matched_skills) / len(job_skills)) * 100
        )
    else:
        match_score = 0

    return Response({
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "total_job_skills": len(job_skills)
    }, status=status.HTTP_200_OK)
