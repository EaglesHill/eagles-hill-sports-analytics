
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

# ==================================================
# EAGLES HILL SPORTS ANALYTICS
# FUTURISTIC PLAYER DASHBOARD
# ==================================================

st.set_page_config(
    page_title="EAGLES HILL | PLAYER ANALYTICS",
    page_icon="🏀",
    layout="wide"
)

# --------------------------------------------------
# COLORS
# --------------------------------------------------

NAVY = "#050B1D"
PANEL = "#0B1730"
MAIZE = "#FFCB05"
CYAN = "#00D9FF"
WHITE = "#F4F7FF"
MUTED = "#8DA4C4"
GRID = "#203653"

# --------------------------------------------------
# PLAYER DATA
# --------------------------------------------------

PLAYER = "TREY McKENNEY"
TEAM = "MICHIGAN WOLVERINES"
SEASON = "2026–27"

GAMES = 11
UPDATED = "DECEMBER 9, 2026"

PPG = 17.2
RPG = 3.5
APG = 2.5
FG = 42.0
THREE_PT = 38.2
FT = 80.6

# --------------------------------------------------
# FUTURISTIC DESIGN
# --------------------------------------------------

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

p, label, li {
    color: #F4F7FF;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg, #102442, #071326
    );
    border: 1px solid #00D9FF;
    border-radius: 12px;
    padding: 18px 15px;
    box-shadow: 0 0 14px rgba(0,217,255,0.12);
}

[data-testid="stMetricLabel"] {
    color: #00D9FF !important;
    font-size: 0.78rem !important;
    letter-spacing: 1px;
}

[data-testid="stMetricValue"] {
    color: #FFCB05 !important;
    font-weight: 800;
}

hr {
    border-color: #00D9FF;
    opacity: 0.5;
}

