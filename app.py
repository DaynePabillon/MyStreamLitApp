import streamlit as st
import pandas as pd
import datetime
import time
import json

# ──────────────────────────────────────────────
# PAGE CONFIGURATION
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Dayne Pabillon | Portfolio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────
# CUSTOM CSS — polished dark-accent theme
# ──────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* ---------- global ---------- */
    html, body {
        font-family: 'Inter', sans-serif;
    }
    .block-container { padding-top: 2rem; }

    /* ---------- hero card ---------- */
    .hero-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 1rem;
        padding: 2.5rem;
        color: #fff;
        text-align: center;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(102,126,234,.35);
    }
    .hero-card h1 { margin: 0; font-size: 2.6rem; font-weight: 700; }
    .hero-card p  { margin: .4rem 0 0; font-size: 1.15rem; opacity: .92; }

    /* ---------- section headers ---------- */
    .section-header {
        font-size: 1.5rem;
        font-weight: 700;
        margin-top: 1.5rem;
        margin-bottom: .6rem;
        border-left: 4px solid #667eea;
        padding-left: .75rem;
    }

    /* ---------- timeline ---------- */
    .timeline-item {
        border-left: 3px solid #667eea;
        padding: .8rem 1rem;
        margin-bottom: .6rem;
        border-radius: 0 .5rem .5rem 0;
        background: rgba(102,126,234,.06);
    }
    .timeline-item h4 { margin: 0; color: #667eea; }
    .timeline-item p  { margin: .25rem 0 0; font-size: .92rem; }

    /* ---------- project card ---------- */
    .project-card {
        background: rgba(102,126,234,.07);
        border: 1px solid rgba(102,126,234,.18);
        border-radius: .75rem;
        padding: 1.25rem;
        height: 100%;
        transition: transform .2s, box-shadow .2s;
    }
    .project-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 6px 20px rgba(102,126,234,.18);
    }
    .project-card h4  { margin: 0 0 .35rem; color: #667eea; }
    .project-card .tech { font-size: .82rem; color: #888; margin-top: .5rem; }

    /* ---------- skill badge ---------- */
    .skill-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: #fff;
        padding: .3rem .75rem;
        border-radius: 2rem;
        font-size: .82rem;
        margin: .2rem .25rem;
    }

    /* ---------- sidebar branding ---------- */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span:not([class*="icon"]):not([data-testid]),
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3, [data-testid="stSidebar"] h4 {
        color: #e0e0e0 !important;
    }

    /* ---------- footer ---------- */
    .footer {
        text-align: center;
        padding: 2rem 0 1rem;
        font-size: .85rem;
        color: #999;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────
# DATA (replace with your own information)
# ──────────────────────────────────────────────
PROFILE = {
    "name": "Dayne Pabillon",
    "tagline": "Software Developer · Tech Enthusiast · Lifelong Learner",
    "bio": (
        "Hi there! I'm Dayne — a passionate software developer based in the Philippines. "
        "I love building things that live on the internet, ranging from websites to full-stack "
        "applications. When I'm not coding, you can find me gaming, exploring new tech, or "
        "spending time with friends and family."
    ),
    "email": "waynepabillon@gmail.com",
    "github": "https://github.com/daynepabillon",
    "linkedin": "https://linkedin.com/in/daynepabillon",
}

EDUCATION = [
    {
        "degree": "Bachelor of Science in Information Technology",
        "school": "Cebu Institute of Technology – University (CIT-U)",
        "years": "2022 – 2026",
        "details": "Currently pursuing a degree in IT.",
    },
    {
        "degree": "Senior High School — STEM Strand",
        "school": "Cebu Institute of Technology – University (CIT-U)",
        "years": "2020 – 2022",
        "details": "Completed during the COVID-19 pandemic.",
    },
]

SKILLS = {
    "Python": 90,
    "JavaScript": 85,
    "HTML / CSS": 88,
    "React": 75,
    "Streamlit": 80,
    "SQL": 78,
    "Git & GitHub": 85,
    "Node.js": 70,
    "Java": 65,
    "C++": 60,
}

PROJECTS = [
    {
        "title": "📂 Workspace Sync",
        "desc": "A collaborative workspace platform with role-based access, real-time sync, and team management features.",
        "tech": "React · Node.js · Firebase · Streamlit",
        "link": "#",
    },
    {
        "title": "📖 Grimoire — Interactive Storybook",
        "desc": "An enchanted digital storybook with animated page-turning, unlockable volumes, and immersive reading experience.",
        "tech": "JavaScript · CSS Animations · HTML Canvas",
        "link": "#",
    },
    {
        "title": "🤖 AI Chat Assistant",
        "desc": "A smart chatbot powered by OpenAI API with conversation history, theming, and markdown support.",
        "tech": "Python · Streamlit · OpenAI API",
        "link": "#",
    },
    {
        "title": "🎮 Retro Game Arcade",
        "desc": "Collection of classic games (Snake, Tetris, Pong) built entirely with vanilla JavaScript and Canvas.",
        "tech": "JavaScript · HTML5 Canvas · CSS3",
        "link": "#",
    },
]

EXPERIENCE = [
    {
        "role": "Software Developer Intern",
        "company": "Tech Solutions PH",
        "period": "Jun 2025 – Aug 2025",
        "bullets": [
            "Developed RESTful APIs serving 10k+ requests/day",
            "Collaborated with cross-functional teams using Agile/Scrum",
            "Improved CI/CD pipeline reducing deploy time by 40%",
        ],
    },
    {
        "role": "Freelance Web Developer",
        "company": "Self-Employed",
        "period": "Jan 2024 – Present",
        "bullets": [
            "Built 5+ client websites with responsive design",
            "Integrated payment gateways and analytics dashboards",
            "Maintained 4.9★ client satisfaction rating",
        ],
    },
]

# ──────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────
with st.sidebar:
    st.image(
        "https://api.dicebear.com/7.x/initials/svg?seed=DP&backgroundColor=667eea",
        width=120,
    )
    st.markdown(f"### {PROFILE['name']}")
    st.caption(PROFILE["tagline"])

    st.divider()

    # Navigation radio
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🎓 Education", "🛠️ Skills", "💼 Projects", "🏢 Experience", "✉️ Contact"],
        label_visibility="collapsed",
    )

    st.divider()

    # Quick settings
    st.markdown("#### ⚙️ Settings")
    dark_mode = st.toggle("Dark Accent Mode", value=True)
    accent_color = st.color_picker("Accent colour", "#667eea")
    st.caption(f"Selected: `{accent_color}`")

    st.divider()

    # Social links
    st.markdown("#### 🌐 Connect")
    st.link_button("🐙 GitHub", PROFILE["github"], use_container_width=True)
    st.link_button("🔗 LinkedIn", PROFILE["linkedin"], use_container_width=True)

    st.divider()
    st.caption("Built with ❤️ and Streamlit")

# ──────────────────────────────────────────────
# HELPER – inject accent colour from picker
# ──────────────────────────────────────────────
if accent_color != "#667eea":
    st.markdown(
        f"""
        <style>
        .hero-card {{ background: linear-gradient(135deg, {accent_color} 0%, #764ba2 100%) !important;
                      box-shadow: 0 8px 32px {accent_color}55 !important; }}
        .section-header {{ border-left-color: {accent_color} !important; }}
        .timeline-item {{ border-left-color: {accent_color} !important; }}
        .timeline-item h4 {{ color: {accent_color} !important; }}
        .project-card h4 {{ color: {accent_color} !important; }}
        .skill-badge {{ background: linear-gradient(135deg, {accent_color}, #764ba2) !important; }}
        </style>
        """,
        unsafe_allow_html=True,
    )

# ══════════════════════════════════════════════
# PAGES
# ══════════════════════════════════════════════

# ─── HOME ─────────────────────────────────────
if page == "🏠 Home":
    # Hero
    st.markdown(
        f"""
        <div class="hero-card">
            <h1>👋 Hey, I'm {PROFILE['name']}</h1>
            <p>{PROFILE['tagline']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Projects", len(PROJECTS), "+2 this year")
    col2.metric("Skills", len(SKILLS), "+3 new")
    col3.metric("Experience", f"{len(EXPERIENCE)} roles", "Growing")
    col4.metric("Education", f"{len(EDUCATION)} entries", "Ongoing")

    st.divider()

    st.markdown('<div class="section-header">About Me</div>', unsafe_allow_html=True)
    st.markdown(PROFILE["bio"])

    st.divider()

    # Skill badges
    st.markdown('<div class="section-header">Tech Stack</div>', unsafe_allow_html=True)
    badges = "".join(f'<span class="skill-badge">{s}</span>' for s in SKILLS)
    st.markdown(badges, unsafe_allow_html=True)

    st.divider()

    # Quick stats charts
    st.markdown('<div class="section-header">Skill Overview</div>', unsafe_allow_html=True)
    chart_col1, chart_col2 = st.columns(2)
    skill_df = pd.DataFrame(
        {"Skill": list(SKILLS.keys()), "Proficiency": list(SKILLS.values())}
    ).set_index("Skill")
    with chart_col1:
        st.bar_chart(skill_df, color=accent_color)
    with chart_col2:
        # Simulated monthly learning hours
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        learning_df = pd.DataFrame(
            {"Month": months, "Hours": [20, 25, 30, 28, 35, 40, 38, 45, 42, 50, 48, 55]}
        ).set_index("Month")
        st.area_chart(learning_df, color=accent_color)

    st.info("💡 Tip: Use the **sidebar** to navigate between sections and customise the accent colour!")

    st.caption("📌 **Disclaimer:** All links on this site are placeholder/stock links except for the **GitHub** and **LinkedIn** profiles in the sidebar, which are real.")

# ─── EDUCATION ────────────────────────────────
elif page == "🎓 Education":
    st.markdown('<div class="section-header">🎓 Education</div>', unsafe_allow_html=True)

    for edu in EDUCATION:
        st.markdown(
            f"""
            <div class="timeline-item">
                <h4>{edu['degree']}</h4>
                <p><strong>{edu['school']}</strong> — {edu['years']}</p>
                <p>{edu['details']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # Table component – Relevant Coursework
    st.markdown('<div class="section-header">📚 Relevant Coursework</div>', unsafe_allow_html=True)
    courses = pd.DataFrame(
        {
            "Course": [
                "Data Structures & Algorithms",
                "Web Development",
                "Database Management",
                "Software Engineering",
                "Machine Learning Basics",
                "Computer Networks",
            ],
            "Grade": ["1.25", "1.00", "1.25", "1.50", "1.25", "1.50"],
            "Semester": ["1st", "1st", "2nd", "2nd", "1st", "2nd"],
            "Year": ["2023", "2023", "2023", "2024", "2024", "2024"],
        }
    )
    st.table(courses)

    # Expander – certifications
    with st.expander("🏅 Certifications & Awards"):
        st.markdown(
            """
            - **Google IT Support Professional Certificate** — Coursera, 2024
            - **Meta Front-End Developer Certificate** — Coursera, 2024
            - **Dean's List** — 1st Semester 2023, 2nd Semester 2023
            - **Best Capstone Project** — IT Society, 2025
            """
        )
        st.caption("⚠️ *Disclaimer: The certifications and awards listed above are sample/placeholder entries and are not real.*")

    # LaTeX showcase
    st.divider()
    st.markdown('<div class="section-header">🧮 Maths I Enjoy</div>', unsafe_allow_html=True)
    st.latex(r"E = mc^{2}")
    st.latex(r"\sum_{i=1}^{n} i = \frac{n(n+1)}{2}")
    st.latex(r"\int_{0}^{\infty} e^{-x^2} \, dx = \frac{\sqrt{\pi}}{2}")

# ─── SKILLS ───────────────────────────────────
elif page == "🛠️ Skills":
    st.markdown('<div class="section-header">🛠️ Skills & Proficiency</div>', unsafe_allow_html=True)

    # Progress bars for each skill
    for skill, level in SKILLS.items():
        col_a, col_b = st.columns([3, 1])
        col_a.progress(level / 100, text=skill)
        col_b.caption(f"{level}%")

    st.divider()

    # Interactive filters
    st.markdown('<div class="section-header">🔍 Explore Skills</div>', unsafe_allow_html=True)
    selected_skills = st.multiselect(
        "Select skills to compare",
        list(SKILLS.keys()),
        default=list(SKILLS.keys())[:4],
    )
    if selected_skills:
        filtered = {k: v for k, v in SKILLS.items() if k in selected_skills}
        chart_df = pd.DataFrame(
            {"Skill": list(filtered.keys()), "Proficiency": list(filtered.values())}
        ).set_index("Skill")
        st.bar_chart(chart_df, color=accent_color)

    st.divider()

    # Skill category selector
    st.markdown('<div class="section-header">📂 Skill Categories</div>', unsafe_allow_html=True)
    category = st.selectbox(
        "Choose a category",
        ["All", "Frontend", "Backend", "Tools"],
    )
    cat_map = {
        "Frontend": ["JavaScript", "React", "HTML / CSS"],
        "Backend": ["Python", "Node.js", "SQL", "Java", "C++"],
        "Tools": ["Git & GitHub", "Streamlit"],
    }
    if category == "All":
        display = SKILLS
    else:
        display = {k: v for k, v in SKILLS.items() if k in cat_map.get(category, [])}

    st.dataframe(
        pd.DataFrame({"Skill": list(display.keys()), "Proficiency (%)": list(display.values())}),
        use_container_width=True,
        hide_index=True,
    )

    # Slider – rate a skill
    st.divider()
    st.markdown('<div class="section-header">🎯 Self-Assessment</div>', unsafe_allow_html=True)
    assessment_skill = st.select_slider(
        "Rate your interest level",
        options=["Very Low", "Low", "Medium", "High", "Very High"],
        value="High",
    )
    st.write(f"You selected: **{assessment_skill}**")

    # Line chart for growth
    st.divider()
    st.markdown('<div class="section-header">📈 Growth Trajectory</div>', unsafe_allow_html=True)
    growth = pd.DataFrame(
        {
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "Python": [60, 65, 70, 78, 85, 90],
            "JavaScript": [50, 55, 62, 70, 78, 85],
            "React": [30, 35, 42, 55, 65, 75],
        }
    ).set_index("Month")
    st.line_chart(growth)

# ─── PROJECTS ─────────────────────────────────
elif page == "💼 Projects":
    st.markdown('<div class="section-header">💼 Portfolio Projects</div>', unsafe_allow_html=True)

    # Project cards in a 2-column grid
    for i in range(0, len(PROJECTS), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            idx = i + j
            if idx < len(PROJECTS):
                proj = PROJECTS[idx]
                with col:
                    st.markdown(
                        f"""
                        <div class="project-card">
                            <h4>{proj['title']}</h4>
                            <p>{proj['desc']}</p>
                            <p class="tech">{proj['tech']}</p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.link_button("View Project →", proj["link"], use_container_width=True)

    st.divider()

    # JSON view of project data
    st.markdown('<div class="section-header">📦 Project Data (JSON)</div>', unsafe_allow_html=True)
    with st.expander("View raw project data"):
        st.json(PROJECTS)

    # Code snippet showcase
    st.divider()
    st.markdown('<div class="section-header">💻 Code Snippet</div>', unsafe_allow_html=True)
    st.caption("A sample Python snippet from one of my projects:")
    st.code(
        '''
import streamlit as st

def greet(name: str) -> str:
    """Return a personalised greeting."""
    return f"Hello, {name}! Welcome to my portfolio. 🚀"

if __name__ == "__main__":
    user = st.text_input("Enter your name")
    if user:
        st.success(greet(user))
        ''',
        language="python",
    )

    # Download resume button
    st.divider()
    st.download_button(
        label="📄 Download My Resume (sample)",
        data="Dayne Pabillon — Software Developer\nEmail: waynepabillon@gmail.com\n\nSkills: Python, JS, React …",
        file_name="Dayne_Pabillon_Resume.txt",
        mime="text/plain",
        use_container_width=True,
    )

    # Popover with extra info
    with st.popover("ℹ️ More About My Work"):
        st.markdown(
            """
            I take on freelance projects ranging from simple landing pages
            to full-stack web applications. Feel free to reach out!
            """
        )

# ─── EXPERIENCE ───────────────────────────────
elif page == "🏢 Experience":
    st.markdown('<div class="section-header">🏢 Work Experience</div>', unsafe_allow_html=True)

    for exp in EXPERIENCE:
        with st.expander(f"**{exp['role']}** — {exp['company']} ({exp['period']})"):
            for bullet in exp["bullets"]:
                st.markdown(f"- {bullet}")

    st.divider()

    # Interactive timeline
    st.markdown('<div class="section-header">📅 Career Timeline</div>', unsafe_allow_html=True)
    timeline_df = pd.DataFrame(
        {
            "Year": [2022, 2023, 2024, 2025, 2026],
            "Milestones": [1, 2, 3, 5, 7],
        }
    ).set_index("Year")
    st.area_chart(timeline_df, color=accent_color)

    # Fun fact container
    with st.container(border=True):
        st.subheader("🎲 Fun Fact")
        st.markdown(
            "I've written over **50,000 lines of code** across all my projects combined! "
            "My most productive month was August 2025 with 8,000+ lines."
        )

    st.divider()

    # Checkbox and warning showcase
    agree = st.checkbox("I'd love to collaborate with Dayne!")
    if agree:
        st.success("Awesome! Head over to the **Contact** page to get in touch. 🎉")
    else:
        st.warning("Check the box if you're interested in collaborating!")

# ─── CONTACT ──────────────────────────────────
elif page == "✉️ Contact":
    st.markdown('<div class="section-header">✉️ Get In Touch</div>', unsafe_allow_html=True)
    st.markdown("Have a question, proposal, or just want to say hi? Fill out the form below!")

    with st.form("contact_form", clear_on_submit=True):
        col_l, col_r = st.columns(2)
        with col_l:
            name = st.text_input("Your Name", placeholder="Juan Dela Cruz")
            email = st.text_input("Your Email", placeholder="juan@example.com")
            subject = st.selectbox("Subject", ["General Inquiry", "Project Proposal", "Job Opportunity", "Other"])
        with col_r:
            phone = st.text_input("Phone (optional)", placeholder="+63 9XX XXX XXXX")
            date = st.date_input("Preferred callback date", value=datetime.date.today())
            priority = st.radio("Priority", ["Low", "Medium", "High"], horizontal=True)

        message = st.text_area("Message", placeholder="Write your message here…", height=150)
        rating = st.slider("How would you rate my portfolio? (1-10)", 1, 10, 7)
        budget = st.number_input("Estimated budget (₱)", min_value=0, value=5000, step=1000)

        submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)

    if submitted:
        if name and email and message:
            with st.spinner("Sending your message…"):
                time.sleep(1.5)
            st.toast("Message sent! 🎉", icon="✅")
            st.success(f"Thanks, **{name}**! I'll get back to you at **{email}** soon.")
            st.balloons()

            # Display submitted data
            with st.expander("📋 Submitted Data"):
                st.json(
                    {
                        "name": name,
                        "email": email,
                        "phone": phone,
                        "subject": subject,
                        "date": str(date),
                        "priority": priority,
                        "message": message,
                        "rating": rating,
                        "budget": budget,
                    }
                )
        else:
            st.error("⚠️ Please fill in all required fields (Name, Email, Message).")

    st.divider()

    # Additional contact info
    c1, c2, c3 = st.columns(3)
    with c1:
        with st.container(border=True):
            st.markdown("📧 **Email**")
            st.caption(PROFILE["email"])
    with c2:
        with st.container(border=True):
            st.markdown("🐙 **GitHub**")
            st.caption("github.com/daynepabillon")
    with c3:
        with st.container(border=True):
            st.markdown("🔗 **LinkedIn**")
            st.caption("linkedin.com/in/daynepabillon")

# ──────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────
st.markdown("---")
st.markdown(
    '<div class="footer">© 2026 Dayne Pabillon · Built with <strong>Streamlit</strong> 🚀</div>',
    unsafe_allow_html=True,
)
