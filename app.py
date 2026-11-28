
import json
import html
import streamlit as st

from config import JOB_DATA_PATH
from agent import run_career_agent

from database import (
    init_db,
    register_user,
    login_user,
    save_assessment,
    get_history,
    get_assessment,
    get_dashboard_stats
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CareerCompass AI | Career Intelligence",
    page_icon=":material/explore:",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# ==========================================
# CUSTOM PROFESSIONAL THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #0B1120;
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background: #111B2E;
    border-right: 1px solid #25334B;
}

[data-testid="stHeader"] {
    background: #0B1120;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
    letter-spacing: -0.5px;
}

p, label {
    color: #CBD5E1;
}

[data-testid="stMetric"] {
    background: #152136;
    border: 1px solid #293952;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stMetricValue"] {
    color: #A5B4FC;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #4F46E5, #7C3AED);
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 44px;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(135deg, #6366F1, #8B5CF6);
    color: white;
    border: none;
}

[data-baseweb="input"],
[data-baseweb="select"] > div,
[data-baseweb="textarea"] {
    background: #152136 !important;
    border-radius: 8px !important;
}

input, textarea {
    color: #E2E8F0 !important;
}

[data-testid="stExpander"] {
    background: #111B2E;
    border: 1px solid #293952;
    border-radius: 12px;
}

[data-testid="stForm"] {
    background: #111B2E;
    border: 1px solid #293952;
    border-radius: 16px;
    padding: 24px;
}

.hero {
    background: linear-gradient(
        120deg,
        #172554,
        #312E81,
        #4C1D95
    );
    border: 1px solid #6366F155;
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero-label {
    color: #C4B5FD;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 800;
    margin: 12px 0;
}

.hero-description {
    color: #C7D2FE;
    font-size: 15px;
    line-height: 1.7;
}

.feature-card {
    background: #152136;
    border: 1px solid #293952;
    border-radius: 14px;
    padding: 22px;
    min-height: 165px;
    margin-bottom: 15px;
}

.feature-title {
    color: #F1F5F9;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 12px;
}

.feature-description {
    color: #94A3B8;
    font-size: 14px;
    line-height: 1.7;
}

.section-label {
    color: #818CF8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.role-card {
    background: #152136;
    border: 1px solid #293952;
    border-left: 4px solid #818CF8;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 12px;
}

.skill-tag {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 7px;
    margin: 4px;
    font-size: 13px;
    font-weight: 600;
}

.roadmap-card {
    background: #152136;
    border-left: 4px solid #2DD4BF;
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 15px;
}

.workflow-step {
    background: #152136;
    border: 1px solid #293952;
    padding: 15px 18px;
    border-radius: 10px;
    margin-bottom: 10px;
}

.sidebar-brand {
    font-size: 23px;
    color: #F1F5F9;
    font-weight: 800;
}

.sidebar-subtitle {
    font-size: 10px;
    letter-spacing: 1.8px;
    color: #94A3B8;
    margin-top: 5px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "user" not in st.session_state:
    st.session_state.user = None

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def escape(value):
    return html.escape(str(value))


def hero(label, title, description):

    st.markdown(f"""
    <div class="hero">
        <div class="hero-label">{escape(label)}</div>
        <div class="hero-title">{escape(title)}</div>
        <div class="hero-description">
            {escape(description)}
        </div>
    </div>
    """, unsafe_allow_html=True)


def feature_card(title, description, color):

    st.markdown(f"""
    <div class="feature-card"
         style="border-top:3px solid {color};">
        <div class="feature-title">
            {escape(title)}
        </div>
        <div class="feature-description">
            {escape(description)}
        </div>
    </div>
    """, unsafe_allow_html=True)


def section_header(label, title):

    st.markdown(f"""
    <div class="section-label">
        {escape(label)}
    </div>
    """, unsafe_allow_html=True)

    st.subheader(title)


def load_dataset():

    with open(
        JOB_DATA_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def get_available_skills():

    jobs = load_dataset()

    return sorted({
        skill
        for job in jobs
        for skill in job["skills"]
    })


def navigate(page):

    st.session_state.page = page


def skill_tags(skills, background, color):

    if not skills:
        st.caption("None")
        return

    tags = "".join(
        f"""
        <span class="skill-tag"
              style="background:{background};
                     color:{color};">
            {escape(skill)}
        </span>
        """
        for skill in skills
    )

    st.markdown(tags, unsafe_allow_html=True)


# ==========================================
# AUTHENTICATION PAGE
# ==========================================

def authentication_page():

    left, right = st.columns([1.2, 1], gap="large")

    with left:

        hero(
            "AI-POWERED CAREER INTELLIGENCE",
            "Your future starts here.",
            "Discover suitable career paths, identify "
            "your skill gaps and build a personalized "
            "learning roadmap powered by Agentic AI."
        )

        feature_card(
            "Intelligent Career Discovery",
            "Explore 15 technology career paths based "
            "on your skills, interests and experience.",
            "#818CF8"
        )

        feature_card(
            "Personalized Skill Development",
            "Understand your strengths and receive "
            "a structured weekly learning plan.",
            "#2DD4BF"
        )

        feature_card(
            "Agentic AI Architecture",
            "Powered by Gemini, LangGraph and "
            "four MCP-connected career tools.",
            "#F59E0B"
        )

    with right:

        st.markdown("## :material/explore: CareerCompass AI")

        st.caption(
            "Your intelligent career development workspace"
        )

        login_tab, signup_tab = st.tabs([
            "Sign In",
            "Create Account"
        ])

        with login_tab:

            with st.form("login_form"):

                st.subheader("Welcome back")

                email = st.text_input(
                    "Email address",
                    placeholder="student@example.com"
                )

                password = st.text_input(
                    "Password",
                    type="password"
                )

                submitted = st.form_submit_button(
                    "Sign In",
                    use_container_width=True,
                    icon=":material/login:"
                )

                if submitted:

                    user = login_user(email, password)

                    if user:

                        st.session_state.user = user
                        st.session_state.latest_result = None
                        st.session_state.page = "Dashboard"

                        st.rerun()

                    else:

                        st.error(
                            "Invalid email or password."
                        )

        with signup_tab:

            with st.form("signup_form"):

                st.subheader("Create your account")

                name = st.text_input(
                    "Full name"
                )

                email = st.text_input(
                    "Email address"
                )

                password = st.text_input(
                    "Password",
                    type="password"
                )

                confirm = st.text_input(
                    "Confirm password",
                    type="password"
                )

                submitted = st.form_submit_button(
                    "Create Account",
                    use_container_width=True,
                    icon=":material/person_add:"
                )

                if submitted:

                    if password != confirm:

                        st.error(
                            "Passwords do not match."
                        )

                    else:

                        status, message = register_user(
                            name,
                            email,
                            password
                        )

                        if status:

                            st.success(
                                message + " Please sign in."
                            )

                        else:

                            st.error(message)

        st.caption(
            "Passwords are securely hashed using bcrypt."
        )


# ==========================================
# SIDEBAR
# ==========================================

def render_sidebar():

    with st.sidebar:

        st.html("""
        <div style="padding:10px 0 25px;">
            <div style="
                background:linear-gradient(135deg,#4F46E5,#8B5CF6);
                width:48px;
                height:48px;
                border-radius:13px;
                display:flex;
                align-items:center;
                justify-content:center;
                color:white;
                font-size:21px;
                font-weight:800;
                margin-bottom:14px;
            ">CC</div>

            <div class="sidebar-brand">
                CareerCompass AI
            </div>

            <div class="sidebar-subtitle">
                AI CAREER INTELLIGENCE
            </div>
        </div>
        """)

        st.caption("WORKSPACE")

        st.button(
            "Dashboard",
            icon=":material/dashboard:",
            use_container_width=True,
            on_click=navigate,
            args=("Dashboard",)
        )

        st.button(
            "New Assessment",
            icon=":material/assignment:",
            use_container_width=True,
            on_click=navigate,
            args=("New Assessment",)
        )

        st.button(
            "Assessment History",
            icon=":material/history:",
            use_container_width=True,
            on_click=navigate,
            args=("Assessment History",)
        )

        st.divider()

        st.caption("AI ARCHITECTURE")

        st.markdown(
            ":material/hub: **LangGraph Orchestration**"
        )

        st.markdown(
            ":material/extension: **4 MCP Tools**"
        )

        st.markdown(
            ":material/psychology: **Gemini AI**"
        )

        st.markdown(
            ":material/database: **SQLite Storage**"
        )

        st.divider()

        user = st.session_state.user

        st.markdown(
            ":material/account_circle: **Signed in as**"
        )

        st.text(user["name"])
        st.caption(user["email"])

        if st.button(
            "Sign Out",
            icon=":material/logout:",
            use_container_width=True
        ):

            st.session_state.clear()
            st.rerun()


# ==========================================
# DASHBOARD PAGE
# ==========================================

def dashboard_page():

    user = st.session_state.user

    stats = get_dashboard_stats(user["id"])

    hero(
        "PERSONAL CAREER WORKSPACE",
        f"Welcome, {user['name']}",
        "Discover your direction, understand your "
        "potential and take the next step towards "
        "your professional goals."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Assessments",
        stats["total_assessments"]
    )

    col2.metric(
        "Best Skill Match",
        f"{stats['best_match']:.2f}%"
    )

    col3.metric(
        "Careers Explored",
        stats["careers_explored"]
    )

    col4.metric(
        "Available Career Roles",
        len(load_dataset())
    )

    st.write("")

    section_header(
        "CAREER DEVELOPMENT",
        "Your intelligent career toolkit"
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.markdown("### :material/assignment:")

        feature_card(
            "Skill Assessment",
            "Evaluate your current technical "
            "skills and professional interests.",
            "#818CF8"
        )

    with c2:

        st.markdown("### :material/work:")

        feature_card(
            "Career Discovery",
            "Find relevant career roles "
            "using intelligent skill matching.",
            "#38BDF8"
        )

    with c3:

        st.markdown("### :material/monitoring:")

        feature_card(
            "Skill Gap Analysis",
            "Identify missing competencies "
            "for your recommended career.",
            "#F59E0B"
        )

    with c4:

        st.markdown("### :material/route:")

        feature_card(
            "Learning Roadmap",
            "Receive a structured learning "
            "plan with weekly milestones.",
            "#2DD4BF"
        )

    if st.button(
        "Start Career Assessment",
        icon=":material/arrow_forward:",
        use_container_width=True
    ):

        navigate("New Assessment")
        st.rerun()

    st.divider()

    section_header(
        "RECENT ACTIVITY",
        "Previous assessments"
    )

    history = get_history(user["id"])

    if history:

        st.dataframe(
            history[:5],
            hide_index=True,
            use_container_width=True,
            column_config={
                "id": "ID",
                "selected_role": "Career Role",
                "match_score": st.column_config.NumberColumn(
                    "Skill Match (%)",
                    format="%.2f"
                ),
                "created_at": "Assessment Date (UTC)"
            }
        )

    else:

        st.info(
            "No assessments yet. Start your first "
            "career assessment to discover your path.",
            icon=":material/info:"
        )


# ==========================================
# ASSESSMENT PAGE
# ==========================================

def assessment_page():

    hero(
        "AI CAREER ASSESSMENT",
        "Discover your ideal career",
        "Tell us about your background, existing "
        "skills and interests. Our AI workflow "
        "will create a personalized career strategy."
    )

    with st.form("assessment_form"):

        st.subheader(
            ":material/person: Professional Profile"
        )

        col1, col2 = st.columns(2)

        with col1:

            education = st.text_input(
                "Educational background",
                placeholder="Computer Science Engineering"
            )

            interests = st.selectbox(
                "Career interest",
                [
                    "Artificial Intelligence",
                    "Software Development",
                    "Web Development",
                    "Data Science",
                    "Cloud Computing",
                    "Cybersecurity",
                    "Software Testing"
                ]
            )

        with col2:

            experience = st.selectbox(
                "Experience level",
                [
                    "Beginner",
                    "Intermediate",
                    "Advanced",
                    "Professional"
                ]
            )

            hours = st.slider(
                "Daily learning hours",
                min_value=1,
                max_value=8,
                value=2
            )

        st.divider()

        st.subheader(
            ":material/code: Technical Skills"
        )

        skills = st.multiselect(
            "Select your existing skills",
            options=get_available_skills(),
            placeholder="Choose your technical skills"
        )

        additional_skills = st.text_input(
            "Additional skills (optional)",
            placeholder="Enter skills separated by commas"
        )

        st.caption(
            "Your profile will be processed by MCP "
            "tools and sent to Gemini for career guidance. "
            "Avoid entering sensitive personal information."
        )

        submitted = st.form_submit_button(
            "Generate AI Career Strategy",
            icon=":material/auto_awesome:",
            use_container_width=True
        )

    if submitted:

        all_skills = skills + [
            skill.strip()
            for skill in additional_skills.split(",")
            if skill.strip()
        ]

        if not education.strip():

            st.warning(
                "Please enter your educational background."
            )

        elif not all_skills:

            st.warning(
                "Please select at least one skill."
            )

        else:

            profile = {
                "skills": all_skills,
                "education": education.strip(),
                "interests": interests,
                "experience": experience,
                "hours_per_day": hours
            }

            try:

                with st.status(
                    "Executing AI career workflow...",
                    expanded=True
                ) as status:

                    st.write(
                        "Connecting to MCP tools..."
                    )

                    st.write(
                        "Running LangGraph career agent..."
                    )

                    result = run_career_agent(profile)

                    for step in result["workflow_trace"]:

                        st.write(step)

                    save_assessment(
                        st.session_state.user["id"],
                        result
                    )

                    st.session_state.latest_result = result

                    status.update(
                        label="Career assessment completed",
                        state="complete",
                        expanded=False
                    )

                st.success(
                    "Your personalized career strategy "
                    "has been generated and saved."
                )

            except Exception as error:

                st.error(
                    "Assessment failed. Check the terminal "
                    "for details and try again."
                )

                print("Assessment Error:", error)

    if st.session_state.latest_result:

        render_results(
            st.session_state.latest_result
        )



# ==========================================
# ASSESSMENT RESULTS
# ==========================================

def render_results(result):

    gap = result.get("skill_gap", {})
    roadmap = result.get("roadmap", {})

    st.divider()

    hero(
        "YOUR PERSONALIZED CAREER STRATEGY",
        result["selected_role"],
        result.get(
            "selection_reason",
            "Your recommended career path."
        )
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Skill Match",
        f"{gap.get('match_percentage', 0):.2f}%"
    )

    c2.metric(
        "Skill Gap",
        f"{gap.get('gap_percentage', 0):.2f}%"
    )

    c3.metric(
        "Skills to Develop",
        len(gap.get("missing_skills", []))
    )

    c4.metric(
        "Learning Duration",
        f"{roadmap.get('total_weeks', 0)} weeks"
    )

    trace = result.get("workflow_trace", [])

    if any(
        step.startswith("Fallback")
        for step in trace
    ):

        st.warning(
            "Some AI operations used fallback results. "
            "See the Agent Workflow tab for details."
        )

    st.write("")

    tabs = st.tabs([
        "Career Matches",
        "Skill Gap",
        "Learning Roadmap",
        "AI Report",
        "Agent Workflow"
    ])


    # --------------------------------------
    # CAREER RECOMMENDATIONS
    # --------------------------------------

    with tabs[0]:

        section_header(
            "CAREER INTELLIGENCE",
            "Recommended career opportunities"
        )

        for index, job in enumerate(
            result.get("recommendations", []), 1
        ):

            role = escape(job["role"])
            domain = escape(job["domain"])
            description = escape(job["description"])
            score = job["match_percentage"]

            st.html(f"""
            <div class="role-card">

                <div style="
                    color:#818CF8;
                    font-size:11px;
                    letter-spacing:1px;
                    font-weight:700;
                ">
                    RECOMMENDATION {index:02d}
                </div>

                <h3>{role}</h3>

                <div style="color:#94A3B8;">
                    {domain}
                </div>

                <p style="margin-top:12px;">
                    {description}
                </p>

                <div style="
                    color:#2DD4BF;
                    font-weight:700;
                    font-size:26px;
                    margin-top:15px;
                ">
                    {score:.2f}%
                </div>

                <div style="
                    color:#94A3B8;
                    font-size:12px;
                ">
                    SKILL MATCH
                </div>

                <div style="
                    background:#293952;
                    height:8px;
                    border-radius:10px;
                    margin-top:12px;
                    overflow:hidden;
                ">
                    <div style="
                        background:linear-gradient(
                            90deg,#6366F1,#2DD4BF
                        );
                        width:{score}%;
                        height:100%;
                        border-radius:10px;
                    "></div>
                </div>

            </div>
            """)

            if job.get("interest_match"):

                st.caption(
                    ":material/check_circle: "
                    "Matches your career interest"
                )

        st.caption(
            "Recommendations use skill overlap and "
            "interest-based ranking. "
            "These are mock career roles, not live vacancies."
        )


    # --------------------------------------
    # SKILL GAP ANALYSIS
    # --------------------------------------

    with tabs[1]:

        section_header(
            "COMPETENCY ANALYSIS",
            "Understand your skill readiness"
        )

        st.markdown("#### Overall skill coverage")

        st.progress(
            gap.get("match_percentage", 0) / 100,
            text=(
                f"{gap.get('match_percentage', 0):.2f}% "
                "of listed required skills matched"
            )
        )

        left, right = st.columns(2)

        with left:

            st.markdown(
                "### :material/check_circle: Existing Skills"
            )

            skill_tags(
                gap.get("matched_skills", []),
                "#064E3B",
                "#6EE7B7"
            )

        with right:

            st.markdown(
                "### :material/trending_up: Skills to Develop"
            )

            skill_tags(
                gap.get("missing_skills", []),
                "#78350F",
                "#FCD34D"
            )

        st.divider()

        st.subheader("Required skill comparison")

        matched = gap.get("matched_skills", [])

        for skill in gap.get("required_skills", []):

            col1, col2 = st.columns([3, 1])

            col1.write(skill)

            if skill in matched:

                col2.markdown(
                    ":green[:material/check_circle: Matched]"
                )

            else:

                col2.markdown(
                    ":orange[:material/pending: To Learn]"
                )

        st.caption(
            "Skill match is based on self-reported skills, "
            "not a verified proficiency examination."
        )


    
    # --------------------------------------
    # LEARNING ROADMAP
    # --------------------------------------

    with tabs[2]:

        section_header(
            "PERSONALIZED DEVELOPMENT",
            "Your step-by-step learning roadmap"
        )

        left, right = st.columns(2)

        left.metric(
            "Daily Commitment",
            f"{roadmap.get('hours_per_day', 0)} hours"
        )

        right.metric(
            "Estimated Total Hours",
            sum(
                item["estimated_hours"]
                for item in roadmap.get("roadmap", [])
            )
        )

        st.write("")

        for item in roadmap.get("roadmap", []):

            activities = "".join(
                f"<li>{escape(activity)}</li>"
                for activity in item["activities"]
            )

            st.html(f"""
            <div class="roadmap-card">

                <div style="
                    display:inline-block;
                    background:#134E4A;
                    color:#5EEAD4;
                    padding:6px 12px;
                    border-radius:6px;
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:1px;
                ">
                    WEEK {escape(item['week'])}
                </div>

                <h3 style="margin-top:15px;">
                    {escape(item['skill'])}
                </h3>

                <p style="color:#94A3B8;">
                    {escape(item['objective'])}
                </p>

                <div style="
                    background:#0F192B;
                    padding:15px;
                    border-radius:10px;
                    margin:15px 0;
                ">

                    <div style="
                        color:#A5B4FC;
                        font-size:12px;
                        font-weight:700;
                    ">
                        LEARNING ACTIVITIES
                    </div>

                    <ul style="
                        color:#CBD5E1;
                        line-height:2;
                        margin-top:10px;
                    ">
                        {activities}
                    </ul>

                </div>

                <div style="
                    color:#2DD4BF;
                    font-size:13px;
                    font-weight:600;
                ">
                    Estimated commitment:
                    {item['estimated_hours']} hours
                </div>

            </div>
            """)

        st.caption(
            "Learning durations are estimates and "
            "do not guarantee mastery or employment."
        )

    # --------------------------------------
    # AI CAREER REPORT
    # --------------------------------------

    with tabs[3]:

        section_header(
            "AI-GENERATED INSIGHTS",
            "Professional career guidance report"
        )

        st.markdown(
            result.get(
                "final_report",
                "Report unavailable."
            )
        )

        st.download_button(
            "Download Career Report",
            data=result.get("final_report", ""),
            file_name="CareerCompass_Report.md",
            mime="text/markdown",
            icon=":material/download:",
            use_container_width=True
        )


    # --------------------------------------
    # LANGGRAPH WORKFLOW
    # --------------------------------------

    with tabs[4]:

        section_header(
            "AGENTIC AI OBSERVABILITY",
            "Workflow execution trace"
        )

        st.caption(
            "Actual execution steps recorded by "
            "the LangGraph career agent."
        )

        for index, step in enumerate(trace, 1):

            if step.startswith("MCP"):

                color = "#2DD4BF"
                category = "MCP TOOL"

            elif step.startswith("AI Agent"):

                color = "#A78BFA"
                category = "GEMINI AI"

            elif step.startswith("Fallback"):

                color = "#F87171"
                category = "FALLBACK"

            else:

                color = "#FBBF24"
                category = "LANGGRAPH ROUTING"

            st.html(f"""
                    <div class="workflow-step"
                        style="
                            border-left:4px solid {color};
                            display:flex;
                            align-items:center;
                            gap:18px;
                        ">

                        <div style="
                            min-width:42px;
                            height:42px;
                            border-radius:10px;
                            background:{color}20;
                            color:{color};
                            display:flex;
                            align-items:center;
                            justify-content:center;
                            font-size:16px;
                            font-weight:800;
                        ">
                            {index:02d}
                        </div>

                        <div style="flex:1;">

                            <div style="
                                color:{color};
                                font-size:10px;
                                font-weight:700;
                                letter-spacing:1.5px;
                            ">
                                {category}
                            </div>

                            <div style="
                                color:#E2E8F0;
                                font-size:16px;
                                font-weight:600;
                                margin-top:7px;
                            ">
                                {escape(step)}
                            </div>

                        </div>

                        <div style="
                            color:{color};
                            font-size:12px;
                            font-weight:600;
                        ">
                            {"FALLBACK" if step.startswith("Fallback") else "COMPLETED"}
                        </div>

                    </div>
                    """)

        st.divider()

        st.subheader("LangGraph architecture")

        st.graphviz_chart("""
                digraph CareerCompass {

                    rankdir=TB;

                    graph [
                        bgcolor="transparent",
                        fontcolor="#E2E8F0"
                    ];

                    node [
                        shape=box,
                        style="rounded,filled",
                        color="#818CF8",
                        fillcolor="#152136",
                        fontcolor="#E2E8F0",
                        fontname="Arial"
                    ];

                    edge [
                        color="#94A3B8",
                        fontcolor="#CBD5E1",
                        fontname="Arial"
                    ];

                    Start [shape=oval];
                    End [shape=oval];

                    Assessment [label="Skill Assessment (MCP)"];
                    Search [label="Career Search (MCP)"];

                    Advisor [
                        label="Career Advisor (Gemini)",
                        color="#A78BFA"
                    ];

                    Gap [label="Skill Gap Analysis (MCP)"];

                    Decision [
                        label="Missing Skills?",
                        shape=diamond,
                        color="#FBBF24"
                    ];

                    Learning [
                        label="Learning Roadmap (MCP)"
                    ];

                    Portfolio [
                        label="Portfolio Roadmap (MCP)"
                    ];

                    Report [
                        label="Final Report (Gemini)",
                        color="#A78BFA"
                    ];

                    Start -> Assessment;
                    Assessment -> Search;
                    Search -> Advisor;
                    Advisor -> Gap;
                    Gap -> Decision;

                    Decision -> Learning [label="Yes"];
                    Decision -> Portfolio [label="No"];

                    Learning -> Report;
                    Portfolio -> Report;
                    Report -> End;
                }
                """)

        st.caption(
            "Architecture diagram of the implemented "
            "workflow. The trace above shows the "
            "branch executed for this assessment."
        )

        with st.expander("View structured agent output"):

            st.json(result)


# ==========================================
# ASSESSMENT HISTORY PAGE
# ==========================================

def history_page():

    hero(
        "CAREER DEVELOPMENT JOURNAL",
        "Assessment history",
        "Review your previous career assessments, "
        "skill gaps and personalized learning plans."
    )

    user_id = st.session_state.user["id"]

    history = get_history(user_id)

    if not history:

        st.info(
            "You have not completed any assessments yet."
        )

        return

    st.dataframe(
        history,
        hide_index=True,
        use_container_width=True,
        column_config={
            "id": "Assessment ID",
            "selected_role": "Recommended Career",
            "match_score": st.column_config.NumberColumn(
                "Skill Match (%)",
                format="%.2f"
            ),
            "created_at": "Created At (UTC)"
        }
    )

    options = {
        (
            f"#{item['id']} | "
            f"{item['selected_role']} | "
            f"{item['created_at']}"
        ): item["id"]
        for item in history
    }

    selected = st.selectbox(
        "Select an assessment to view",
        list(options.keys())
    )

    result = get_assessment(
        user_id,
        options[selected]
    )

    if result:

        render_results(result)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

def main():

    if st.session_state.user is None:

        authentication_page()

        return

    render_sidebar()

    page = st.session_state.page

    if page == "Dashboard":

        dashboard_page()

    elif page == "New Assessment":

        assessment_page()

    elif page == "Assessment History":

        history_page()


if __name__ == "__main__":

    main()
