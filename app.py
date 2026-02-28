from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# =========================
# USER MEMORY
# =========================
user_name = None
waiting_for_name = True

# =========================
# COURSE DETAILS
# =========================
COURSE_DETAILS = {

    "ai and data science": """
Artificial Intelligence & Data Science (B.E – 4 Years)

Focus Areas:
• Machine Learning
• Deep Learning
• Big Data Analytics
• Data Visualization

Career:
Data Scientist, AI Engineer, ML Engineer
""",

    "computer science (aiml)": """
Artificial Intelligence & Machine Learning (B.E – 4 Years)

Focus:
• Neural Networks
• NLP
• Computer Vision
• Robotics

Career:
AI Developer, ML Engineer
""",

    "cyber security": """
Cyber Security (B.E – 4 Years)

Focus:
• Ethical Hacking
• Network Security
• Digital Forensics
• Cloud Security

Career:
Cyber Security Analyst, Ethical Hacker
""",

    "computer science and engineering": """
Computer Science and Engineering (B.E – 4 Years)

Focus:
• Programming
• Cloud Computing
• Cyber Security
• AI & IoT

Career:
Software Developer, Cloud Engineer
""",

    "information technology": """
Information Technology (B.E – 4 Years)

Focus:
• Web Development
• Networking
• Database Systems

Career:
Web Developer, IT Consultant
""",

    "mechanical engineering": """
Mechanical Engineering

Focus:
• Robotics
• Manufacturing
• Design Engineering
""",

    "civil engineering": """
Civil Engineering

Focus:
• Structural Design
• Construction Technology
""",

    "electronics and communication": """
Electronics and Communication Engineering

Focus:
• Embedded Systems
• IoT
""",

    "chemical engineering": """
Chemical Engineering

Focus:
• Chemical Process Design
• Industrial Production
""",

    "mba": """
MBA (2 Years)

Focus:
• Marketing
• Finance
• HR
• Business Analytics
"""
}

# =========================
# INTEREST MAP
# =========================
INTEREST_MAP = {
    "ai": ["ai and data science", "computer science (aiml)"],
    "data": ["ai and data science"],
    "security": ["cyber security"],
    "hacking": ["cyber security"],
    "software": ["computer science and engineering", "information technology"],
    "robotics": ["mechanical engineering", "computer science (aiml)"],
    "business": ["mba"],
    "construction": ["civil engineering"],
}

# =========================
# STATIC INFO
# =========================

ABOUT_KPR = """
KPR Institute of Engineering and Technology (Established 2009),
Coimbatore, Tamil Nadu.

Autonomous Institution affiliated to Anna University.
NAAC 'A' Grade.
66-acre campus with research centers and modern labs.
"""

ADMISSION_INFO = """
Admission Process:

• Apply through entrance exams (TNEA / relevant exams)
• Counseling process
• Document verification
• Fee payment & enrollment
"""

LOCATION_INFO = """
Address:
SF:204/2 & 204/4,
Kollupalayam Village,
Arasur Panchayat,
Avinashi Road,
Coimbatore – 641407, Tamil Nadu.
"""

CONTACT_INFO = """
Contact Number: +91 422 2689000
Email: info@kpriet.ac.in
"""

OFFICE_HOURS = """
Office Hours:
Monday – Friday: 9:00 AM – 4:30 PM
Saturday: 9:00 AM – 1:00 PM
Sunday: Holiday
"""

HOW_TO_REACH = """
How to Reach:

• Located on Avinashi Road, Coimbatore
• 15 km from Coimbatore Airport
• 18 km from Coimbatore Railway Station
• Well connected by bus and cab services
"""

PLACEMENT_INFO = """
Placement Highlights:

• 95%+ Placement Record
• Highest Package: 18+ LPA (Approx)
• Top Recruiters: TCS, Infosys, Wipro, Accenture
• Dedicated Placement Cell
"""

LAB_INFO = """
Laboratories:

• Python Lab
• Oracle Lab
• Network Security & Cloud Infrastructure Lab
• Networking Management System Lab
• Graphic & Vision Lab
• Data Science Lab
"""

FACULTY_INFO = """
CSE Department Faculty:

• 50+ Faculty Members
• Many Ph.D holders
• Research center under Anna University
• 900+ students across UG, PG & PhD
"""

# =========================
# CHATBOT LOGIC
# =========================

def get_response(user_input):
    global user_name, waiting_for_name

    text = user_input.lower()

    # Ask name first
    if waiting_for_name:
        user_name = user_input.strip()
        waiting_for_name = False
        return f"Nice to meet you, {user_name}! 👋\n\nWhat is your area of interest?"

    # Interest suggestion
    for keyword in INTEREST_MAP:
        if keyword in text:
            suggested = INTEREST_MAP[keyword]
            response = f"{user_name}, based on your interest we suggest:\n\n"
            for course in suggested:
                response += "• " + course.title() + "\n"
            response += "\nType the course name for full details."
            return response

    # Course detail
    for course in COURSE_DETAILS:
        if course in text:
            return COURSE_DETAILS[course]

    # General Questions
    if "admission" in text:
        return ADMISSION_INFO

    if "location" in text or "where" in text:
        return LOCATION_INFO

    if "contact" in text or "phone" in text:
        return CONTACT_INFO

    if "office" in text or "timing" in text:
        return OFFICE_HOURS

    if "reach" in text:
        return HOW_TO_REACH

    if "placement" in text or "package" in text:
        return PLACEMENT_INFO

    if "lab" in text:
        return LAB_INFO

    if "faculty" in text or "staff" in text:
        return FACULTY_INFO

    if "about" in text:
        return ABOUT_KPR

    if "course" in text:
        return "Available Courses:\n\n" + "\n".join([c.title() for c in COURSE_DETAILS.keys()])

    return f"{user_name}, please ask about courses, admission, placements or facilities."

# =========================
# ROUTES
# =========================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/courses")
def courses():
    return jsonify({"courses": [c.title() for c in COURSE_DETAILS.keys()]})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message")
    response = get_response(message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)