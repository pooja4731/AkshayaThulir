from database import (
    profile_collection,
    dashboard_collection,
    courses_collection,
    Trainer_collection,
    placement_collection,
    certificates_collection,
    ads_collection,
    ads_controller_collection,
)

ADMIN_EMAIL = "pooja@gmail.com"


def seed_database():
    try:
        seed_profile()
        seed_dashboard()
        seed_courses()
        seed_trainers()
        seed_placements()
        seed_certificates()
        seed_ads()
        seed_ads_controller()
    except Exception as exc:
        print(f"[seed] warning: could not seed database: {exc}")


def seed_profile():
    if profile_collection.count_documents({"email": ADMIN_EMAIL}) > 0:
        return

    profile_collection.insert_one(
        {
            "firstName": "Pooja",
            "lastName": "Nair",
            "email": ADMIN_EMAIL,
            "linkedin": "https://www.linkedin.com/in/pooja-nair",
            "website": "https://www.akshayathulir.com",
            "dateOfBirth": "1990-05-12",
            "gender": "Female",
            "designation": "Founder & Director",
            "cin": "U74999KL2015PTC040123",
            "instituteName": "Akshaya Thulir Training Institute",
            "legalStatus": "Private Limited",
            "dateOfEstablishment": "2015-04-22",
            "primarySector": "EdTech",
            "secondarySector": "Corporate Training",
            "companyPAN": "AAAPL1234C",
            "gstin": "33AAAPL1234C1Z8",
            "companyWebsite": "https://www.akshayathulir.com",
            "numberOfBranches": 2,
            "branchAddresses": [
                {
                    "fullAddress": "22 Akshaya Nagar, Near Green Park",
                    "country": "India",
                    "state": "Kerala",
                    "district": "Alappuzha",
                    "city": "Chengannur",
                    "area": "Central Business District",
                    "pinCode": "689121",
                    "isPrimary": True,
                },
                {
                    "fullAddress": "12 Lotus Avenue, Education Park",
                    "country": "India",
                    "state": "Kerala",
                    "district": "Alappuzha",
                    "city": "Mavelikkara",
                    "area": "Technology Hub",
                    "pinCode": "690110",
                    "isPrimary": False,
                },
            ],
            "currentTeamSize": 28,
            "maleCount": 12,
            "femaleCount": 16,
            "founderFirstName": "Pooja",
            "founderLastName": "Nair",
            "founderEmail": "pooja.nair@akshayathulir.com",
            "founderPhoneCountry": "India",
            "founderPhoneCode": "+91",
            "founderPhone": "9876543210",
            "founderDOB": "1990-05-12",
            "founderGender": "Female",
            "founderLinkedIn": "https://www.linkedin.com/in/pooja-nair",
            "fundingNeeded": "No",
            "mentorshipNeeded": "Yes",
            "technologySupport": "Yes",
            "incubationSpace": "No",
            "registrationNeeded": "No",
            "supportInterest": "Curriculum development and placement support",
            "governmentSchemes": "Skill India, Startup India",
            "placementOffered": "Yes",
            "placementType": "Onboarding support",
            "internshipOffered": "Yes",
            "internshipType": "Short-term internships",
            "trainingOffered": "Yes",
            "trainingType": ["Full Stack", "Data Science", "UI/UX"],
            "fypOffered": "Yes",
        }
    )


