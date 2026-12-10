
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Eagles Hill | Trey McKenney Analytics",
    page_icon="🏀",
    layout="wide"
)

# --------------------------------------------------
# COLORS
# --------------------------------------------------

NAVY = "#071426"
MAIZE = "#FFCB05"
CYAN = "#00D9FF"
WHITE = "#F4F8FF"
MUTED = "#9CB0C9"

# --------------------------------------------------
# FUTURISTIC DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 10%, #12365b 0%, transparent 32%),
        linear-gradient(135deg, #06101f 0%, #0a1c33 55%, #071426 100%);
    color: #F4F8FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

h1, h2, h3 {
    color: #FFCB05 !important;
    letter-spacing: 1px;
}

p, label, span {
    color: #F4F8FF;
}

.hero {
    background: linear-gradient(110deg, #102c4b, #071426);
    border: 1px solid #00D9FF;
    border-radius: 18px;
    padding: 30px;
    box-shadow: 0 0 25px rgba(0,217,255,0.12);
    margin-bottom: 25px;
}

.hero-title {
    font-size: 38px;
    font-weight: 900;
    color: #FFCB05;
    letter-spacing: 3px;
}

.hero-subtitle {
    font-size: 15px;
    color: #00D9FF;
    letter-spacing: 3px;
}

.section {
    border-left: 4px solid #00D9FF;
    padding-left: 13px;
    margin-top: 28px;
    margin-bottom: 15px;
}

.metric-card {
    background: linear-gradient(145deg, #102b49, #08172a);
    border: 1px solid rgba(0,217,255,0.45);
    border-radius: 13px;
    padding: 17px;
    text-align: center;
    min-height: 115px;
}

.metric-label {
    color: #9CB0C9;
    font-size: 13px;
    letter-spacing: 2px;
}

.metric-value {
    color: #FFCB05;
    font-size: 32px;
    font-weight: 900;
}

.metric-note {
    color: #00D9FF;
    font-size: 11px;
}

.info-card {
    background: #0B2038;
    border: 1px solid #24496b;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.footer {
    text-align: center;
    color: #9CB0C9;
    border-top: 1px solid #24496b;
    padding-top: 20px;
    margin-top: 45px;
    font-size: 12px;
    letter-spacing: 2px;
}

div[data-testid="stMetric"] {
    background: #102b49;
    border: 1px solid #00D9FF;
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #9CB0C9;
}

div[data-testid="stMetricValue"] {
    color: #FFCB05;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">EAGLES HILL</div>
    <div style="font-size:20px; font-weight:800; color:#F4F8FF;">
        SPORTS ANALYTICS & BROADCASTING
    </div>
    <div class="hero-subtitle">
        TURNING BASKETBALL DATA INTO STORIES
    </div>
    <br>
    <div style="color:#F4F8FF;">
        ANALYZE. &nbsp; UNDERSTAND. &nbsp; TEACH. &nbsp; COMMUNICATE.
    </div>
</div>
""", unsafe_allow_html=True)

st.caption("UNIVERSITY OF MICHIGAN MEN'S BASKETBALL | 2026–27 SEASON")

# --------------------------------------------------
# 01 | PLAYER SPOTLIGHT
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>01 | PLAYER SPOTLIGHT</h2></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div style="
    background: linear-gradient(135deg,#071426,#12365b,#071426);
    background:
        radial-gradient(circle at 50% 40%, #174a70 0%, transparent 40%),
        linear-gradient(135deg,#071426,#12365b,#071426);
   border: 2px solid #00D9FF;
   border-radius: 20px;
   padding: 55px 20px;
   text-align: center;
   box-shadow: 0 0 25px rgba(0,217,255,.25);
    position: relative;
">
    <div style="color:#00D9FF; letter-spacing:4px;">
        EAGLES HILL | PLAYER SPOTLIGHT
    <div style="
        color:#00D9FF;
        letter-spacing:4px;
        font-size:13px;
        font-weight:bold;
    ">
        EAGLES HILL | FEATURED ATHLETE
   </div>
    <div style="font-size:85px; margin:20px;">

    <div style="
        font-size:100px;
        margin:25px 0;
        text-shadow:0 0 25px #00D9FF;
    ">
       🏀
   </div>

   <div style="
       color:#FFCB05;
        font-size:36px;
        font-size:38px;
       font-weight:900;
       letter-spacing:3px;
   ">
       TREY McKENNEY
   </div>

   <div style="
       color:white;
       font-size:16px;
        letter-spacing:3px;
        letter-spacing:4px;
       margin-top:12px;
   ">
       MICHIGAN WOLVERINES
   </div>

   <div style="
       color:#00D9FF;
       font-size:12px;
       margin-top:25px;
        letter-spacing:2px;
        letter-spacing:3px;
   ">
       PLAYER PERFORMANCE • DATA • STORYTELLING
   </div>

    <div style="
        width:65%;
        height:2px;
        background:linear-gradient(90deg,transparent,#00D9FF,transparent);
        margin:30px auto 0 auto;
    ">
    </div>

    <div style="
        color:#FFCB05;
        font-size:12px;
        margin-top:20px;
        letter-spacing:3px;
    ">
        ANALYZE THE GAME. TELL THE STORY.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="info-card">
    <h2 style="margin-bottom:5px;">THE PLAYER BEHIND THE NUMBERS</h2>
    <p style="color:#00D9FF;">
        MICHIGAN WOLVERINES | GUARD
    </p>
    <p>
        This player spotlight explores Trey's offensive production,
        shooting performance, and impact on the court through
        basketball statistics and visual storytelling.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 02 | PLAYER PERFORMANCE
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>02 | PLAYER PERFORMANCE</h2></div>',
    unsafe_allow_html=True
)

# Provisional calculated totals used in this prototype.
# Verify against the official cumulative statistics before
# presenting these as final season averages.

games_played = 11

points_total = 159 + 30
rebounds_total = 33 + 6
assists_total = 28 + 0

field_goals_made = 54 + 9
field_goals_attempted = 134 + 16

threes_made = 30 + 4
threes_attempted = 80 + 9

free_throws_made = 21 + 8
free_throws_attempted = 26 + 10

ppg = points_total / games_played
rpg = rebounds_total / games_played
apg = assists_total / games_played

fg_pct = field_goals_made / field_goals_attempted * 100
three_pct = threes_made / threes_attempted * 100
ft_pct = free_throws_made / free_throws_attempted * 100

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">POINTS PER GAME</div>
        <div class="metric-value">{ppg:.1f}</div>
        <div class="metric-note">PPG</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">REBOUNDS PER GAME</div>
        <div class="metric-value">{rpg:.1f}</div>
        <div class="metric-note">RPG</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">ASSISTS PER GAME</div>
        <div class="metric-value">{apg:.1f}</div>
        <div class="metric-note">APG</div>
    </div>
    """, unsafe_allow_html=True)

st.caption(
    "Provisional calculated 11-game averages through December 9, 2026. "
    "Verify against official season totals."
)

# --------------------------------------------------
# 03 | SHOOTING PERFORMANCE
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>03 | SHOOTING PERFORMANCE</h2></div>',
    unsafe_allow_html=True
)

shooting_data = pd.DataFrame({
    "Category": ["Field Goal %", "Three-Point %", "Free Throw %"],
    "Percentage": [fg_pct, three_pct, ft_pct]
})

fig_shooting = px.bar(
    shooting_data,
    x="Category",
    y="Percentage",
    text="Percentage",
    color="Category",
    color_discrete_sequence=[MAIZE, CYAN, "#4C8DFF"]
)

fig_shooting.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

fig_shooting.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE),
    showlegend=False,
    yaxis=dict(
        title="Shooting Percentage",
        range=[0, 100],
        gridcolor="#24496b"
    ),
    xaxis_title="",
    margin=dict(t=35, b=20)
)

