
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import html

st.set_page_config(
    page_title="Eagles Hill Sports Analytics and Broadcasting | Hosea Hill",
    page_icon="🏀",
    layout="wide"
)

# --------------------------------------------------
# PLAYER DATA
# --------------------------------------------------

player_name = "Trey McKenney"
season = "2026–27"
games_played = 10
last_updated = "December 5, 2026"

stats = {
    "Points Per Game": 15.9,
    "Rebounds Per Game": 3.3,
    "Assists Per Game": 2.8,
    "Minutes Per Game": 30.9
}

shooting_stats = {
    "Field Goal Percentage": 40.3,
    "Three-Point Percentage": 37.5,
    "Free Throw Percentage": 80.8
}

points = stats["Points Per Game"]
rebounds = stats["Rebounds Per Game"]
assists = stats["Assists Per Game"]
minutes = stats["Minutes Per Game"]


# --------------------------------------------------
# DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at top right, #142b49 0%, transparent 35%),
        linear-gradient(145deg, #050b16, #0a1424 55%, #07101d);
    color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label, span {
    color: #E5EDF7;
}

.hero {
    background: linear-gradient(120deg, #10233d, #0b1728);
    border: 1px solid rgba(0,220,255,0.35);
    border-radius: 18px;
    padding: 30px;
    box-shadow: 0 0 25px rgba(0,220,255,0.12);
    margin-bottom: 25px;
}

.hero-title {
    color: #FFCB05;
    font-size: 36px;
    font-weight: 900;
    letter-spacing: 1px;
}

.hero-subtitle {
    color: #B9D7EA;
    font-size: 16px;
    letter-spacing: 2px;
}

.section-title {
    color: #00D9FF;
    font-size: 21px;
    font-weight: 800;
    margin-top: 28px;
    margin-bottom: 12px;
    letter-spacing: 1px;
}

.stat-card {
    background: linear-gradient(145deg, #132944, #0b1728);
    border: 1px solid rgba(0,217,255,0.35);
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 0 15px rgba(0,217,255,0.10);
    min-height: 115px;
}

.stat-label {
    color: #A9C7DF;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
}

.stat-number {
    color: #FFCB05;
    font-size: 34px;
    font-weight: 900;
    margin-top: 8px;
}

.insight-card {
    background: #10243A;
    border-left: 4px solid #00D9FF;
    border-radius: 10px;
    padding: 18px;
    margin: 10px 0;
}

.story-card {
    background: linear-gradient(135deg, #142c49, #0b1728);
    border: 1px solid #00D9FF;
    border-radius: 15px;
    padding: 22px;
    margin: 12px 0;
    box-shadow: 0 0 18px rgba(0,217,255,0.10);
}

.story-heading {
    color: #FFCB05;
    font-size: 18px;
    font-weight: 900;
    letter-spacing: 1px;
}

.broadcast-card {
    background: linear-gradient(135deg, #142c49, #0b1728);
    border: 1px solid #FFCB05;
    border-radius: 15px;
    padding: 22px;
    box-shadow: 0 0 18px rgba(255,203,5,0.12);
}

.broadcast-script {
    background: #091525 !important;
    border: 2px solid #00D9FF;
    border-left: 6px solid #FFCB05;
    border-radius: 15px;
    padding: 25px;
    margin-top: 18px;
    box-shadow: 0 0 22px rgba(0,217,255,0.14);
    color: #FFFFFF !important;
    font-size: 17px;
    line-height: 2.0;
}

.broadcast-script-title {
    color: #FFCB05 !important;
    font-size: 22px;
    font-weight: 900;
    letter-spacing: 1px;
    margin-bottom: 20px;
}

.broadcast-script-text {
    color: #FFFFFF !important;
    font-size: 17px !important;
    font-weight: 500;
    line-height: 2.0 !important;
    white-space: pre-wrap;
    overflow-wrap: break-word;
}

.prototype-note {
    background: linear-gradient(135deg, #102944, #0b1b2d);
    border: 1px solid #00D9FF;
    border-left: 5px solid #00D9FF;
    border-radius: 10px;
    padding: 16px 20px;
    margin: 18px 0;
    color: #FFFFFF !important;
    font-size: 15px;
    line-height: 1.6;
}

.stButton > button {
    background: linear-gradient(135deg, #FFCB05, #F5A623) !important;
    color: #07111F !important;
    border: 2px solid #FFCB05 !important;
    border-radius: 12px !important;
    font-weight: 900 !important;
    font-size: 16px !important;
    padding: 0.75rem 1.5rem !important;
    min-height: 48px !important;
    box-shadow: 0 0 16px rgba(255,203,5,0.40) !important;
}

.stButton > button p {
    color: #07111F !important;
    font-weight: 900 !important;
}

.stButton > button:hover {
    background: #FFFFFF !important;
    color: #07111F !important;
}

div[data-testid="stSelectbox"] label {
    color: #00D9FF !important;
    font-weight: 700 !important;
}

.footer {
    text-align: center;
    color: #8BA7C1;
    padding: 25px;
    font-size: 13px;
    letter-spacing: 1px;
}
</style>
""", unsafe_allow_html=True)


def section(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">EAGLES HILL</div>
    <div class="hero-subtitle">SPORTS ANALYTICS & BROADCASTING</div>
    <br>
    <h2>Turning Basketball Data Into Stories</h2>
    <p>ANALYZE. &nbsp; UNDERSTAND. &nbsp; TEACH. &nbsp; COMMUNICATE.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PLAYER SPOTLIGHT
# --------------------------------------------------

section("PLAYER SPOTLIGHT")

profile_col, info_col = st.columns([1, 2])

with profile_col:
    st.image(
        "https://images.sidearmdev.com/convert?type=webp&url=https%3A%2F%2Fdxbhsrqyrr690.cloudfront.net%2Fsidearm.nextgen.sites%2Fmgoblue.com%2Fimages%2F2026%2F3%2F5%2FUSATSI_28264028.jpg",
        width="stretch"
    )
    st.caption("Trey McKenney | Michigan Wolverines")

with info_col:
    st.markdown(f"""
    <h1 style="color:#FFCB05 !important;">{player_name}</h1>
    <h3 style="color:#00D9FF !important;">PLAYER PERFORMANCE DASHBOARD</h3>
    <p>
        Explore player statistics, understand performance patterns,
        and turn basketball numbers into meaningful stories.
    </p>
    <p>
        <b>Season:</b> {season}<br>
        <b>Games played:</b> {games_played}<br>
        <b>Project:</b> Eagles Hill Sports Analytics and Broadcasting
    </p>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="prototype-note">
        <strong style="color:#00D9FF;">OFFICIAL STATISTICS</strong><br>
        Season averages through {last_updated}.
        Statistics are based on {games_played} games.
        Source: University of Michigan Athletics.
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# KEY PERFORMANCE METRICS
# --------------------------------------------------

section("KEY PERFORMANCE METRICS")

columns = st.columns(4)

for column, (label, value) in zip(columns, stats.items()):
    with column:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">{label.upper()}</div>
            <div class="stat-number">{value}</div>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# SHOOTING PERFORMANCE
# --------------------------------------------------

section("SHOOTING PERFORMANCE")

columns = st.columns(3)

for column, (label, value) in zip(columns, shooting_stats.items()):
    with column:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">{label.upper()}</div>
            <div class="stat-number">{value}%</div>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# PERFORMANCE GAUGES
# --------------------------------------------------

section("PERFORMANCE GAUGES")

gauge_columns = st.columns(3)

gauge_data = [
    ("SCORING", points, 30, "PPG"),
    ("REBOUNDING", rebounds, 15, "RPG"),
    ("PLAYMAKING", assists, 12, "APG")
]

for column, (label, value, maximum, unit) in zip(
    gauge_columns, gauge_data
):
    with column:
        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=value,
            number={
                "font": {"color": "#FFCB05", "size": 30},
                "suffix": f" {unit}"
            },
            title={
                "text": label,
                "font": {"color": "#00D9FF", "size": 17}
            },
            gauge={
                "axis": {
                    "range": [0, maximum],
                    "tickcolor": "#A9C7DF",
                    "tickfont": {"color": "#FFFFFF"}
                },
                "bar": {"color": "#FFCB05"},
                "bgcolor": "#10243A",
                "bordercolor": "#00D9FF",
                "borderwidth": 1,
                "steps": [
                    {"range": [0, maximum * 0.33], "color": "#142944"},
                    {"range": [maximum * 0.33, maximum * 0.66], "color": "#1B3856"},
                    {"range": [maximum * 0.66, maximum], "color": "#244765"}
                ]
            }
        ))

        gauge.update_layout(
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#FFFFFF",
            margin=dict(l=20, r=20, t=45, b=10)
        )

        st.plotly_chart(gauge, width="stretch")


# --------------------------------------------------
# STATISTICAL BREAKDOWN - UPDATED CHART
# --------------------------------------------------

section("STATISTICAL BREAKDOWN")

chart_data = pd.DataFrame({
    "Statistic": ["Points", "Rebounds", "Assists"],
    "Average": [points, rebounds, assists]
})

bar_chart = go.Figure()

bar_chart.add_trace(go.Bar(
    x=chart_data["Statistic"],
    y=chart_data["Average"],
    marker=dict(
        color=["#FFCB05", "#00D9FF", "#7C83FD"],
        line=dict(color="#FFFFFF", width=1)
    ),
    text=chart_data["Average"],
    textposition="outside",
    textfont=dict(color="#FFFFFF", size=15)
))

# Force Plotly's dark template and explicit white text settings.

bar_chart.update_layout(
    template="plotly_dark",

    title=dict(
        text="PLAYER STATISTICAL PROFILE",
        font=dict(
            family="Arial",
            size=22,
            color="#FFFFFF"
        ),
        x=0.5,
        xanchor="center"
    ),

    xaxis=dict(
        title=dict(
            text="Performance Category",
            font=dict(
                family="Arial",
                size=16,
                color="#FFFFFF"
            )
        ),
        tickmode="array",
        tickvals=["Points", "Rebounds", "Assists"],
        ticktext=[
            "<b>Points</b>",
            "<b>Rebounds</b>",
            "<b>Assists</b>"
        ],
        tickfont=dict(
            family="Arial",
            size=16,
            color="#FFFFFF"
        ),
        tickcolor="#FFFFFF",
        linecolor="#FFFFFF",
        showticklabels=True,
        showline=True,
        automargin=True
    ),

    yaxis=dict(
        title=dict(
            text="Average Per Game",
            font=dict(
                family="Arial",
                size=16,
                color="#FFFFFF"
            )
        ),
        tickfont=dict(
            family="Arial",
            size=14,
            color="#FFFFFF"
        ),
        tickcolor="#FFFFFF",
        linecolor="#FFFFFF",
        gridcolor="rgba(255,255,255,0.20)",
        zerolinecolor="rgba(255,255,255,0.35)",
        showticklabels=True,
        showline=True
    ),

    paper_bgcolor="#091525",
    plot_bgcolor="#10243A",

    font=dict(
        family="Arial",
        color="#FFFFFF",
        size=15
    ),

    height=440,

    margin=dict(
        l=65,
        r=35,
        t=85,
        b=85
    ),

    hoverlabel=dict(
        bgcolor="#091525",
        font=dict(
            color="#FFFFFF",
            family="Arial",
            size=14
        )
    )
)

# Explicitly set the chart title and axis titles again.
# This ensures the final layout uses the requested colors.

bar_chart.update_xaxes(
    title_font=dict(color="#FFFFFF", size=16),
    tickfont=dict(color="#FFFFFF", size=16),
    tickcolor="#FFFFFF",
    linecolor="#FFFFFF"
)

bar_chart.update_yaxes(
    title_font=dict(color="#FFFFFF", size=16),
    tickfont=dict(color="#FFFFFF", size=14),
    tickcolor="#FFFFFF",
    linecolor="#FFFFFF",
    gridcolor="rgba(255,255,255,0.20)"
)

bar_chart.update_layout(
    title_font=dict(color="#FFFFFF", size=22),
    font=dict(color="#FFFFFF")
)

st.plotly_chart(
    bar_chart,
    width="stretch",
    config={"displayModeBar": False}
)

st.caption(
    "Points, rebounds, and assists use different statistical units."
)


# --------------------------------------------------
# PLAYER PERFORMANCE RADAR
# --------------------------------------------------

section("PLAYER PERFORMANCE PROFILE")

radar_categories = [
    "Scoring",
    "Rebounding",
    "Playmaking",
    "Playing Time"
]

radar_values = [
    points / 30 * 100,
    rebounds / 15 * 100,
    assists / 12 * 100,
    minutes / 40 * 100
]

radar_chart = go.Figure()

radar_chart.add_trace(go.Scatterpolar(
    r=radar_values + [radar_values[0]],
    theta=radar_categories + [radar_categories[0]],
    fill="toself",
    fillcolor="rgba(0,217,255,0.20)",
    line=dict(color="#00D9FF", width=3),
    name="Player Profile"
))

radar_chart.update_layout(
    polar=dict(
        bgcolor="rgba(8,20,36,0.8)",
        radialaxis=dict(
            visible=True,
            range=[0, 100],
            tickfont=dict(color="#FFFFFF"),
            color="#FFFFFF",
            gridcolor="rgba(0,217,255,0.25)"
        ),
        angularaxis=dict(
            color="#FFFFFF",
            tickfont=dict(color="#FFFFFF")
        )
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#FFFFFF"),
    height=450,
    showlegend=False
)

st.plotly_chart(radar_chart, width="stretch")

st.caption(
    "Radar values are scaled to category-specific display ranges. "
    "They are not direct comparisons between statistical units."
)


# --------------------------------------------------
# INTERACTIVE STAT EXPLORER
# --------------------------------------------------

section("INTERACTIVE STAT EXPLORER")

all_stats = {**stats, **shooting_stats}

selected_stat = st.selectbox(
    "Choose a statistic to explore:",
    list(all_stats.keys())
)

selected_value = all_stats[selected_stat]

if "Percentage" in selected_stat:
    display_value = f"{selected_value}%"
else:
    display_value = str(selected_value)

st.markdown(f"""
<div class="stat-card">
    <div class="stat-label">SELECTED PERFORMANCE METRIC</div>
    <div class="stat-number">{display_value}</div>
    <p>{selected_stat}</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# AUTOMATED PERFORMANCE INSIGHTS
# --------------------------------------------------

section("AUTOMATED PERFORMANCE INSIGHTS")

if points >= 20:
    scoring_insight = "He is averaging at least 20 points per game."
elif points >= 15:
    scoring_insight = "He is averaging at least 15 points per game."
elif points >= 10:
    scoring_insight = "He is averaging double-digit points."
else:
    scoring_insight = "He is averaging fewer than 10 points per game."

if rebounds >= 7:
    rebounding_insight = "He is averaging at least seven rebounds per game."
elif rebounds >= 4:
    rebounding_insight = "He is averaging at least four rebounds per game."
else:
    rebounding_insight = "He is averaging fewer than four rebounds per game."

if assists >= 5:
    playmaking_insight = "He is averaging at least five assists per game."
elif assists >= 3:
    playmaking_insight = "He is averaging at least three assists per game."
else:
    playmaking_insight = "He is averaging fewer than three assists per game."

if shooting_stats["Three-Point Percentage"] >= 40:
    shooting_insight = "His three-point percentage is at least 40%."
elif shooting_stats["Three-Point Percentage"] >= 35:
    shooting_insight = "His three-point percentage is at least 35%."
else:
    shooting_insight = "His three-point percentage is below 35%."

if minutes >= 30:
    minutes_insight = "He is averaging at least 30 minutes per game."
else:
    minutes_insight = "He is averaging fewer than 30 minutes per game."

insights = [
    ("SCORING INSIGHT", scoring_insight),
    ("REBOUNDING INSIGHT", rebounding_insight),
    ("PLAYMAKING INSIGHT", playmaking_insight),
    ("SHOOTING INSIGHT", shooting_insight),
    ("PLAYING TIME INSIGHT", minutes_insight)
]

for heading, insight in insights:
    st.markdown(f"""
    <div class="insight-card">
        <b style="color:#FFCB05;">{heading}</b>
        <p>{insight}</p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# BEYOND THE NUMBERS
# --------------------------------------------------

section("BEYOND THE NUMBERS")

st.markdown("""
<div class="story-card">
    <div class="story-heading">THE STORY BEHIND THE STATISTICS</div>
    <p>
        Basketball statistics are more than numbers on a scoreboard.
        They help us examine how a player contributes in different
        areas of the game.
    </p>
</div>
""", unsafe_allow_html=True)

if points > rebounds and points > assists:
    scoring_story = (
        f"Scoring is the leading category in Trey's statistical profile. "
        f"He averages {points} points per game."
    )
else:
    scoring_story = (
        f"Trey averages {points} points per game. "
        "Scoring is one part of his overall profile."
    )

if rebounds >= 3 and assists >= 2:
    all_around_story = (
        f"Beyond scoring, Trey averages {rebounds} rebounds "
        f"and {assists} assists per game, showing contributions "
        "in both rebounding and playmaking."
    )
else:
    all_around_story = (
        f"Trey averages {rebounds} rebounds and {assists} assists "
        "per game. These numbers add context to his scoring profile."
    )

if minutes >= 30:
    playing_time_story = (
        f"Trey averages {minutes} minutes per game. "
        "That playing-time figure helps viewers understand "
        "how much of the game he is participating in."
    )
else:
    playing_time_story = (
        f"Trey averages {minutes} minutes per game. "
        "Playing time is useful context when examining his statistics."
    )

shooting_story = (
    f"Trey is shooting {shooting_stats['Field Goal Percentage']}% "
    f"from the field, {shooting_stats['Three-Point Percentage']}% "
    f"from three-point range, and "
    f"{shooting_stats['Free Throw Percentage']}% "
    "from the free-throw line."
)

story_sections = [
    ("01 | SCORING", scoring_story),
    ("02 | ALL-AROUND CONTRIBUTION", all_around_story),
    ("03 | PLAYING TIME", playing_time_story),
    ("04 | SHOOTING PROFILE", shooting_story)
]

for heading, story in story_sections:
    st.markdown(f"""
    <div class="story-card">
        <div class="story-heading">{heading}</div>
        <p>{story}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="story-card">
    <div class="story-heading">THE EAGLES HILL TAKEAWAY</div>
    <p>
        Understanding basketball means looking beyond one statistic.
        By combining scoring, rebounding, assists, shooting percentages,
        and playing time, we can communicate a more complete picture
        of a player's performance.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# BROADCASTER'S CORNER
# --------------------------------------------------

section("BROADCASTER'S CORNER")

st.markdown("""
<div class="broadcast-card">
    <h3 style="color:#FFCB05 !important;">
        TURN NUMBERS INTO A STORY
    </h3>
    <p>
        Generate a broadcasting script using the player's
        statistical profile and performance insights.
    </p>
</div>
""", unsafe_allow_html=True)

if st.button("GENERATE BROADCASTING SCRIPT", key="generate_script"):

    broadcast_script = f"""TONIGHT'S PLAYER SPOTLIGHT: {player_name}

Through {games_played} games this season, Trey is averaging
{points} points, {rebounds} rebounds, and {assists} assists per game.

He is also averaging {minutes} minutes per game.

From the field, he is shooting {shooting_stats['Field Goal Percentage']}%,
including {shooting_stats['Three-Point Percentage']}% from three-point range.

At the free-throw line, he is shooting {shooting_stats['Free Throw Percentage']}%.

THE STORY BEHIND THE NUMBERS:

{scoring_story}

{all_around_story}

{playing_time_story}

The bigger picture is about understanding what the numbers mean
and communicating the story behind the performance.

This is Eagles Hill Sports Analytics and Broadcasting:

TURNING BASKETBALL DATA INTO STORIES."""

    safe_script = html.escape(broadcast_script)

    st.markdown(f"""
    <div class="broadcast-script">
        <div class="broadcast-script-title">
            YOUR BROADCASTING SCRIPT IS READY!
        </div>
        <div class="broadcast-script-text">{safe_script}</div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# DATA SOURCE
# --------------------------------------------------

section("STATISTICS & DATA SOURCE")

st.markdown("""
<div class="insight-card">
    <b style="color:#FFCB05;">DATA PROVIDER</b>
    <p>
        University of Michigan Athletics — Men's Basketball
        2026–27 Cumulative Statistics.
    </p>
    <p>
        Statistics reflect the season totals through December 5, 2026.
        Averages may change as the season continues.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    "[View official Michigan Athletics statistics]"
    "(https://mgoblue.com/sports/mens-basketball/stats/2026-27)"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div class="footer">
    EAGLES HILL SPORTS ANALYTICS & BROADCASTING<br>
    ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.<br><br>
    TURNING BASKETBALL DATA INTO STORIES
</div>
""", unsafe_allow_html=True)