def seed_dashboard():
    if dashboard_collection.count_documents({"email": ADMIN_EMAIL}) > 0:
        return

    dashboard_collection.insert_one(
        {
            "email": ADMIN_EMAIL,
            "kpi_dashboard": {
                "totalStudents": 450,
                "activeCourses": 12,
                "totalTrainers": 18,
                "totalPlacements": 92,
                "completionRate": 88,
                "attendanceRate": 94,
            },
            "growth": [
                {"month": "Jan", "value": 180},
                {"month": "Feb", "value": 210},
                {"month": "Mar", "value": 240},
                {"month": "Apr", "value": 270},
                {"month": "May", "value": 320},
                {"month": "Jun", "value": 360},
                {"month": "Jul", "value": 410},
                {"month": "Aug", "value": 450},
                {"month": "Sep", "value": 480},
                {"month": "Oct", "value": 510},
                {"month": "Nov", "value": 540},
                {"month": "Dec", "value": 580},
            ],
            "revenue": [
                {"month": "Jan", "value": 120000},
                {"month": "Feb", "value": 150000},
                {"month": "Mar", "value": 170000},
                {"month": "Apr", "value": 200000},
                {"month": "May", "value": 230000},
                {"month": "Jun", "value": 260000},
                {"month": "Jul", "value": 290000},
                {"month": "Aug", "value": 325000},
                {"month": "Sep", "value": 360000},
                {"month": "Oct", "value": 395000},
                {"month": "Nov", "value": 425000},
                {"month": "Dec", "value": 460000},
            ],
            "PerformanceSummary": [
                {
                    "name": "Aditya Raj",
                    "stage": "Full Stack Development",
                    "progress": 92,
                    "lastSession": "Today",
                    "status": "On track",
                },
                {
                    "name": "Sneha Kumar",
                    "stage": "UI/UX Design",
                    "progress": 86,
                    "lastSession": "Yesterday",
                    "status": "On track",
                },
                {
                    "name": "Vikram Bose",
                    "stage": "Data Science",
                    "progress": 78,
                    "lastSession": "2 days ago",
                    "status": "Progressing",
                },
                {
                    "name": "Neha Menon",
                    "stage": "Digital Marketing",
                    "progress": 68,
                    "lastSession": "3 days ago",
                    "status": "Improving",
                },
            ],
            "StageDistribution": [
                {"stage": "Applied", "count": 55},
                {"stage": "Interview", "count": 24},
                {"stage": "Placed", "count": 92},
                {"stage": "Certified", "count": 110},
            ],
        }
    )


def seed_courses():
    if courses_collection.count_documents({"email": ADMIN_EMAIL}) > 0:
        return

    courses_collection.insert_many(
        [
            {
                "name": "Full Stack Web Development",
                "category": "IT & Software",
                "duration": "6 months",
                "fees": "45000",
                "trainer": "Rajesh Kumar",
                "status": "Active",
                "description": "Hands-on full stack training with real client projects.",
                "syllabus": [
                    "HTML/CSS",
                    "JavaScript",
                    "React",
                    "Node.js",
                    "MongoDB",
                ],
                "outcomes": [
                    "Build full stack applications",
                    "Deploy on cloud services",
                    "Prepare for interviews",
                ],
                "enrolled": 120,
                "email": ADMIN_EMAIL,
            },
            {
                "name": "Data Science & AI",
                "category": "IT & Software",
                "duration": "5 months",
                "fees": "55000",
                "trainer": "Anjali Rao",
                "status": "Active",
                "description": "Learn data analysis, machine learning and AI model deployment.",
                "syllabus": [
                    "Python",
                    "Pandas",
                    "Machine Learning",
                    "TensorFlow",
                    "Model Deployment",
                ],
                "outcomes": [
                    "Create ML models",
                    "Perform data visualization",
                    "Work on AI projects",
                ],
                "enrolled": 95,
                "email": ADMIN_EMAIL,
            },
            {
                "name": "UI/UX Design",
                "category": "Design",
                "duration": "3 months",
                "fees": "30000",
                "trainer": "Meera Nair",
                "status": "Active",
                "description": "Design modern product experiences using Figma and user research.",
                "syllabus": [
                    "Design Thinking",
                    "Wireframing",
                    "Prototyping",
                    "Usability Testing",
                ],
                "outcomes": [
                    "Design professional interfaces",
                    "Run user tests",
                    "Build a UX portfolio",
                ],
                "enrolled": 72,
                "email": ADMIN_EMAIL,
            },
            {
                "name": "Digital Marketing",
                "category": "Marketing",
                "duration": "2 months",
                "fees": "22000",
                "trainer": "Rohan Sharma",
                "status": "Active",
                "description": "Grow business with SEO, social media, and paid campaigns.",
                "syllabus": [
                    "SEO",
                    "Social Media",
                    "Google Ads",
                    "Content Strategy",
                ],
                "outcomes": [
                    "Run campaigns",
                    "Measure ROI",
                    "Market brands online",
                ],
                "enrolled": 84,
                "email": ADMIN_EMAIL,
            },
        ]
    )


