import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="GitHub Growth Assistant",
    page_icon="🚀",
    layout="wide"
)

# ==========================================
# STYLING
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html,
body,
[class*="css"]{
    font-family:'Inter',sans-serif;
}

/* =======================================
   COLORS
======================================= */

:root{

    --bg:#F5F3EF;
    --card:#FFFFFF;

    --primary:#A89584;
    --secondary:#D7CFC6;

    --text:#2B2B2B;
    --muted:#777777;

    --border:#E9E4DE;

    --shadow:
    0 10px 35px rgba(0,0,0,.05);
}

/* =======================================
   APP
======================================= */

.stApp{

background:

radial-gradient(
circle at top left,
rgba(215,207,198,.60),
transparent 35%
),

radial-gradient(
circle at top right,
rgba(168,149,132,.12),
transparent 30%
),

radial-gradient(
circle at bottom left,
rgba(215,207,198,.30),
transparent 35%
),

linear-gradient(
180deg,
#FAF9F7,
#F2EFEB
);

color:var(--text);
}

.block-container{

max-width:1400px;

padding-top:2rem;

padding-bottom:4rem;
}

/* =======================================
   TYPOGRAPHY
======================================= */

h1,h2,h3,h4{

color:var(--text)!important;

font-weight:700!important;

letter-spacing:-0.5px;
}

h3{

font-size:24px!important;

margin-bottom:18px!important;
}

p{

color:var(--muted);
}

/* =======================================
   HERO
======================================= */