.stButton button {
    background: linear-gradient(90deg,#FFCB05,#E5A900);
    color: #050B1D;
    font-weight: 800;
    border: none;
    border-radius: 8px;
}

[data-testid="stAlert"] {
    background: #102442;
    border: 1px solid #00D9FF;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# TOP BANNER
# --------------------------------------------------

st.markdown("""
<div style="
    background:linear-gradient(110deg,#09162E,#102C50,#071326);
    border:1px solid #00D9FF;
    border-radius:16px;
    padding:28px;
    text-align:center;
    box-shadow:0 0 25px rgba(0,217,255,.18);
">
    <div style="
        color:#00D9FF;
        font-size:13px;
        letter-spacing:5px;
        font-weight:bold;">
        EAGLES HILL PRESENTS
    </div>
    <h1 style="
        color:#FFCB05;
        font-size:36px;
        margin:12px 0;">
        SPORTS ANALYTICS
    </h1>
    <div style="
        color:#FFFFFF;
        font-size:15px;
        letter-spacing:3px;">
        TURNING BASKETBALL DATA INTO STORIES
    </div>
    <div style="
        color:#00D9FF;
        font-size:12px;
        margin-top:18px;
        letter-spacing:3px;">
        ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")

# --------------------------------------------------
# PLAYER SPOTLIGHT
# --------------------------------------------------

st.markdown("""
<div style="
    border-left:5px solid #FFCB05;
    padding:10px 18px;
    background:rgba(0,217,255,.05);
">
    <div style="color:#00D9FF;letter-spacing:3px;font-size:12px;">
        PLAYER SPOTLIGHT // 001
    </div>
    <div style="color:#FFCB05;font-size:30px;font-weight:900;">
        TREY McKENNEY
    </div>
    <div style="color:#FFFFFF;letter-spacing:2px;">
        MICHIGAN WOLVERINES | 2026–27
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")

a, b, c = st.columns(3)

with a:
    st.metric("GAMES TRACKED", GAMES)

with b:
    st.metric("SCORING AVERAGE", f"{PPG:.1f} PPG")

with c:
    st.metric("LAST UPDATED", "DEC 9, 2026")

st.divider()

# --------------------------------------------------
# CORE PLAYER STATISTICS
# --------------------------------------------------

st.header("01 // PLAYER PERFORMANCE")

c1, c2, c3 = st.columns(3)
c4, c5, c6 = st.columns(3)

c1.metric("POINTS PER GAME", f"{PPG:.1f}")
c2.metric("REBOUNDS PER GAME", f"{RPG:.1f}")
c3.metric("ASSISTS PER GAME", f"{APG:.1f}")

c4.metric("FIELD GOAL %", f"{FG:.1f}%")
c5.metric("THREE-POINT %", f"{THREE_PT:.1f}%")
c6.metric("FREE THROW %", f"{FT:.1f}%")

st.divider()

# --------------------------------------------------
# OFFENSIVE PRODUCTION
# --------------------------------------------------

st.header("02 // OFFENSIVE PRODUCTION")

production = pd.DataFrame({
    "Category": ["Points", "Rebounds", "Assists"],
    "Average": [PPG, RPG, APG]
})

fig = px.bar(
    production,
    x="Category",
    y="Average",
    color="Category",
    text="Average",
    color_discrete_sequence=[MAIZE, CYAN, "#688BFF"]
)

fig.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside",
    marker_line_width=0
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE, size=13),
    showlegend=False,
    yaxis_title="PER GAME AVERAGE",
    xaxis_title="",
    yaxis=dict(gridcolor=GRID),
    margin=dict(l=20,r=20,t=30,b=20)
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# --------------------------------------------------
# SHOOTING ANALYTICS
# --------------------------------------------------

st.header("03 // SHOOTING ANALYTICS")

shooting = pd.DataFrame({
    "Category": ["Field Goal", "Three-Point", "Free Throw"],
    "Percentage": [FG, THREE_PT, FT]
})

fig2 = px.bar(
    shooting,
    x="Category",
    y="Percentage",
    color="Category",
    text="Percentage",
    color_discrete_sequence=[MAIZE, CYAN, "#688BFF"]
)

fig2.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

fig2.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE),
    showlegend=False,
    yaxis=dict(range=[0,110], gridcolor=GRID),
    yaxis_title="SHOOTING PERCENTAGE",
    xaxis_title="",
    margin=dict(l=20,r=20,t=30,b=20)
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# --------------------------------------------------
# PLAYER RADAR
# --------------------------------------------------

st.header("04 // PLAYER PERFORMANCE RADAR")

st.write(
    "A normalized comparison of Trey's performance "
    "against illustrative reference targets."
)

categories = [
    "Points",
    "Rebounds",
    "Assists",
    "Field Goal %",
    "Three-Point %",
    "Free Throw %"
]

# Each statistic is normalized against a separate target.
# These are illustrative targets, not league averages.

player_radar = [
    PPG / 20 * 100,
    RPG / 8 * 100,
    APG / 5 * 100,
    FG / 50 * 100,
    THREE_PT / 45 * 100,
    FT / 90 * 100
]

target_radar = [100] * len(categories)

radar = go.Figure()

radar.add_trace(go.Scatterpolar(
    r=player_radar,
    theta=categories,
    fill="toself",
    name="TREY McKENNEY",
    line=dict(color=MAIZE, width=4),
    fillcolor="rgba(255,203,5,0.22)"
))

radar.add_trace(go.Scatterpolar(
    r=target_radar,
    theta=categories,
    fill="none",
    name="REFERENCE TARGET",
    line=dict(color=CYAN, width=2, dash="dash")
))

radar.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color=WHITE, size=12),
    polar=dict(
        bgcolor="rgba(5,11,29,0.8)",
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
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.2,
        xanchor="center",
        x=0.5
    ),
    margin=dict(l=45,r=45,t=40,b=60)
)

st.plotly_chart(radar, use_container_width=True)

st.caption(
    "Reference targets: 20 PPG, 8 RPG, 5 APG, "
    "50% FG, 45% 3PT, and 90% FT."
)

st.divider()

# --------------------------------------------------
# BROADCASTER'S CORNER
# --------------------------------------------------

st.header("05 // BROADCASTER'S CORNER")

st.markdown("""
<div style="
    background:linear-gradient(120deg,#102442,#071326);
    border:1px solid #FFCB05;
    border-radius:14px;
    padding:22px;
    box-shadow:0 0 18px rgba(255,203,5,.10);
">
    <div style="
        color:#00D9FF;
        font-size:12px;
        letter-spacing:3px;">
        THE STORY BEHIND THE NUMBERS
    </div>
    <h3 style="color:#FFCB05;">
        A SCORING BREAKTHROUGH
    </h3>
    <p style="color:#FFFFFF;">
        Trey McKenney delivered a 30-point performance
        against Rutgers on December 9. His scoring production
        is an important storyline to follow as Michigan's
        season continues.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.info(
    "Eagles Hill connects basketball statistics, "
    "visual storytelling, and broadcasting to help fans "
    "understand the game beyond the scoreboard."
)

st.divider()

# --------------------------------------------------
# PROJECT IDENTITY
# --------------------------------------------------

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
        ANALYZE.
        UNDERSTAND.
        TEACH.
        COMMUNICATE.
    </div>
    <p style="
        color:#FFFFFF;
        margin-top:15px;">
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
