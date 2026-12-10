
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Eagles Hill | Sports Analytics",
    page_icon="🏀",
    layout="wide"
)

# --------------------------------------------------
# COLORS
# --------------------------------------------------

NAVY = "#06152E"
MAIZE = "#FFCB05"
CYAN = "#35C6E8"
WHITE = "#FFFFFF"
GRAY = "#AAB7C8"

st.markdown("""
<style>
.stApp {
    background-color: #06152E;
    color: white;
}
h1, h2, h3 {
    color: #FFCB05 !important;
}
[data-testid="stMetricValue"] {
    color: #FFCB05;
}
[data-testid="stMetricLabel"] {
    color: white;
}
.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# PLAYER INFORMATION
# --------------------------------------------------

player_name = "Trey McKenney"
team = "Michigan Wolverines"
season = "2026–27"
games_played = 11
last_updated = "December 9, 2026"

ppg = 17.2
rpg = 3.5
fg_percentage = 42.0
three_percentage = 38.2

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🏀 EAGLES HILL SPORTS ANALYTICS")
st.subheader("Turning Basketball Data Into Stories")

st.markdown(
    "**ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.**"
)

st.divider()

# --------------------------------------------------
# PLAYER SPOTLIGHT
# --------------------------------------------------

st.header("PLAYER SPOTLIGHT")

st.title(player_name)
st.markdown(f"**{team} | {season} Season**")

st.caption(
    f"Games tracked: {games_played} | "
    f"Last updated: {last_updated}"
)

st.divider()

# --------------------------------------------------
# PLAYER STATISTICS
# --------------------------------------------------

st.header("PLAYER STATISTICS")

col1, col2, col3, col4 = st.columns(4)

col1.metric("POINTS PER GAME", f"{ppg:.1f}")
col2.metric("REBOUNDS PER GAME", f"{rpg:.1f}")
col3.metric("FIELD GOAL %", f"{fg_percentage:.1f}%")
col4.metric("THREE-POINT %", f"{three_percentage:.1f}%")

st.divider()

# --------------------------------------------------
# OFFENSIVE PRODUCTION
# --------------------------------------------------

st.header("OFFENSIVE PRODUCTION")

production = pd.DataFrame({
    "Category": ["Points Per Game", "Rebounds Per Game"],
    "Average": [ppg, rpg]
})

fig_production = px.bar(
    production,
    x="Category",
    y="Average",
    color="Category",
    text="Average",
    color_discrete_sequence=[MAIZE, CYAN]
)

fig_production.update_layout(
    paper_bgcolor=NAVY,
    plot_bgcolor=NAVY,
    font_color=WHITE,
    showlegend=False,
    yaxis_title="Per Game Average",
    xaxis_title="",
    yaxis=dict(gridcolor="#263B57")
)

fig_production.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside"
)

st.plotly_chart(fig_production, use_container_width=True)

st.divider()

# --------------------------------------------------
# SHOOTING PERFORMANCE
# --------------------------------------------------

st.header("SHOOTING PERFORMANCE")

shooting = pd.DataFrame({
    "Shooting Category": [
        "Field Goal %",
        "Three-Point %"
    ],
    "Percentage": [
        fg_percentage,
        three_percentage
    ]
})

fig_shooting = px.bar(
    shooting,
    x="Shooting Category",
    y="Percentage",
    color="Shooting Category",
    text="Percentage",
    color_discrete_sequence=[MAIZE, CYAN]
)

fig_shooting.update_layout(
    paper_bgcolor=NAVY,
    plot_bgcolor=NAVY,
    font_color=WHITE,
    showlegend=False,
    yaxis_title="Shooting Percentage",
    xaxis_title="",
    yaxis=dict(
        range=[0, 100],
        gridcolor="#263B57"
    )
)

fig_shooting.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

st.plotly_chart(fig_shooting, use_container_width=True)

st.divider()

# --------------------------------------------------
# PLAYER RADAR CHART
# --------------------------------------------------

st.header("PLAYER PERFORMANCE RADAR")

st.write(
    "A visual comparison of Trey's production against "
    "reference targets. These targets are illustrative, "
    "not league averages."
)

categories = [
    "Points",
    "Rebounds",
    "Field Goal %",
    "Three-Point %"
]

# Normalize each category against its own reference target.
# This makes unlike statistical units comparable.

player_values = [
    (ppg / 20) * 100,
    (rpg / 8) * 100,
    (fg_percentage / 50) * 100,
    (three_percentage / 45) * 100
]

target_values = [100, 100, 100, 100]

fig_radar = go.Figure()

fig_radar.add_trace(go.Scatterpolar(
    r=player_values,
    theta=categories,
    fill="toself",
    name="Trey McKenney",
    line=dict(color=MAIZE, width=3),
    fillcolor="rgba(255,203,5,0.25)"
))

fig_radar.add_trace(go.Scatterpolar(
    r=target_values,
    theta=categories,
    fill="none",
    name="Reference Targets",
    line=dict(color=CYAN, width=2, dash="dash")
))

fig_radar.update_layout(
    polar=dict(
        bgcolor=NAVY,
        radialaxis=dict(
            visible=True,
            range=[0, 125],
            gridcolor="#52647D",
            color=WHITE
        ),
        angularaxis=dict(
            gridcolor="#52647D",
            color=WHITE
        )
    ),
    paper_bgcolor=NAVY,
    font_color=WHITE,
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.2,
        xanchor="center",
        x=0.5
    )
)

st.plotly_chart(fig_radar, use_container_width=True)

st.caption(
    "Radar values are normalized to reference targets: "
    "20 PPG, 8 RPG, 50% FG, and 45% three-point shooting."
)

st.divider()

# --------------------------------------------------
# BROADCASTER'S CORNER
# --------------------------------------------------

st.header("🎙️ BROADCASTER'S CORNER")

st.subheader("The Story Behind the Numbers")

st.write(
    f"{player_name} is averaging {ppg:.1f} points and "
    f"{rpg:.1f} rebounds per game in this prototype's "
    f"{season} player report."
)

st.write(
    f"His shooting profile currently shows {fg_percentage:.1f}% "
    f"from the field and {three_percentage:.1f}% from three-point range."
)

st.info(
    "The goal of Eagles Hill is to turn basketball data "
    "into understandable stories that fans can see, learn "
    "from, and discuss."
)

st.divider()

# --------------------------------------------------
# ABOUT THE PROJECT
# --------------------------------------------------

st.header("ABOUT EAGLES HILL")

st.write(
    "Eagles Hill Sports Analytics and Broadcasting is a "
    "sports analytics project using Python, Streamlit, "
    "data visualization, and basketball storytelling."
)

st.write(
    "This prototype focuses on presenting player performance "
    "through statistics, graphics, and broadcaster-style analysis."
)

st.markdown(
    "**ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.**"
)

st.caption(
    "Eagles Hill Sports Analytics and Broadcasting | "
    "Michigan Wolverines Basketball"
)
