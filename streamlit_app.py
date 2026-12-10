
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from pathlib import Path

# ==================================================
# EAGLES HILL SPORTS ANALYTICS
# FUTURISTIC PLAYER DASHBOARD
# ==================================================

st.set_page_config(
    page_title="EAGLES HILL | PLAYER ANALYTICS",
    page_icon="🏀",
    layout="wide"
)

# COLORS
NAVY = "#050B1D"
MAIZE = "#FFCB05"
CYAN = "#00D9FF"
WHITE = "#F4F7FF"
GRID = "#203653"

# PLAYER INFORMATION
PLAYER = "TREY McKENNEY"
TEAM = "MICHIGAN WOLVERINES"
SEASON = "2026–27"

GAMES = 11
UPDATED = "DECEMBER 9, 2026"

PPG = 17.2
RPG = 3.5

# Rutgers game performance
RUTGERS_POINTS = 30
RUTGERS_REBOUNDS = 6

# ==================================================
# PAGE DESIGN
# ==================================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 50% 0%,
        #14294A 0%, #050B1D 55%, #020611 100%);
    color: #F4F7FF;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #FFCB05 !important;
    letter-spacing: 1.5px;
}

p, label {
    color: #F4F7FF;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,#102442,#071326);
    border: 1px solid #00D9FF;
    border-radius: 12px;
    padding: 18px 15px;
    box-shadow: 0 0 14px rgba(0,217,255,.12);
}

[data-testid="stMetricLabel"] {
    color: #00D9FF !important;
    letter-spacing: 1px;
}

[data-testid="stMetricValue"] {
    color: #FFCB05 !important;
    font-weight: 800;
}

hr {
    border-color: #00D9FF;
    opacity: .5;
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# MAIN BANNER
# ==================================================

st.markdown("""
<div style="
background:linear-gradient(110deg,#09162E,#102C50,#071326);
border:1px solid #00D9FF;
border-radius:16px;
padding:28px;
text-align:center;
box-shadow:0 0 25px rgba(0,217,255,.18);
">
<div style="color:#00D9FF;font-size:13px;
letter-spacing:5px;font-weight:bold;">
EAGLES HILL PRESENTS
</div>
<h1 style="color:#FFCB05;font-size:36px;margin:12px 0;">
SPORTS ANALYTICS
</h1>
<div style="color:white;font-size:15px;letter-spacing:3px;">
TURNING BASKETBALL DATA INTO STORIES
</div>
<div style="color:#00D9FF;font-size:12px;
margin-top:18px;letter-spacing:3px;">
ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.
</div>
</div>
""", unsafe_allow_html=True)

st.write("")

# ==================================================
# PLAYER SPOTLIGHT WITH ACTION PHOTO
# ==================================================

st.header("PLAYER SPOTLIGHT // 001")

photo_path = Path("trey_action.jpg")

if photo_path.exists():
    st.image(
        str(photo_path),
        caption="Trey McKenney | Michigan Wolverines",
        width=650
    )
else:
    st.warning(
        "Add the licensed action photo to the repository "
        "as trey_action.jpg to display it here."
    )

st.markdown("""
<div style="
border-left:5px solid #FFCB05;
padding:12px 18px;
background:rgba(0,217,255,.05);
">
<div style="color:#00D9FF;letter-spacing:3px;font-size:12px;">
MICHIGAN BASKETBALL
</div>
<div style="color:#FFCB05;font-size:32px;font-weight:900;">
TREY McKENNEY
</div>
<div style="color:white;letter-spacing:2px;">
#1 | MICHIGAN WOLVERINES | 2026–27
</div>
</div>
""", unsafe_allow_html=True)

st.write("")

a, b, c = st.columns(3)
a.metric("GAMES TRACKED", GAMES)
b.metric("SCORING AVERAGE", f"{PPG:.1f} PPG")
c.metric("LAST UPDATED", "DEC 9, 2026")

st.divider()

# ==================================================
# PLAYER PERFORMANCE
# ==================================================

st.header("01 // PLAYER PERFORMANCE")

col1, col2, col3 = st.columns(3)

col1.metric("POINTS PER GAME", f"{PPG:.1f}")
col2.metric("REBOUNDS PER GAME", f"{RPG:.1f}")
col3.metric("CAREER-HIGH GAME", "30 POINTS")

st.caption(
    "Season averages are calculated from the available "
    "10-game averages and the Rutgers game. Verify against "
    "the official cumulative statistics before publication."
)

st.divider()

# ==================================================
# OFFENSIVE PRODUCTION
# ==================================================

st.header("02 // OFFENSIVE PRODUCTION")

production = pd.DataFrame({
    "Category": ["Points Per Game", "Rebounds Per Game"],
    "Average": [PPG, RPG]
})

fig = px.bar(
    production,
    x="Category",
    y="Average",
    color="Category",
    text="Average",
    color_discrete_sequence=[MAIZE, CYAN]
)

fig.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside"
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE),
    showlegend=False,
    yaxis_title="PER GAME AVERAGE",
    xaxis_title="",
    yaxis=dict(gridcolor=GRID),
    margin=dict(l=20,r=20,t=30,b=20)
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ==================================================
# RUTGERS GAME SPOTLIGHT
# ==================================================