st.plotly_chart(fig_shooting, use_container_width=True)

# --------------------------------------------------
# 04 | OFFENSIVE PRODUCTION
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>04 | OFFENSIVE PRODUCTION</h2></div>',
    unsafe_allow_html=True
)

production_data = pd.DataFrame({
    "Stat": ["Points", "Rebounds", "Assists"],
    "Per Game": [ppg, rpg, apg]
})

fig_production = px.bar(
    production_data,
    x="Stat",
    y="Per Game",
    text="Per Game",
    color="Stat",
    color_discrete_sequence=[MAIZE, CYAN, "#4C8DFF"]
)

fig_production.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside"
)

fig_production.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE),
    showlegend=False,
    yaxis=dict(
        title="Average Per Game",
        gridcolor="#24496b"
    ),
    xaxis_title="",
    margin=dict(t=35, b=20)
)

st.plotly_chart(fig_production, use_container_width=True)

# --------------------------------------------------
# 05 | PLAYER PERFORMANCE RADAR
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>05 | PLAYER PERFORMANCE RADAR</h2></div>',
    unsafe_allow_html=True
)

benchmarks = {
    "Scoring": 20.0,
    "Rebounding": 8.0,
    "Playmaking": 5.0,
    "Field Goal": 50.0,
    "Three Point": 40.0,
    "Free Throw": 85.0
}

