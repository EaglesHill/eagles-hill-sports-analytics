import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import html

st.set_page_config(
    page_title="Eagles Hill Sports Analytics & Broadcasting",
    page_icon="🏀",
    layout="wide"
)

# --------------------------------------------------
# EAGLES HILL BRANDING AND PLAYER DATA
# --------------------------------------------------

PLAYER = "Trey McKenney"
SEASON = "2026–27"
GAMES = 10
UPDATED = "December 5, 2026"

stats = {
    "Points Per Game": 15.9,
    "Rebounds Per Game": 3.3,
    "Assists Per Game": 2.8,
    "Minutes Per Game": 30.9
}

shooting = {
    "Field Goal Percentage": 40.3,
    "Three-Point Percentage": 37.5,
    "Free Throw Percentage": 80.8
}

points = stats["Points Per Game"]
rebounds = stats["Rebounds Per Game"]
assists = stats["Assists Per Game"]
minutes = stats["Minutes Per Game"]

TREY_IMAGE = (
    "https://images.sidearmdev.com/convert?type=webp&url="
    "https%3A%2F%2Fdxbhsrqyrr690.cloudfront.net%2Fsidearm.nextgen.sites"
    "%2Fmgoblue.com%2Fimages%2F2026%2F3%2F5%2FUSATSI_28264028.jpg"
)

# --------------------------------------------------
# DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 85% 5%, #142c4c 0%, transparent 32%),
        linear-gradient(145deg, #050b16, #0a1424 55%, #07101d);
    color: #F4F7FB;
}

.block-container {
    max-width: 1350px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: #FFFFFF !important;
}

p, label, span {
    color: #E5EDF7;
}

