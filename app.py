from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Motivational quotes
motivational_quotes = [
    "Every expert was once a beginner — keep going!",
    "Progress, not perfection. You're doing great!",
    "Each step you complete is one closer to your dream!",
    "Even 1% growth a day leads to big wins.",
    "You're not just learning — you're building a future.",
    "CEOs don’t quit. Neither will you 💼🚀",
    "Keep moving — your future self will thank you.",
    "The best investment is in yourself. You're doing it!"
]

# Interest categories
interests_map = {
    "1": "Artificial Intelligence",
    "2": "Web Development",
    "3": "Cybersecurity",
    "4": "Finance",
    "5": "Psychology",
    "6": "Marketing",
    "7": "Biotech",
    "8": "Economics",
    "9": "Media",
    "10": "Entrepreneurship",
    "11": "Healthcare",
    "12": "Education",
    "13": "Law",
    "14": "Art & Design",
    "15": "Writing & Journalism",
    "16": "Mechanical Engineering",
    "17": "Electrical Engineering",
    "18": "Civil Engineering",
    "19": "Chemical Engineering",
    "20": "Aerospace Engineering"
}

# Resource preferences
resource_formats = {
    '1' : "Websites",'2' : "YouTube Videos",'3' : "Both"
}

# Career roadmaps
career_roadmaps = {
    "AI/ML Engineer 👩‍🔬": [
        "📘 Learn Python and basic ML concepts",
        "🔍 Study key algorithms and statistics",
        "🛠️ Build 3-4 ML models or mini-projects",
        "📂 Create a GitHub portfolio",
        "🌐 Network via Kaggle, Discord, or LinkedIn"
    ],
    "Web Developer 💻": [
        "🧱 Learn HTML, CSS, JS basics",
        "💡 Build personal website or landing pages",
        "🧰 Learn React or backend tech (Node, Django)",
        "🖼️ Upload projects to GitHub or CodePen",
        "📢 Share work on socials or tech forums"
    ],
    "Cybersecurity Analyst 🕵️‍♂️": [
        "🔐 Learn networks and system security",
        "🧪 Practice ethical hacking with online labs",
        "📘 Study for CompTIA/Security+",
        "🔎 Analyze real-world case studies",
        "🤝 Join CTF or cybersecurity clubs"
    ],
    "Financial Analyst 📊": [
        "📚 Study Excel and financial basics",
        "📈 Analyze dummy financial reports",
        "📊 Learn SQL or Power BI",
        "📂 Build a portfolio of investment insights",
        "📜 Follow finance news and experts"
    ],
    "Psychologist 🧠": [
        "📗 Learn intro to psychology theories",
        "🗂️ Study real-world case examples",
        "🎓 Enroll in a certificate or degree",
        "🧠 Learn counseling practices",
        "👥 Engage in roleplay or group practice"
    ],
    "Digital Marketer 📱": [
        "📘 Understand digital marketing fundamentals",
        "📢 Run a campaign using Google Ads or social media",
        "📊 Learn basic analytics",
        "🧰 Use tools like Canva, Meta Ads",
        "🎯 Build and document 2–3 marketing campaigns"
    ],
    "Biotech Researcher 🔬": [
        "🔬 Learn biology and lab protocols",
        "📗 Study molecular and cellular biology",
        "🧫 Join college lab projects",
        "📄 Publish a small paper or abstract",
        "🧠 Present work in symposiums"
    ],
    "Economist 📈": [
        "📘 Learn micro/macro economics",
        "📊 Analyze market trends",
        "🧮 Use Excel, R, or Python for data",
        "📚 Research global financial topics",
        "📈 Create reports on economic case studies"
    ],
    "Media Strategist 🎙️": [
        "📖 Study branding and messaging",
        "📹 Create simple media content",
        "📱 Learn planning tools like Trello or Hootsuite",
        "🧠 Study user/audience behavior",
        "📂 Document campaigns and feedback"
    ],
    "Entrepreneur 🚀": [
        "🧠 Identify a problem worth solving",
        "📘 Learn business model basics (Lean Canvas)",
        "🏗️ Build a prototype or MVP",
        "🎤 Pitch to peers or mentors",
        "💼 Launch and iterate on feedback"
    ],
    "Doctor / Healthcare 🩺": [
        "📚 Complete pre-medical foundational studies",
        "🧪 Focus on biology, chemistry, and anatomy",
        "🏥 Shadow healthcare professionals",
        "🩻 Gain clinical experience",
        "🧠 Prepare for NEET or MCAT exams"
    ],
    "Teacher / Educator 📚": [
        "📘 Study pedagogy and child development",
        "🎓 Pursue B.Ed or related certification",
        "🧑‍🏫 Practice teaching with mock sessions",
        "📓 Design lesson plans",
        "🧩 Explore EdTech platforms for modern tools"
    ],
    "Lawyer ⚖️": [
        "📕 Study political science and law foundations",
        "🎓 Enroll in LLB or equivalent",
        "📚 Prepare for legal exams (CLAT, LSAT)",
        "⚖️ Intern at legal firms or NGOs",
        "🧠 Learn from real-world cases and debates"
    ],
    "Artist / Designer 🎨": [
        "🎨 Practice sketching and digital tools (Figma, Adobe)",
        "📘 Take courses in design thinking",
        "🖼️ Build an art/design portfolio",
        "📢 Share work on Dribbble, Behance",
        "🌐 Attend creative workshops or contests"
    ],
    "Writer / Journalist ✍️": [
        "📖 Read quality journalism and literature",
        "📝 Start a personal blog or newsletter",
        "🎓 Study mass communication or journalism",
        "🎤 Practice interviews or creative writing",
        "📚 Submit articles to magazines or contests"
    ],
    "Mechanical Engineer ⚙️": [
        "📘 Study thermodynamics, mechanics, and CAD tools",
        "🛠️ Complete hands-on projects",
        "📊 Learn simulation tools like ANSYS",
        "📂 Build a project portfolio",
        "🔧 Participate in tech fests or mechanical clubs"
    ],
    "Electrical Engineer ⚡": [
        "📘 Learn circuit theory and power systems",
        "🔌 Work on PCB and hardware design",
        "💡 Practice using simulation tools",
        "🔍 Explore embedded systems or IoT",
        "📂 Document real-world electrical projects"
    ],
    "Civil Engineer 🏗️": [
        "📘 Understand structural mechanics and surveying",
        "🏞️ Learn tools like AutoCAD or Revit",
        "🏗️ Work on construction project plans",
        "🧱 Join site visits or internships",
        "📂 Present case studies on infrastructure"
    ],
    "Chemical Engineer 🧪": [
        "📘 Learn process design and thermodynamics",
        "🏭 Explore chemical plant workflows",
        "🧫 Work on lab experiments and reports",
        "📊 Study industrial safety and sustainability",
        "📂 Document project work and simulations"
    ],
    "Aerospace Engineer ✈️": [
        "📘 Understand fluid mechanics and propulsion",
        "🛩️ Study aircraft design principles",
        "🔬 Run simulations in MATLAB or CFD tools",
        "🚀 Build or contribute to aerospace projects",
        "📂 Attend aviation expos or space tech events"
    ],
    "Explorer 🌟": [
        "🎯 Try 2–3 fields of interest",
        "🧭 Journal your learnings",
        "💡 Identify what excites you most",
        "🌐 Connect with people from those fields",
        "📋 Narrow down one path to go deeper"
    ]
}