radar_labels = [
    "Scoring",
    "Rebounding",
    "Playmaking",
    "Field Goal",
    "Three Point",
    "Free Throw"
]

radar_values = [
    min(ppg / benchmarks["Scoring"] * 100, 150),
    min(rpg / benchmarks["Rebounding"] * 100, 150),
    min(apg / benchmarks["Playmaking"] * 100, 150),
    min(fg_pct / benchmarks["Field Goal"] * 100, 150),
    min(three_pct / benchmarks["Three Point"] * 100, 150),
    min(ft_pct / benchmarks["Free Throw"] * 100, 150)
]

fig_radar = go.Figure()

fig_radar.add_trace(go.Scatterpolar(
    r=radar_values + [radar_values[0]],
    theta=radar_labels + [radar_labels[0]],
    fill="toself",
    name="Trey McKenney",
    line=dict(color=CYAN, width=3),
    fillcolor="rgba(0,217,255,0.22)"
))

fig_radar.update_layout(
    polar=dict(
        bgcolor="rgba(0,0,0,0)",
        radialaxis=dict(
            visible=True,
            range=[0, 150],
            tickfont=dict(color=MUTED),
            gridcolor="#24496b"
        ),
        angularaxis=dict(
            tickfont=dict(color=WHITE, size=12),
            gridcolor="#24496b"
        )
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE),
    showlegend=False,
    margin=dict(t=35, b=35, l=50, r=50)
)

st.plotly_chart(fig_radar, use_container_width=True)

st.caption(
    "Radar values are normalized against illustrative benchmarks, "
    "not league rankings. A score of 100 represents the benchmark."
)

# --------------------------------------------------
# 06 | RUTGERS GAME SPOTLIGHT
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>06 | GAME SPOTLIGHT: RUTGERS</h2></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <h2>DECEMBER 9, 2026</h2>
    <p style="color:#00D9FF;">MICHIGAN AT RUTGERS</p>
    <h1 style="font-size:42px;">30 POINTS</h1>
    <p>
        Trey McKenney recorded a career-high 30 points against Rutgers,
        adding 6 rebounds. He shot 9-for-16 from the field,
        including 4-for-9 from three-point range.
    </p>
    <p style="color:#FFCB05;">
        FINAL SCORE: RUTGERS 83 | MICHIGAN 73
    </p>
</div>
""", unsafe_allow_html=True)

game_col1, game_col2, game_col3 = st.columns(3)

with game_col1:
    st.metric("POINTS", "30")

with game_col2:
    st.metric("REBOUNDS", "6")

with game_col3:
    st.metric("THREE-POINTERS", "4")

# --------------------------------------------------
# 07 | BROADCASTER'S CORNER
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>07 | BROADCASTER\'S CORNER</h2></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <h3 style="color:#00D9FF;">THE STORY BEHIND THE NUMBERS</h3>

    <p>
        Trey McKenney's 30-point performance against Rutgers
        demonstrated his ability to create offense and score
        from multiple areas of the floor.
    </p>

    <p>
        His season averages provide a broader picture of his
        production, while the Rutgers game highlights his
        individual scoring potential.
    </p>

    <h3 style="color:#FFCB05;">BROADCAST TAKEAWAY</h3>

    <p>
        The numbers tell us what happened.
        The story helps us understand why it matters.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 08 | PROJECT MISSION
# --------------------------------------------------

st.markdown(
    '<div class="section"><h2>08 | THE EAGLES HILL MISSION</h2></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <h2>EAGLES HILL SPORTS ANALYTICS & BROADCASTING</h2>

    <p>
        Our mission is to turn basketball data into stories
        through statistics, Python, data visualization,
        and sports broadcasting.
    </p>

    <h3 style="color:#00D9FF;">
        ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.
    </h3>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    EAGLES HILL SPORTS ANALYTICS & BROADCASTING<br>
    TURNING BASKETBALL DATA INTO STORIES<br>
    UNIVERSITY OF MICHIGAN | 2026–27
</div>
""", unsafe_allow_html=True)