def seed_trainers():
    if Trainer_collection.count_documents({"adminEmail": ADMIN_EMAIL}) > 0:
        return

    Trainer_collection.insert_many(
        [
            {
                "name": "Rajesh Kumar",
                "skill": "Full Stack Development",
                "email": "rajesh.kumar@akshayathulir.com",
                "phone": "9845123678",
                "qualification": "M.Tech Computer Science",
                "location": "Alappuzha",
                "exp": "10 years",
                "trained": 420,
                "courses": 5,
                "status": "Active",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "name": "Anjali Rao",
                "skill": "Data Science",
                "email": "anjali.rao@akshayathulir.com",
                "phone": "9546123870",
                "qualification": "Ph.D. Data Analytics",
                "location": "Kochi",
                "exp": "8 years",
                "trained": 300,
                "courses": 4,
                "status": "Active",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "name": "Meera Nair",
                "skill": "UI/UX Design",
                "email": "meera.nair@akshayathulir.com",
                "phone": "9447123890",
                "qualification": "M.Des",
                "location": "Ernakulam",
                "exp": "7 years",
                "trained": 210,
                "courses": 3,
                "status": "Active",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "name": "Rohan Sharma",
                "skill": "Digital Marketing",
                "email": "rohan.sharma@akshayathulir.com",
                "phone": "9876543212",
                "qualification": "MBA Marketing",
                "location": "Thrissur",
                "exp": "6 years",
                "trained": 260,
                "courses": 4,
                "status": "Active",
                "adminEmail": ADMIN_EMAIL,
            },
        ]
    )


def seed_placements():
    if placement_collection.count_documents({"adminEmail": ADMIN_EMAIL}) > 0:
        return

    placement_collection.insert_many(
        [
            {
                "startupName": "Akshaya Thulir Careers",
                "companyName": "TCS",
                "role": "System Engineer",
                "studentsPlaced": 42,
                "package": "7.5 LPA",
                "growth": "+8%",
                "legalStatus": "Private Limited",
                "dateOfEstablishment": "2015-04-22",
                "primarySector": "IT Services",
                "secondarySector": "Recruitment",
                "companyPAN": "AAAPL1234C",
                "gstin": "33AAAPL1234C1Z8",
                "currentTeamSize": "420",
                "maleCount": "210",
                "femaleCount": "210",
                "companyWebsite": "https://www.tcs.com",
                "numberOfBranches": "8",
                "package": "7.5 LPA",
                "growth": "+8%",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "startupName": "Akshaya Thulir Careers",
                "companyName": "Infosys",
                "role": "Power Programmer",
                "studentsPlaced": 36,
                "package": "9.0 LPA",
                "growth": "+12%",
                "legalStatus": "Private Limited",
                "dateOfEstablishment": "2015-04-22",
                "primarySector": "IT Services",
                "secondarySector": "Recruitment",
                "companyPAN": "AAAPL1234C",
                "gstin": "33AAAPL1234C1Z8",
                "currentTeamSize": "420",
                "maleCount": "210",
                "femaleCount": "210",
                "companyWebsite": "https://www.infosys.com",
                "numberOfBranches": "8",
                "package": "9.0 LPA",
                "growth": "+12%",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "startupName": "Akshaya Thulir Careers",
                "companyName": "Wipro",
                "role": "Project Engineer",
                "studentsPlaced": 28,
                "package": "6.5 LPA",
                "growth": "+5%",
                "legalStatus": "Private Limited",
                "dateOfEstablishment": "2015-04-22",
                "primarySector": "IT Services",
                "secondarySector": "Recruitment",
                "companyPAN": "AAAPL1234C",
                "gstin": "33AAAPL1234C1Z8",
                "currentTeamSize": "420",
                "maleCount": "210",
                "femaleCount": "210",
                "companyWebsite": "https://www.wipro.com",
                "numberOfBranches": "8",
                "package": "6.5 LPA",
                "growth": "+5%",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "startupName": "Akshaya Thulir Careers",
                "companyName": "Cognizant",
                "role": "Analyst",
                "studentsPlaced": 22,
                "package": "6.0 LPA",
                "growth": "+10%",
                "legalStatus": "Private Limited",
                "dateOfEstablishment": "2015-04-22",
                "primarySector": "IT Services",
                "secondarySector": "Recruitment",
                "companyPAN": "AAAPL1234C",
                "gstin": "33AAAPL1234C1Z8",
                "currentTeamSize": "420",
                "maleCount": "210",
                "femaleCount": "210",
                "companyWebsite": "https://www.cognizant.com",
                "numberOfBranches": "8",
                "package": "6.0 LPA",
                "growth": "+10%",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "startupName": "Akshaya Thulir Careers",
                "companyName": "Accenture",
                "role": "Associate Software Engineer",
                "studentsPlaced": 32,
                "package": "8.2 LPA",
                "growth": "+15%",
                "legalStatus": "Private Limited",
                "dateOfEstablishment": "2015-04-22",
                "primarySector": "IT Services",
                "secondarySector": "Recruitment",
                "companyPAN": "AAAPL1234C",
                "gstin": "33AAAPL1234C1Z8",
                "currentTeamSize": "420",
                "maleCount": "210",
                "femaleCount": "210",
                "companyWebsite": "https://www.accenture.com",
                "numberOfBranches": "8",
                "package": "8.2 LPA",
                "growth": "+15%",
                "adminEmail": ADMIN_EMAIL,
            },
        ]
    )