# Career tips
career_tips = {
    career: [
        "✅ Set small, achievable goals weekly.",

        "📓 Track your learning in a journal or app.",
        "👩‍🏫 Ask mentors or peers for guidance.",
        f"🌍 Stay updated with trends in {career.split()[0]} online."
    ] for career in career_roadmaps
}
career_resources = {
    "Artificial Intelligence": {
        "youtube": [
            "https://www.youtube.com/results?search_query=3Blue1Brown+Neural+Networks",
            "https://www.youtube.com/user/joshstarmer",
            "https://www.youtube.com/user/sentdex"
        ],
        "websites": [
            "https://www.kaggle.com/",
            "https://www.coursera.org/learn/machine-learning",
            "https://towardsdatascience.com/"
        ]
    },
    "Web Development": {
        "youtube": [
            "https://www.youtube.com/user/TechGuyWeb",
            "https://www.youtube.com/c/Freecodecamp",
            "https://www.youtube.com/c/TheNetNinja"
        ],
        "websites": [
            "https://www.freecodecamp.org/",
            "https://developer.mozilla.org/en-US/docs/Learn",
            "https://www.w3schools.com/"
        ]
    },
    "Cybersecurity": {
        "youtube": [
            "https://www.youtube.com/c/NetworkChuck",
            "https://www.youtube.com/c/thecybermentor",
            "https://www.youtube.com/user/DBombal"
        ],
        "websites": [
            "https://www.hackthebox.com/",
            "https://tryhackme.com/",
            "https://www.cybrary.it/"
        ]
    },
    "Finance": {
        "youtube": [
            "https://www.youtube.com/c/GrahamStephan",
            "https://www.youtube.com/c/ThePlainBagel",
            "https://www.youtube.com/user/investopedia"
        ],
        "websites": [
            "https://www.investopedia.com/",
            "https://www.khanacademy.org/economics-finance-domain",
            "https://www.fool.com/"
        ]
    },
    "Psychology": {
        "youtube": [
            "https://www.youtube.com/playlist?list=PL8dPuuaLjXtOfse2ncvffeelTrqvhrz8H",
            "https://www.youtube.com/c/TherapyinaNutshell",
            "https://www.youtube.com/c/PsychologyInSeattle"
        ],
        "websites": [
            "https://www.simplypsychology.org/",
            "https://www.verywellmind.com/",
            "https://www.apa.org/"
        ]
    },
    "Marketing": {
        "youtube": [
            "https://www.youtube.com/user/neilvkpatel",
            "https://www.youtube.com/c/HubSpot",
            "https://www.youtube.com/c/AdamErhart"
        ],
        "websites": [
            "https://www.hubspot.com/resources",
            "https://neilpatel.com/blog/",
            "https://moz.com/learn/seo"
        ]
    },
    "Biotech": {
        "youtube": [
            "https://www.youtube.com/c/shomusbiology",
            "https://www.youtube.com/user/biotechniques",
            "https://www.youtube.com/c/nptelhrd"
        ],
        "websites": [
            "https://www.ncbi.nlm.nih.gov/",
            "https://www.biotechniques.com/",
            "https://www.nature.com/subjects/biotechnology"
        ]
    },
    "Economics": {
        "youtube": [
            "https://www.youtube.com/playlist?list=PL8dPuuaLjXtOfse2ncvffeelTrqvhrz8H",
            "https://www.youtube.com/c/mruniversity",
            "https://www.youtube.com/c/EconomicsExplained"
        ],
        "websites": [
            "https://www.economist.com/",
            "https://www.khanacademy.org/economics-finance-domain",
            "https://www.imf.org/en/Data"
        ]
    },
    "Media": {
        "youtube": [
            "https://www.youtube.com/user/filmriot",
            "https://www.youtube.com/c/ThinkMediaTV",
            "https://www.youtube.com/user/petermckinnon24"
        ],
        "websites": [
            "https://nofilmschool.com/",
            "https://www.premiumbeat.com/blog/",
            "https://www.adorama.com/alc/"
        ]
    },
    "Entrepreneurship": {
        "youtube": [
            "https://www.youtube.com/user/ycombinator",
            "https://www.youtube.com/c/aliabdaal",
            "https://www.youtube.com/user/GaryVaynerchuk"
        ],
        "websites": [
            "https://www.entrepreneur.com/",
            "https://www.ycombinator.com/library",
            "https://www.startupschool.org/"
        ]
    },
    "Healthcare": {
        "youtube": [
            "https://www.youtube.com/c/MedCramVideos",
            "https://www.youtube.com/c/DoctorMike",
            "https://www.youtube.com/c/Osmosis"
        ],
        "websites": [
            "https://www.medicalnewstoday.com/",
            "https://www.webmd.com/",
            "https://www.osmosis.org/"
        ]
    },
    "Education": {
        "youtube": [
            "https://www.youtube.com/user/khanacademy",
            "https://www.youtube.com/user/TEDEducation",
            "https://www.youtube.com/user/crashcourse"
        ],
        "websites": [
            "https://www.khanacademy.org/",
            "https://www.edutopia.org/",
            "https://www.opencolleges.edu.au/informed/"
        ]
    },
    "Law": {
        "youtube": [
            "https://www.youtube.com/c/LegalEagle",
            "https://www.youtube.com/c/TheLawSimplified",
            "https://www.youtube.com/user/HarvardLawSchool"
        ],
        "websites": [
            "https://www.law.com/",
            "https://www.lawteacher.net/",
            "https://www.legallyindia.com/"
        ]
    },
    "Art & Design": {
        "youtube": [
            "https://www.youtube.com/user/theartsherpa",
            "https://www.youtube.com/user/ProkoTV",
            "https://www.youtube.com/user/AdobeCreativeCloud"
        ],
        "websites": [
            "https://www.behance.net/",
            "https://www.creativebloq.com/",
            "https://www.skillshare.com/"
        ]
    },
    "Writing & Journalism": {
        "youtube": [
            "https://www.youtube.com/c/ReedsyBlog",
            "https://www.youtube.com/results?search_query=Journalism+Skills",
            "https://www.youtube.com/c/NicolaMonaghan"
        ],
        "websites": [
            "https://www.poynter.org/",
            "https://www.freelancewriting.com/",
            "https://www.masterclass.com/articles/writing-advice"
        ]
    },
    "Mechanical Engineering": {
        "youtube": [
            "https://www.youtube.com/c/LearnEngineering",
            "https://www.youtube.com/c/lesics",
            "https://www.youtube.com/c/MEMechanical"
        ],
        "websites": [
            "https://www.engineeringtoolbox.com/",
            "https://mechanicalc.com/",
            "https://www.asme.org/"
        ]
    },
    "Electrical Engineering": {
        "youtube": [
            "https://www.youtube.com/c/Electrical4U",
            "https://www.youtube.com/c/TheEngineeringMindset",
            "https://www.youtube.com/c/AllAboutElectronics"
        ],
        "websites": [
            "https://www.electronics-tutorials.ws/",
            "https://www.electrical4u.com/",
            "https://circuitdigest.com/"
        ]
    },
    "Civil Engineering": {
        "youtube": [
            "https://www.youtube.com/c/CivilEngineeringAcademy",
            "https://www.youtube.com/c/EngineeringStream",
            "https://www.youtube.com/c/StructureGuru"
        ],
        "websites": [
            "https://theconstructor.org/",
            "https://civilseek.com/",
            "https://www.engineeringcivil.com/"
        ]
    },
    "Chemical Engineering": {
        "youtube": [
            "https://www.youtube.com/c/LearnChemE",
            "https://www.youtube.com/results?search_query=NPTEL+Chemical+Engineering",
            "https://www.youtube.com/c/ChemicalEngineeringGuy"
        ],
        "websites": [
            "https://www.learncheme.com/",
            "https://www.aiche.org/",
            "https://www.cheguide.com/"
        ]
    },
    "Aerospace Engineering": {
        "youtube": [
            "https://www.youtube.com/c/smartereveryday",
            "https://www.youtube.com/c/scottmanley",
            "https://www.youtube.com/results?search_query=Learn+Engineering+Aerospace"
        ],
        "websites": [
            "https://www.nasa.gov/stem",
            "https://www.aiaa.org/",
            "https://aerospaceengineeringblog.com/"
        ]
    }
}

