
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Eagles Hill Sports Analytics",
    page_icon="🏀",
    layout="wide"
)

# --------------------------------------------------
# COLORS AND DESIGN
# --------------------------------------------------

NAVY = "#071426"
MAIZE = "#FFCB05"
CYAN = "#00D9FF"
WHITE = "#FFFFFF"

st.markdown("""
<style>
.stApp {
    background-color: #071426;
    color: white;
}
h1, h2, h3 {
    color: #FFCB05 !important;
}
p, label, span {
    color: white;
}
[data-testid="stMetric"] {
    background-color: #10243D;
    border: 1px solid #00D9FF;
    padding: 16px;
    border-radius: 12px;
}
[data-testid="stMetricValue"] {
    color: #FFCB05;
}
[data-testid="stMetricLabel"] {
    color: #00D9FF;
}
hr {
    border-color: #00D9FF;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🏀 EAGLES HILL")
st.subheader("SPORTS ANALYTICS & BROADCASTING")

st.markdown(
    "**ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.**"
)

st.markdown("---")

# --------------------------------------------------
# PLAYER SPOTLIGHT
# --------------------------------------------------

st.markdown("## 🏀 PLAYER SPOTLIGHT")

st.markdown(
    """
    ### TREY McKENNEY
    **Michigan Wolverines | Men's Basketball**

    <span style="color:#00D9FF;">
    Turning Basketball Data Into Stories
    </span>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
        background: linear-gradient(135deg, #10243D, #071426);
        border: 2px solid #00D9FF;
        border-radius: 18px;
        padding: 28px;
        text-align: center;
    ">
        <div style="font-size:85px;">🏀</div>
        <div style="
            color:#FFCB05;
            font-size:30px;
            font-weight:900;
            letter-spacing:3px;
        ">
            TREY McKENNEY
        </div>
        <div style="
            color:#00D9FF;
            font-size:17px;
            margin-top:8px;
        ">
            MICHIGAN WOLVERINES
        </div>
        <div style="
            color:white;
            font-size:14px;
            margin-top:14px;
        ">
            PLAYER PERFORMANCE • DATA • STORYTELLING
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.caption(
    "Graphic-based player spotlight. An action photograph can be added when an authorized image is available."
)

st.markdown("---")

# --------------------------------------------------
# PLAYER STATISTICS
# --------------------------------------------------

st.markdown("## 📊 PLAYER PERFORMANCE")

st.caption(
    "Prototype figures previously used in this project. "
    "Verify against the latest official Michigan statistics before presenting as official averages."
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("POINTS PER GAME", "17.2")
c2.metric("REBOUNDS PER GAME", "3.5")
c3.metric("ASSISTS PER GAME", "2.5")
c4.metric("MINUTES PER GAME", "30.9")

c5, c6, c7 = st.columns(3)

c5.metric("FIELD GOAL %", "40.3%")
c6.metric("3-POINT %", "37.5%")
c7.metric("FREE THROW %", "80.8%")

st.markdown("---")

# --------------------------------------------------
# SHOOTING PERFORMANCE
# --------------------------------------------------

st.markdown("## 🎯 SHOOTING PERFORMANCE")

shooting_data = pd.DataFrame({
    "Category": [
        "Field Goal",
        "3-Point",
        "Free Throw"
    ],
    "Percentage": [
        40.3,
        37.5,
        80.8
    ]
})

fig_shooting = px.bar(
    shooting_data,
    x="Category",
    y="Percentage",
    text="Percentage",
    color="Category",
    color_discrete_sequence=[
        MAIZE,
        CYAN,
        "#FFFFFF"
    ]
)

fig_shooting.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

fig_shooting.update_layout(
    paper_bgcolor=NAVY,
    plot_bgcolor=NAVY,
    font_color=WHITE,
    yaxis_range=[0, 100],
    yaxis_title="Shooting Percentage",
    xaxis_title="",
    showlegend=False
)

st.plotly_chart(fig_shooting, use_container_width=True)

st.markdown("---")

# --------------------------------------------------
# OFFENSIVE PRODUCTION
# --------------------------------------------------

st.markdown("## ⚡ OFFENSIVE PRODUCTION")

offense_data = pd.DataFrame({
    "Statistic": [
        "Points",
        "Rebounds",
        "Assists"
    ],
    "Average": [
        17.2,
        3.5,
        2.5
    ]
})

fig_offense = px.bar(
    offense_data,
    x="Statistic",
    y="Average",
    text="Average",
    color="Statistic",
    color_discrete_sequence=[
        MAIZE,
        CYAN,
        "#FFFFFF"
    ]
)

fig_offense.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside"
)

fig_offense.update_layout(
    paper_bgcolor=NAVY,
    plot_bgcolor=NAVY,
    font_color=WHITE,
    showlegend=False,
    yaxis_title="Per Game Average",
    xaxis_title=""
)

st.plotly_chart(fig_offense, use_container_width=True)

st.markdown("---")

# --------------------------------------------------
# RADAR CHART
# --------------------------------------------------

st.markdown("## 🕸️ PLAYER PERFORMANCE RADAR")

# Each category is normalized to a 0-100 scale.
# These are presentation benchmarks, not league rankings.

categories = [
    "Scoring",
    "Rebounding",
    "Playmaking",
    "Playing Time",
    "Field Goal",
    "3-Point"
]

radar_values = [
    86.0,  # 17.2 points / 20 benchmark
    70.0,  # 3.5 rebounds / 5 benchmark
    50.0,  # 2.5 assists / 5 benchmark
    88.3,  # 30.9 minutes / 35 benchmark
    40.3,  # Field goal percentage
    37.5   # 3-point percentage
]

radar_values_closed = radar_values + [radar_values[0]]
categories_closed = categories + [categories[0]]

fig_radar = go.Figure()

fig_radar.add_trace(
    go.Scatterpolar(
        r=radar_values_closed,
        theta=categories_closed,
        fill="toself",
        name="Trey McKenney",
        line=dict(color=CYAN, width=3),
        fillcolor="rgba(0, 217, 255, 0.25)"
    )
)

fig_radar.update_layout(
    polar=dict(
        bgcolor=NAVY,
        radialaxis=dict(
            visible=True,
            range=[0, 100],
            color=WHITE,
            gridcolor="#34506B"
        ),
        angularaxis=dict(
            color=MAIZE,
            gridcolor="#34506B"
        )
    ),
    paper_bgcolor=NAVY,
    font_color=WHITE,
    showlegend=False
)

st.plotly_chart(fig_radar, use_container_width=True)

st.caption(
    "Radar values are normalized presentation scores. "
    "They are not official rankings or percentiles."
)

st.markdown("---")

# --------------------------------------------------
# GAME SPOTLIGHT
# --------------------------------------------------

st.markdown("## 🔥 GAME SPOTLIGHT")

st.markdown("### Michigan vs. Rutgers")

g1, g2 = st.columns(2)

with g1:
    st.metric("TREY McKENNEY POINTS", "30")

with g2:
    st.metric("TREY McKENNEY REBOUNDS", "6")

st.markdown(
    """
    **Shooting performance**

    - Field Goals: 9-for-16
    - Three-Pointers: 4-for-9

    **Final Score**

    Rutgers 83 — Michigan 73
    """
)

st.markdown("---")

# --------------------------------------------------
# BROADCASTER'S CORNER
# --------------------------------------------------

st.markdown("## 🎙️ BROADCASTER'S CORNER")

st.markdown(
    """
    Basketball analytics are more than numbers.

    They help explain player development, performance,
    strengths, opportunities, and the story behind the game.

    Eagles Hill connects statistics with sports communication
    to make basketball data easier to understand.
    """
)

# --------------------------------------------------
# PROJECT MISSION
# --------------------------------------------------

st.markdown("---")

st.markdown("## 🚀 THE EAGLES HILL MISSION")

st.markdown(
    """
    **Eagles Hill Sports Analytics and Broadcasting** is a
    developing sports analytics project focused on using
    Python, statistics, data visualization, and storytelling
    to help basketball audiences better understand player
    performance.

    This prototype demonstrates how data can become an
    engaging sports story.
    """
)

st.markdown("---")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <h3>EAGLES HILL SPORTS ANALYTICS</h3>
        <p style="color:#00D9FF;">
            ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.
        </p>
        <p>Building stories through basketball data.</p>
    </div>
    """,
    unsafe_allow_html=True
)