def seed_certificates():
    if certificates_collection.count_documents({"adminEmail": ADMIN_EMAIL}) > 0:
        return

    certificates_collection.insert_many(
        [
            {
                "studentName": "Arun Thomas",
                "course": "Full Stack Web Development",
                "completionDate": "2025-12-15",
                "issuedDate": "2025-12-20",
                "grade": "A+",
                "score": 94,
                "status": "Issued",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "studentName": "Priya Lekshmi",
                "course": "Data Science & AI",
                "completionDate": "2025-11-28",
                "issuedDate": "2025-12-01",
                "grade": "A",
                "score": 90,
                "status": "Issued",
                "adminEmail": ADMIN_EMAIL,
            },
            {
                "studentName": "Deepak Varma",
                "course": "UI/UX Design",
                "completionDate": "2025-10-22",
                "issuedDate": "2025-10-25",
                "grade": "A",
                "score": 88,
                "status": "Issued",
                "adminEmail": ADMIN_EMAIL,
            },
        ]
    )


def seed_ads_controller():
    if ads_controller_collection.count_documents({}) == 0:
        ads_controller_collection.insert_one({"ads": "on"})


def seed_ads():
    pages = [
        {
            "page": "dashboard",
            "title": "New Skill Bootcamp",
            "description": "Upgrade your career with expert-led evening bootcamps.",
            "image": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=800&q=80",
            "button": "Enroll Now",
            "link": "https://www.akshayathulir.com/courses",
        },
        {
            "page": "courses",
            "title": "Weekend Web Development",
            "description": "Flexible weekend batches for working professionals.",
            "image": "https://images.unsplash.com/photo-1519389950473-47ba0277781c?auto=format&fit=crop&w=800&q=80",
            "button": "View Courses",
            "link": "https://www.akshayathulir.com/courses",
        },
        {
            "page": "placements",
            "title": "Placement Ready Students",
            "description": "Latest placement drives with top MNCs and recruiters.",
            "image": "https://images.unsplash.com/photo-1519337265831-281ec6cc8514?auto=format&fit=crop&w=800&q=80",
            "button": "See Results",
            "link": "https://www.akshayathulir.com/placements",
        },
        {
            "page": "trainers",
            "title": "Industry Mentors",
            "description": "Learn from certified trainers with corporate experience.",
            "image": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=800&q=80",
            "button": "Meet Trainers",
            "link": "https://www.akshayathulir.com/trainers",
        },
        {
            "page": "certificates",
            "title": "Official Completion Certificates",
            "description": "Download verified certificates for each completed program.",
            "image": "https://images.unsplash.com/photo-1513258496099-48168024aec0?auto=format&fit=crop&w=800&q=80",
            "button": "Issue Now",
            "link": "https://www.akshayathulir.com/certificates",
        },
        {
            "page": "profile",
            "title": "Institute Support Services",
            "description": "Get help for training delivery, admissions, and partnerships.",
            "image": "https://images.unsplash.com/photo-1529333166437-7750a6dd5a70?auto=format&fit=crop&w=800&q=80",
            "button": "Contact Us",
            "link": "https://www.akshayathulir.com/contact",
        },
    ]

    for ad in pages:
        if ads_collection.count_documents({"adminEmail": ADMIN_EMAIL, "page": ad["page"]}) == 0:
            ads_collection.insert_one({**ad, "adminEmail": ADMIN_EMAIL})