st.header("03 // GAME SPOTLIGHT")

g1, g2 = st.columns(2)

g1.metric("POINTS VS RUTGERS", "30")
g2.metric("REBOUNDS VS RUTGERS", "6")

st.markdown("""
<div style="
background:linear-gradient(120deg,#102442,#071326);
border:1px solid #FFCB05;
border-radius:14px;
padding:22px;
">
<div style="color:#00D9FF;letter-spacing:3px;font-size:12px;">
THE STORY BEHIND THE NUMBERS
</div>
<h3 style="color:#FFCB05;">
A CAREER-HIGH PERFORMANCE
</h3>
<p style="color:white;">
Trey McKenney scored a career-high 30 points against
Rutgers on December 9, leading Michigan's offense.
</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================================
# PLAYER RADAR CHART
# ==================================================

st.header("04 // PLAYER PERFORMANCE RADAR")

categories = [
    "Points",
    "Rebounds"
]

player_values = [
    (PPG / 20) * 100,
    (RPG / 8) * 100
]

target_values = [100, 100]

radar = go.Figure()

radar.add_trace(go.Scatterpolar(
    r=player_values,
    theta=categories,
    fill="toself",
    name="TREY McKENNEY",
    line=dict(color=MAIZE, width=4),
    fillcolor="rgba(255,203,5,.22)"
))

radar.add_trace(go.Scatterpolar(
    r=target_values,
    theta=categories,
    fill="none",
    name="REFERENCE TARGET",
    line=dict(color=CYAN, width=2, dash="dash")
))

radar.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE),
    polar=dict(
        bgcolor="rgba(5,11,29,.8)",
        radialaxis=dict(
            visible=True,
            range=[0,125],
            gridcolor=GRID,
            color=CYAN
        ),
        angularaxis=dict(
            gridcolor=GRID,
            color=WHITE
        )
    ),
    margin=dict(l=45,r=45,t=40,b=60)
)

st.plotly_chart(radar, use_container_width=True)

st.caption(
    "Reference targets: 20 points per game and "
    "8 rebounds per game. Values are normalized."
)

st.divider()

# ==================================================
# BROADCASTER'S CORNER
# ==================================================

st.header("05 // BROADCASTER'S CORNER")

st.markdown("""
<div style="
background:linear-gradient(120deg,#102442,#071326);
border:1px solid #00D9FF;
border-radius:14px;
padding:22px;
">
<div style="color:#00D9FF;font-size:12px;letter-spacing:3px;">
EAGLES HILL ANALYSIS
</div>
<h3 style="color:#FFCB05;">
THE STORY BEHIND THE PLAYER
</h3>
<p style="color:white;">
Trey McKenney's scoring performance against Rutgers
shows the impact he can make offensively. Eagles Hill
uses basketball statistics and visual storytelling
to help fans understand player performance.
</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================================
# PROJECT MISSION
# ==================================================

st.header("06 // THE EAGLES HILL MISSION")

st.markdown("""
<div style="
text-align:center;
padding:25px;
background:#09162E;
border:1px solid #00D9FF;
border-radius:14px;
">
<div style="
color:#FFCB05;
font-size:22px;
font-weight:900;
letter-spacing:3px;">
ANALYZE. UNDERSTAND.<br>
TEACH. COMMUNICATE.
</div>
<p style="color:white;margin-top:15px;">
Turning Basketball Data Into Stories.
</p>
<div style="
color:#00D9FF;
font-size:11px;
letter-spacing:3px;">
EAGLES HILL SPORTS ANALYTICS & BROADCASTING
</div>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Eagles Hill Sports Analytics and Broadcasting | "
    "Michigan Wolverines Basketball | Prototype"
)