.hero{

.hero{

background:rgba(255,255,255,.82);

backdrop-filter:blur(25px);

border:1px solid rgba(255,255,255,.95);

box-shadow:var(--shadow);

margin-bottom:35px;
}

.hero-title{

font-size:60px;

font-weight:800;

color:#2B2B2B;

margin-bottom:10px;

letter-spacing:-2px;
}

.hero-sub{

font-size:18px;

color:#777;

line-height:1.7;
}

/* =======================================
   SEARCH
======================================= */

.stTextInput input{

background:white!important;

color:#2B2B2B!important;

caret-color:#A89584!important;

height:62px!important;

font-size:16px!important;

border-radius:18px!important;

border:1px solid var(--border)!important;

padding-left:18px!important;

box-shadow:none!important;
}

.stTextInput input::placeholder{

color:#999!important;
}

/* =======================================
   BUTTON
======================================= */

.stButton button{

height:62px;

width:100%;

min-width:180px;

font-size:17px;

font-weight:700;

border-radius:18px;

background:#8B7868;

color:white;
}
/* =======================================
   METRIC CARDS
======================================= */

.metric{

background:rgba(255,255,255,.75);

backdrop-filter:blur(16px);

border:1px solid rgba(255,255,255,.8);

padding:36px 24px;

border-radius:26px;

box-shadow:var(--shadow);

text-align:center;

min-height:170px;

display:flex;

flex-direction:column;

justify-content:center;
}

.metric-value{

font-size:56px;

font-weight:800;

color:#8E7C6D;

line-height:1;
}

.metric-label{

font-size:15px;

color:#777;

margin-top:10px;
}

/* =======================================
   TABS
======================================= */

.stTabs{

margin-top:40px;
}

.stTabs [data-baseweb="tab-list"]{

gap:12px;
}

.stTabs [data-baseweb="tab"]{

background:#FFFFFF;

border:1px solid #DDD7D1;

border-radius:14px;

padding:12px 24px;

font-weight:700;

color:#2B2B2B !important;
}

.stTabs [aria-selected="true"]{

background:#6F5F52 !important;

color:white !important;

border:none !important;
}

/* =======================================
   CARDS
======================================= */

.section-card{

background:white;

padding:24px;

border-radius:24px;

border:1px solid var(--border);

box-shadow:var(--shadow);

margin-bottom:20px;
}

.feedback-card{

background:white;

border:1px solid var(--border);

padding:26px;

border-radius:24px;

box-shadow:var(--shadow);

line-height:1.8;

color:#444;
}

/* =======================================
   SKILLS
======================================= */

.skill-pill{

display:inline-block;

padding:10px 16px;

margin:6px;

border-radius:999px;

background:#F3EFEB;

color:#4A4A4A;

font-size:14px;

font-weight:600;
}

/* =======================================
   PLOTLY
======================================= */

.js-plotly-plot{

background:white!important;

border-radius:24px;

padding:12px;

border:1px solid var(--border);

box-shadow:var(--shadow);
}

/* =======================================
   DATAFRAME
======================================= */

[data-testid="stDataFrame"]{

background:white!important;

border-radius:24px!important;

overflow:hidden;

border:1px solid var(--border);

box-shadow:var(--shadow);
}

/* =======================================
   METRICS WIDGET
======================================= */

[data-testid="metric-container"]{

background:white!important;

border-radius:22px;

border:1px solid var(--border);

padding:18px;

box-shadow:var(--shadow);
}

/* =======================================
   ALERTS
======================================= */

[data-testid="stAlert"]{

border-radius:20px!important;
}

/* =======================================
   HIDE STREAMLIT
======================================= */

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HERO
# ==========================================

st.markdown("""
<div class="hero">

<div class="hero-title">
GitHub Growth Assistant
</div>

<div class="hero-sub">
Analyze repositories, discover strengths, identify growth opportunities,
evaluate portfolio quality, and get AI-powered career insights.
</div>

</div>
""", unsafe_allow_html=True)

# ==========================================
# SEARCH
# ==========================================

col1, col2 = st.columns([4,2])

with col1:
    username = st.text_input(
        "GitHub Username",
        placeholder="Enter GitHub username..."
    )

with col2:
    st.write("")
    st.write("")
    analyze = st.button("Analyze")

# ==========================================
# ANALYSIS
# ==========================================

if analyze:

    try:

        with st.spinner("Analyzing profile..."):

            data = requests.get(
                f"http://127.0.0.1:8000/analyze/{username}"
            ).json()

        if "error" in data:

            st.error(data["error"])

        else:

            profile = data["profile"]
            analytics = data["analytics"]
            portfolio = data["portfolio"]

            repos = pd.DataFrame(
                data["repos"]
            )

            # =====================
            # METRICS
            # =====================

            c1,c2,c3,c4 = st.columns(4)

            metrics = [

                (
                    profile.get("followers",0),
                    "Followers"
                ),

                (
                    profile.get("public_repos",0),
                    "Repositories"
                ),

                (
                    analytics.get("growth_score",0),
                    "Growth Score"
                ),

                (
                    portfolio.get("portfolio_score",0),
                    "Portfolio Score"
                )
            ]

            for col,m in zip(
                [c1,c2,c3,c4],
                metrics
            ):

                with col:

                    st.markdown(
f"""
<div class="metric">

<div class="metric-value">
{m[0]}
</div>

<div class="metric-label">
{m[1]}
</div>

</div>
""",
unsafe_allow_html=True
)

            # =====================
            # TABS
            # =====================

            overview_tab, ai_tab, project_tab = st.tabs([
                "Overview",
                "AI Coach",
                "Projects"
            ])

            # =====================
            # OVERVIEW
            # =====================

            with overview_tab:

                left,right = st.columns([1,1])

                with left:

                    st.markdown("### Top Skills")

                    st.markdown(
                        "<div class='section-card'>",
                        unsafe_allow_html=True
                    )

                    for skill in analytics.get(
                        "top_skills",
                        []
                    ):

                        st.markdown(
                            f"<span class='skill-pill'>{skill}</span>",
                            unsafe_allow_html=True
                        )

                    st.markdown(
                        "</div>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        "### Recommended Skills"
                    )

                    st.markdown(
                        "<div class='section-card'>",
                        unsafe_allow_html=True
                    )

                    for skill in data.get(
                        "recommended_skills",
                        []
                    ):

                        st.markdown(
                            f"<span class='skill-pill'>{skill}</span>",
                            unsafe_allow_html=True
                        )

                    st.markdown(
                        "</div>",
                        unsafe_allow_html=True
                    )

                with right:

                    if analytics.get(
                        "language_stats"
                    ):

                        fig = px.pie(

                            names=list(
                                analytics[
                                    "language_stats"
                                ].keys()
                            ),

                            values=list(
                                analytics[
                                    "language_stats"
                                ].values()
                            ),

                            hole=0.55,

                            color_discrete_sequence=[
    "#6F5F52",  # dark brown
    "#9B8878",  # medium brown
    "#C1B4A8",  # warm beige
    "#DDD3CA",  # light beige
    "#B29D8A",  # accent
]
                        ) 
                        fig.update_traces(
    textinfo="percent+label",
    textfont_size=13
)

                        fig.update_layout(

                            paper_bgcolor="rgba(0,0,0,0)",

                            plot_bgcolor="rgba(0,0,0,0)",

                            font=dict(
                                family="Inter",
                                color="#2B2B2B"
                            ),

                            height=450
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

            # =====================
            # AI TAB
            # =====================

            with ai_tab:

                st.markdown(
                    "### AI Career Coach"
                )

                st.markdown(
f"""
<div class="feedback-card">
{data.get("ai_feedback","No feedback available")}
</div>
""",
unsafe_allow_html=True
)

                st.markdown("<br>", unsafe_allow_html=True)

                a,b = st.columns(2)

                with a:

                    st.metric(
                        "Resume Score",
                        data.get(
                            "resume",
                            {}
                        ).get(
                            "resume_score",
                            0
                        )
                    )

                with b:

                    st.metric(
                        "README Score",
                        data.get(
                            "resume",
                            {}
                        ).get(
                            "readme_score",
                            0
                        )
                    )

            # =====================
            # PROJECTS
            # =====================

            with project_tab:

                st.dataframe(
                    repos,
                    height=500,
                    use_container_width=True
                )

    except Exception as e:

        st.error(
            str(e)
        )