.brand-header {
    background: linear-gradient(120deg, #10233d, #091525);
    border: 1px solid rgba(0,217,255,0.5);
    border-radius: 20px;
    padding: 28px;
    margin-bottom: 22px;
    box-shadow: 0 0 28px rgba(0,217,255,0.13);
}

.brand-row {
    display: flex;
    align-items: center;
    gap: 20px;
}

.brand-logo {
    min-width: 82px;
    height: 82px;
    border-radius: 50%;
    border: 3px solid #00D9FF;
    background: linear-gradient(145deg, #142e4d, #07111f);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    box-shadow: 0 0 20px rgba(0,217,255,0.35);
}

.logo-ball {
    font-size: 31px;
    line-height: 1.1;
}

.logo-letters {
    color: #FFCB05;
    font-weight: 900;
    font-size: 15px;
    letter-spacing: 2px;
}

.brand-name {
    color: #FFCB05;
    font-size: 34px;
    font-weight: 900;
    letter-spacing: 2px;
}

.brand-subtitle {
    color: #00D9FF;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 3px;
}

.brand-tagline {
    color: #FFFFFF;
    font-size: 19px;
    margin-top: 17px;
    font-weight: 700;
}

.brand-motto {
    color: #A9C7DF;
    font-size: 13px;
    letter-spacing: 2px;
    margin-top: 8px;
}

.section-title {
    color: #00D9FF;
    font-size: 22px;
    font-weight: 900;
    letter-spacing: 2px;
    margin-top: 20px;
    margin-bottom: 14px;
}

.stat-card {
    background: linear-gradient(145deg, #142944, #0b1728);
    border: 1px solid rgba(0,217,255,0.4);
    border-radius: 15px;
    padding: 20px 12px;
    text-align: center;
    min-height: 120px;
    box-shadow: 0 0 16px rgba(0,217,255,0.10);
}

.stat-label {
    color: #A9C7DF;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.stat-number {
    color: #FFCB05;
    font-size: 33px;
    font-weight: 900;
    margin-top: 8px;
}

.info-card {
    background: linear-gradient(135deg, #142c49, #0b1728);
    border: 1px solid rgba(0,217,255,0.45);
    border-left: 5px solid #00D9FF;
    border-radius: 13px;
    padding: 20px;
    margin: 12px 0;
    line-height: 1.7;
}

.info-heading {
    color: #FFCB05;
    font-size: 18px;
    font-weight: 900;
    letter-spacing: 1px;
}

.highlight {
    color: #00D9FF;
    font-weight: 800;
}

.broadcast-card {
    background: linear-gradient(135deg, #142c49, #0b1728);
    border: 1px solid #FFCB05;
    border-radius: 15px;
    padding: 24px;
    margin: 12px 0;
}

.broadcast-script {
    background: #091525;
    border: 2px solid #00D9FF;
    border-left: 6px solid #FFCB05;
    border-radius: 14px;
    padding: 25px;
    color: white;
    font-size: 16px;
    line-height: 1.9;
    white-space: pre-wrap;
}

.footer {
    text-align: center;
    color: #8BA7C1;
    padding: 25px;
    font-size: 13px;
    letter-spacing: 1px;
}

div[data-testid="stTabs"] button {
    color: #E5EDF7 !important;
    font-weight: 800 !important;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #FFCB05 !important;
    border-bottom-color: #00D9FF !important;
}

.stButton > button {
    background: linear-gradient(135deg, #FFCB05, #F5A623) !important;
    color: #07111F !important;
    border: 1px solid #FFCB05 !important;
    border-radius: 10px !important;
    font-weight: 900 !important;
    min-height: 46px;
}

.stButton > button p {
    color: #07111F !important;
    font-weight: 900 !important;
}

a {
    color: #00D9FF !important;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# BRAND HEADER AND LOGO
# --------------------------------------------------

st.markdown("""
<div class="brand-header">
    <div class="brand-row">
        <div class="brand-logo">
            <div class="logo-ball">🏀</div>
            <div class="logo-letters">EH</div>
        </div>
        <div>
            <div class="brand-name">EAGLES HILL</div>
            <div class="brand-subtitle">
                SPORTS ANALYTICS & BROADCASTING
            </div>
        </div>
    </div>
    <div class="brand-tagline">
        TURNING BASKETBALL DATA INTO STORIES
    </div>
    <div class="brand-motto">
        ANALYZE. &nbsp; UNDERSTAND. &nbsp; TEACH. &nbsp; COMMUNICATE.
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# MAIN NAVIGATION
# --------------------------------------------------

home_tab, about_tab, analytics_tab, broadcast_tab, data_tab = st.tabs([
    "🏠 HOME",
    "⚡ ABOUT EAGLES HILL",
    "📊 PLAYER ANALYTICS",
    "🎙️ BROADCASTER'S CORNER",
    "📡 DATA & SOURCES"
])

# --------------------------------------------------
# HOME
# --------------------------------------------------

with home_tab:

    st.markdown(
        '<div class="section-title">WELCOME TO EAGLES HILL</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">SPORTS. DATA. TECHNOLOGY. STORYTELLING.</div>
        Eagles Hill Sports Analytics and Broadcasting explores how
        statistics, Python programming, and data visualization can
        help audiences understand basketball beyond the scoreboard.
        <br><br>
        Our prototype brings player statistics to life through
        interactive charts, meaningful insights, and broadcasting.
    </div>
    """, unsafe_allow_html=True)

<<<<<<< HEAD
    st.markdown(
        '<div class="section-title">FEATURED PLAYER SPOTLIGHT</div>',
        unsafe_allow_html=True
=======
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
        use_container_width=True
>>>>>>> 64e813b6a6d6c77d0953a411e0a8d1ff3d643c52
    )

    image_col, profile_col = st.columns([1, 1.5])

    with image_col:
        st.image(TREY_IMAGE, use_container_width=True)
        st.caption("Trey McKenney | Michigan Wolverines")

    with profile_col:
        st.markdown(
            '<h1 style="color:#FFCB05 !important;">Trey McKenney</h1>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<h3 style="color:#00D9FF !important;">'
            'PLAYER PERFORMANCE DASHBOARD</h3>',
            unsafe_allow_html=True
        )

        st.write(
            "Explore Trey's performance through scoring, rebounding, "
            "playmaking, shooting, and playing time."
        )

        st.markdown(f"""
        <div class="info-card">
            <b class="highlight">SEASON:</b> {SEASON}<br>
            <b class="highlight">GAMES:</b> {GAMES}<br>
            <b class="highlight">LAST UPDATED:</b> {UPDATED}<br>
            <b class="highlight">DATA SOURCE:</b> University of Michigan Athletics
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">THE PROJECT IN FOUR WORDS</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(4)
    pillars = [
        ("01", "ANALYZE", "Study basketball statistics."),
        ("02", "UNDERSTAND", "Find meaning in the data."),
        ("03", "TEACH", "Make analytics easier to learn."),
        ("04", "COMMUNICATE", "Turn insights into stories.")
    ]

    for col, (number, heading, description) in zip(cols, pillars):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="highlight">{number}</div>
                <div class="info-heading">{heading}</div>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

# --------------------------------------------------
# ABOUT EAGLES HILL
# --------------------------------------------------

with about_tab:

    st.markdown(
        '<div class="section-title">ABOUT EAGLES HILL</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        Eagles Hill Sports Analytics and Broadcasting is a project
        built around the connection between basketball, technology,
        data, education, and storytelling.
        <br><br>
        We believe statistics become more powerful when people can
        understand what they mean and communicate the story behind them.
    </div>
    """, unsafe_allow_html=True)

    mission_tab, approach_tab, vision_tab = st.tabs([
        "🎯 OUR MISSION",
        "💻 OUR APPROACH",
        "🚀 OUR VISION"
    ])

    with mission_tab:
        st.markdown("""
        <div class="info-card">
            <div class="info-heading">OUR MISSION</div>
            To use the power of sports analytics, data visualization,
            and storytelling to make basketball statistics easier
            to understand, inform audiences, and connect fans with
            the game beyond the numbers.
        </div>
        """, unsafe_allow_html=True)

    with approach_tab:
        st.markdown("""
        <div class="info-card">
            <div class="info-heading">OUR APPROACH</div>
            We combine Python programming, statistical analysis,
            data visualization, and sports broadcasting to transform
            basketball data into meaningful insights and compelling stories.
            <br><br>
            Analytics should not just display numbers.
            It should help explain what those numbers mean.
        </div>
        """, unsafe_allow_html=True)

    with vision_tab:
        st.markdown("""
        <div class="info-card">
            <div class="info-heading">OUR VISION</div>
            To build an accessible sports analytics and broadcasting
            platform that connects basketball fans, students, and
            the sports community through interactive data,
            player analysis, education, and storytelling.
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">OUR FOUNDATION</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">FROM NUMBERS TO KNOWLEDGE</div>
        <span class="highlight">Python:</span> Organizing and analyzing data.<br>
        <span class="highlight">Statistics:</span> Understanding performance.<br>
        <span class="highlight">Visualization:</span> Making information visible.<br>
        <span class="highlight">Broadcasting:</span> Communicating the story.
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# PLAYER ANALYTICS
# --------------------------------------------------

with analytics_tab:

    st.markdown(
        '<div class="section-title">TREY McKENNEY | PLAYER ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"{SEASON} season | {GAMES} games | Statistics through {UPDATED}"
    )

    st.image(TREY_IMAGE, width=250)
    st.caption("Trey McKenney | Michigan Wolverines")

    st.markdown(
        '<div class="section-title">KEY PERFORMANCE METRICS</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(4)

    for col, (label, value) in zip(cols, stats.items()):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">{label.upper()}</div>
                <div class="stat-number">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">SHOOTING PERFORMANCE</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(3)

    for col, (label, value) in zip(cols, shooting.items()):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">{label.upper()}</div>
                <div class="stat-number">{value}%</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">PERFORMANCE GAUGES</div>',
        unsafe_allow_html=True
    )

    gauge_data = [
        ("SCORING", points, 30, "PPG"),
        ("REBOUNDING", rebounds, 15, "RPG"),
        ("PLAYMAKING", assists, 12, "APG")
    ]

    cols = st.columns(3)

<<<<<<< HEAD
    for col, (label, value, maximum, unit) in zip(cols, gauge_data):
        with col:
            gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=value,
                number={
                    "font": {"color": "#FFCB05", "size": 28},
                    "suffix": f" {unit}"
=======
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
                    "tickcolor": "#A9C7DF"
>>>>>>> 64e813b6a6d6c77d0953a411e0a8d1ff3d643c52
                },
                title={
                    "text": label,
                    "font": {"color": "#00D9FF", "size": 16}
                },
                gauge={
                    "axis": {
                        "range": [0, maximum],
                        "tickcolor": "#A9C7DF"
                    },
                    "bar": {"color": "#FFCB05"},
                    "bgcolor": "#10243A",
                    "bordercolor": "#00D9FF",
                    "steps": [
                        {"range": [0, maximum * 0.33], "color": "#142944"},
                        {"range": [maximum * 0.33, maximum * 0.66],
                         "color": "#1B3856"},
                        {"range": [maximum * 0.66, maximum],
                         "color": "#244765"}
                    ]
                }
            ))

<<<<<<< HEAD
            gauge.update_layout(
                height=250,
                paper_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                margin=dict(l=15, r=15, t=45, b=10)
            )

            st.plotly_chart(gauge, use_container_width=True)

    st.markdown(
        '<div class="section-title">STATISTICAL BREAKDOWN</div>',
        unsafe_allow_html=True
    )

    chart_data = pd.DataFrame({
        "Statistic": ["Points", "Rebounds", "Assists"],
        "Average": [points, rebounds, assists]
    })

    bar = go.Figure(go.Bar(
        x=chart_data["Statistic"],
        y=chart_data["Average"],
        marker=dict(
            color=["#FFCB05", "#00D9FF", "#7C83FD"],
            line=dict(color="#FFFFFF", width=1)
        ),
        text=chart_data["Average"],
        textposition="outside",
        textfont=dict(color="white", size=15)
    ))

    bar.update_layout(
        title={
            "text": "PLAYER STATISTICAL PROFILE",
            "font": {"color": "#00D9FF", "size": 20}
        },
        xaxis=dict(title="Performance Category", color="white"),
        yaxis=dict(
            title="Average Per Game",
            color="white",
            gridcolor="rgba(255,255,255,0.12)"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8,20,36,0.8)",
        font=dict(color="white"),
        height=400
    )
=======
        gauge.update_layout(
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            margin=dict(l=20, r=20, t=45, b=10)
        )

        st.plotly_chart(gauge, use_container_width=True)


# --------------------------------------------------
# STATISTICAL BREAKDOWN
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
    textfont=dict(color="white", size=15)
))

bar_chart.update_layout(
    title={
        "text": "PLAYER STATISTICAL PROFILE",
        "font": {"color": "#00D9FF", "size": 20}
    },
    xaxis=dict(title="Performance Category", color="white"),
    yaxis=dict(
        title="Average Per Game",
        color="white",
        gridcolor="rgba(255,255,255,0.12)"
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(8,20,36,0.8)",
    font=dict(color="white"),
    height=420,
    margin=dict(l=30, r=30, t=70, b=50)
)

st.plotly_chart(bar_chart, use_container_width=True)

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
            color="#A9C7DF",
            gridcolor="rgba(0,217,255,0.25)"
        ),
        angularaxis=dict(color="white")
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="white"),
    height=450,
    showlegend=False
)

st.plotly_chart(radar_chart, use_container_width=True)
>>>>>>> 64e813b6a6d6c77d0953a411e0a8d1ff3d643c52

    st.plotly_chart(bar, use_container_width=True)

    st.caption(
        "Points, rebounds, and assists use different statistical units."
    )

    st.markdown(
        '<div class="section-title">PLAYER PERFORMANCE PROFILE</div>',
        unsafe_allow_html=True
    )

    categories = [
        "Scoring", "Rebounding", "Playmaking", "Playing Time"
    ]

    radar_values = [
        points / 30 * 100,
        rebounds / 15 * 100,
        assists / 12 * 100,
        minutes / 40 * 100
    ]

    radar = go.Figure(go.Scatterpolar(
        r=radar_values + [radar_values[0]],
        theta=categories + [categories[0]],
        fill="toself",
        fillcolor="rgba(0,217,255,0.20)",
        line=dict(color="#00D9FF", width=3)
    ))

    radar.update_layout(
        polar=dict(
            bgcolor="rgba(8,20,36,0.8)",
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                color="#A9C7DF",
                gridcolor="rgba(0,217,255,0.25)"
            ),
            angularaxis=dict(color="white")
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=430,
        showlegend=False
    )

    st.plotly_chart(radar, use_container_width=True)

    st.caption(
        "Radar values are scaled to category-specific display ranges. "
        "They are not direct comparisons between statistical units."
    )

    st.markdown(
        '<div class="section-title">INTERACTIVE STAT EXPLORER</div>',
        unsafe_allow_html=True
    )

    all_stats = {**stats, **shooting}

    selected = st.selectbox(
        "Choose a statistic to explore:",
        list(all_stats.keys())
    )

    value = all_stats[selected]
    display_value = f"{value}%" if "Percentage" in selected else str(value)

    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-label">SELECTED PERFORMANCE METRIC</div>
        <div class="stat-number">{display_value}</div>
        <p>{selected}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">AUTOMATED PERFORMANCE INSIGHTS</div>',
        unsafe_allow_html=True
    )

    insights = [
        ("SCORING INSIGHT",
         f"Trey is averaging {points} points per game."),
        ("REBOUNDING INSIGHT",
         f"Trey is averaging {rebounds} rebounds per game."),
        ("PLAYMAKING INSIGHT",
         f"Trey is averaging {assists} assists per game."),
        ("SHOOTING INSIGHT",
         f"Trey is shooting {shooting['Three-Point Percentage']}% "
         "from three-point range."),
        ("PLAYING TIME INSIGHT",
         f"Trey is averaging {minutes} minutes per game.")
    ]

    for heading, message in insights:
        st.markdown(f"""
        <div class="info-card">
            <div class="info-heading">{heading}</div>
            {message}
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">BEYOND THE NUMBERS</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="info-card">
        <div class="info-heading">THE STORY BEHIND THE STATISTICS</div>
        Scoring is a major part of Trey's statistical profile.
        He averages {points} points per game.
        <br><br>
        Beyond scoring, he contributes {rebounds} rebounds and
        {assists} assists per game.
        <br><br>
        His {minutes} minutes per game provide additional context
        about his role and playing time.
        <br><br>
        His shooting profile includes {shooting['Field Goal Percentage']}%
        from the field, {shooting['Three-Point Percentage']}% from three,
        and {shooting['Free Throw Percentage']}% from the free-throw line.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">THE EAGLES HILL TAKEAWAY</div>
        Understanding basketball means looking beyond one statistic.
        By combining scoring, rebounding, assists, shooting percentages,
        and playing time, we can communicate a more complete picture
        of a player's performance.
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# BROADCASTER'S CORNER
# --------------------------------------------------

with broadcast_tab:

    st.markdown(
        '<div class="section-title">BROADCASTER\'S CORNER</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="broadcast-card">
        <div class="info-heading">TURN NUMBERS INTO A STORY</div>
        Sports broadcasting connects statistics with the audience.
        Use this feature to turn a player's statistical profile
        into a clear and informative basketball presentation.
    </div>
    """, unsafe_allow_html=True)

    if st.button("🎙️ GENERATE BROADCASTING SCRIPT"):

        script = f"""TONIGHT'S PLAYER SPOTLIGHT: {PLAYER}

Through {GAMES} games this season, Trey is averaging
{points} points, {rebounds} rebounds, and {assists} assists per game.

He is also averaging {minutes} minutes per game.

From the field, he is shooting {shooting['Field Goal Percentage']}%,
including {shooting['Three-Point Percentage']}% from three-point range.
At the free-throw line, he is shooting {shooting['Free Throw Percentage']}%.

THE STORY BEHIND THE NUMBERS:

Scoring is a major part of Trey's statistical profile.
He averages {points} points per game.

Beyond scoring, he contributes through rebounding and playmaking,
averaging {rebounds} rebounds and {assists} assists per game.

His playing time provides additional context for his role.

THE EAGLES HILL TAKEAWAY:

Basketball analytics is about more than displaying statistics.
It is about understanding the numbers and communicating
what they mean to the audience.

This is Eagles Hill Sports Analytics and Broadcasting.

TURNING BASKETBALL DATA INTO STORIES."""

        st.markdown("""
        <div class="broadcast-script">
            <b style="color:#FFCB05;">YOUR BROADCASTING SCRIPT IS READY!</b>
        </div>
        """, unsafe_allow_html=True)

        st.text_area(
            "Your script — ready to read or copy:",
            value=script,
            height=390
        )

# --------------------------------------------------
# DATA AND SOURCES
# --------------------------------------------------

with data_tab:

    st.markdown(
        '<div class="section-title">STATISTICS & DATA SOURCES</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="info-card">
        <div class="info-heading">DATA PROVIDER</div>
        University of Michigan Athletics — Men's Basketball.
        <br><br>
        <b class="highlight">Season:</b> {SEASON}<br>
        <b class="highlight">Games represented:</b> {GAMES}<br>
        <b class="highlight">Statistics through:</b> {UPDATED}
        <br><br>
        These figures are the prototype's saved statistical snapshot.
        Averages may change as the season continues.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "[VIEW OFFICIAL MICHIGAN ATHLETICS STATISTICS]"
        "(https://mgoblue.com/sports/mens-basketball/stats/2026-27)"
    )

    st.markdown(
        '<div class="section-title">HOW THIS PROJECT WORKS</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <div class="info-heading">THE ANALYTICS PROCESS</div>
        <b class="highlight">1. COLLECT</b> — Gather basketball statistics.<br>
        <b class="highlight">2. ANALYZE</b> — Examine performance data using Python.<br>
        <b class="highlight">3. VISUALIZE</b> — Build charts and interactive graphics.<br>
        <b class="highlight">4. INTERPRET</b> — Explain what the numbers mean.<br>
        <b class="highlight">5. COMMUNICATE</b> — Turn insights into stories.
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div class="footer">
    🏀 EAGLES HILL SPORTS ANALYTICS & BROADCASTING<br><br>
    ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.<br><br>
    TURNING BASKETBALL DATA INTO STORIES
    <br><br>
    <a href="https://www.youtube.com/@Eagles_Hill"
       target="_blank"
       style="
       display:inline-block;
       background:linear-gradient(90deg,#FF0000,#CC0000);
       color:white !important;
       padding:12px 25px;
       border-radius:8px;
       text-decoration:none;
       font-weight:900;
       ">
       ▶ SUBSCRIBE ON YOUTUBE
    </a>
    <br><br>
    <a href="https://eagleshillsports.com">
       EAGLESHILLSPORTS.COM
    </a>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; margin-top:20px;">
    <a href="https://www.youtube.com/@Eagles_Hill"
       target="_blank"
       style="
       display:inline-block;
       background:linear-gradient(90deg,#FF0000,#CC0000);
       color:white;
       padding:12px 26px;
       border-radius:8px;
       text-decoration:none;
       font-weight:800;
       letter-spacing:1px;
       ">
       ▶ SUBSCRIBE ON YOUTUBE
    </a>
</div>
""", unsafe_allow_html=True)