@app.route('/')
def home():
    quote = random.choice(motivational_quotes)
    return render_template('index.html', quote=quote, interests=interests_map)

@app.route('/chatbot', methods=['POST'])
def chatbot():
    data = request.get_json()
    user_message = data.get('message', '').lower()

    if 'motivate' in user_message:
        reply = random.choice(motivational_quotes)
    elif 'tip' in user_message or 'help' in user_message:
        reply = random.choice([
            "Break your goals into weekly chunks.",
            "Join a community or Discord for support.",
            "Document your progress — it's powerful!",
            "Revisit your 'why' when you feel stuck."
        ])
    else:
        reply = "I'm here to help! Try asking 'motivate me' or 'give me tips'."

    return jsonify({'reply': reply})

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    goal = request.form.get('goal', '')
    learning_style = request.form.get('learning_style', '')
    selected_interests = request.form.getlist('interests')
    resource_format = request.form.get('format','3')

    # New identity-aware inputs
    first_gen = request.form.get('first_gen', 'no')
    location = request.form.get('location', 'urban')
    language = request.form.get('language', 'en')

    # Identity message context
    identity_context = []
    if first_gen == 'yes':
        identity_context.append("🎓 You're blazing a new trail as a first-gen student!")
    if location == 'rural':
        identity_context.append("🌾 Rural roots bring unique perspectives — use them proudly!")
    if language == 'hi':
        identity_context.append("🌐 We've added some Hindi labels for better comfort.")

    chosen_interests = [interests_map[i] for i in selected_interests if i in interests_map]

    # Step 1: Determine career and resource key
    if not chosen_interests:
        career_key = "Explorer"
        career = "Explorer 🌟"
    else:
        interest = chosen_interests[0].lower()
        career_key = chosen_interests[0]  # This will be used for accessing the resource dict

        if "ai" in interest or "machine" in interest:
            career = "AI/ML Engineer 👩‍🔬"
        elif "web" in interest:
            career = "Web Developer 💻"
        elif "cyber" in interest:
            career = "Cybersecurity Analyst 🕵️‍♂️"
        elif "finance" in interest:
            career = "Financial Analyst 📊"
        elif "psychology" in interest:
            career = "Psychologist 🧠"
        elif "marketing" in interest:
            career = "Digital Marketer 📱"
        elif "biotech" in interest:
            career = "Biotech Researcher 🔬"
        elif "economics" in interest:
            career = "Economist 📈"
        elif "media" in interest:
            career = "Media Strategist 🎙️"
        elif "entrepreneur" in interest:
            career = "Entrepreneur 🚀"
        elif "healthcare" in interest:
            career = "Doctor / Healthcare 🩺"
        elif "education" in interest:
            career = "Teacher / Educator 📚"
        elif "law" in interest:
            career = "Lawyer ⚖️"
        elif "design" in interest or "art" in interest:
            career = "Artist / Designer 🎨"
        elif "writing" in interest or "journalism" in interest:
            career = "Writer / Journalist ✍️"
        elif "mechanical" in interest:
            career = "Mechanical Engineer ⚙️"
        elif "electrical" in interest:
            career = "Electrical Engineer ⚡"
        elif "civil" in interest:
            career = "Civil Engineer 🏗️"
        elif "chemical" in interest:
            career = "Chemical Engineer 🧪"
        elif "aerospace" in interest:
            career = "Aerospace Engineer ✈️"
        else:
            career = "Explorer 🌟"

    # Step 2: Get matching resources using career_key (no emojis)
    resource_data = career_resources.get(career_key, {"youtube": [], "websites": []})
    resources = []

    if resource_format == '1':  # Only websites
        resources = resource_data.get('websites', [])
    elif resource_format == '2':  # Only YouTube
        resources = resource_data.get('youtube', [])
    elif resource_format == '3':  # Both
        resources = resource_data.get('websites', []) + resource_data.get('youtube', [])

    roadmap = career_roadmaps.get(career, [])
    tips = career_tips.get(career, [])
    quote = random.choice(motivational_quotes)
   
    return render_template(
        'result.html',
        name=name,
        goal=goal,
        learning_style=learning_style,
        career=career,
        resources=resources,
        tips=tips,
        roadmap=roadmap,
        quote=quote,
        identity_context=identity_context,
        language=language,
        resource_format=resource_format
    )

if __name__ == '__main__':
    app.run(debug=True)
