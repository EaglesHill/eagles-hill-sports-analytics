
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import html

st.set_page_config(
    page_title="Eagles Hill | Sports Analytics & Broadcasting",
    page_icon="🏀",
    layout="wide",
)

# --------------------------------------------------
# EAGLES HILL — EDITABLE PROJECT DATA
# --------------------------------------------------
PLAYER = "Trey McKenney"
SEASON = "2026–27"
GAMES = 12
UPDATED = "December 12, 2026"

stats = {
    "Points Per Game": 17.4,
    "Rebounds Per Game": 4.0,
    "Assists Per Game": 2.5,
    "Minutes Per Game": 31.6,
}

shooting = {
    "Field Goal Percentage": 41.8,
    "Three-Point Percentage": 37.5,
    "Free Throw Percentage": 83.3,
}

targets = {
    "Points": 20.0,
    "Rebounds": 5.0,
    "Assists": 3.0,
    "Minutes": 32.0,
}

TREY_IMAGE = (
    "https://images.sidearmdev.com/convert?type=webp&url="
    "https%3A%2F%2Fdxbhsrqyrr690.cloudfront.net%2Fsidearm.nextgen.sites"
    "%2Fmgoblue.com%2Fimages%2F2026%2F3%2F5%2FUSATSI_28264028.jpg"
)

OFFICIAL_STATS_URL = "https://mgoblue.com/sports/mens-basketball/stats/2026-27"
YOUTUBE_URL = "https://www.youtube.com/@Eagles_Hill"
WEBSITE_URL = "https://eagleshillsports.com"

points = stats["Points Per Game"]
rebounds = stats["Rebounds Per Game"]
assists = stats["Assists Per Game"]
minutes = stats["Minutes Per Game"]

# --------------------------------------------------
# DESIGN SYSTEM
# --------------------------------------------------
st.markdown(
    """
    <style>
    :root {
        --navy: #071426;
        --navy-card: #10243B;
        --navy-deep: #091827;
        --maize: #FFCB05;
        --cyan: #38BDF8;
        --white: #F4F7FB;
        --muted: #B7C9DA;
        --line: rgba(56, 189, 248, 0.35);
    }

    .stApp {
        background:
            radial-gradient(circle at 88% 3%, rgba(22, 68, 108, 0.42), transparent 30%),
            linear-gradient(145deg, #050B16 0%, #0A1728 58%, #07111F 100%);
        color: var(--white);
    }

    .block-container {
        max-width: 1380px;
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
    }

    h1, h2, h3, h4 {
        color: #FFFFFF !important;
    }

    p, label, li {
        color: #E5EDF7;
    }

    [data-testid="stCaptionContainer"] p {
        color: var(--muted) !important;
    }

    .brand-header {
        background: linear-gradient(120deg, rgba(16, 35, 61, 0.98), rgba(7, 17, 31, 0.98));
        border: 1px solid var(--line);
        border-radius: 22px;
        padding: 26px 30px;
        margin: 8px 0 22px 0;
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.22), 0 0 25px rgba(56, 189, 248, 0.08);
    }

    .brand-name {
        color: var(--maize);
        font-size: clamp(30px, 4vw, 43px);
        line-height: 1.05;
        font-weight: 950;
        letter-spacing: 2.2px;
        margin: 0;
    }

    .brand-subtitle {
        color: var(--cyan);
        font-size: 13px;
        font-weight: 850;
        letter-spacing: 2.4px;
        margin-top: 9px;
    }

    .brand-tagline {
        color: #FFFFFF;
        font-size: clamp(17px, 2.2vw, 22px);
        font-weight: 850;
        letter-spacing: 1.2px;
        margin-top: 22px;
    }

    .brand-motto {
        color: #B8D3E8;
        font-size: 12px;
        font-weight: 750;
        letter-spacing: 2px;
        margin-top: 7px;
    }

    .eyebrow {
        color: var(--cyan);
        font-size: 12px;
        font-weight: 900;
        letter-spacing: 2.3px;
        text-transform: uppercase;
        margin-bottom: 7px;
    }

    .section-title {
        color: var(--cyan);
        font-size: 21px;
        font-weight: 900;
        letter-spacing: 1.7px;
        margin: 22px 0 13px 0;
        text-transform: uppercase;
    }

    .section-subtitle {
        color: var(--muted);
        font-size: 14px;
        line-height: 1.65;
        margin-top: -5px;
        margin-bottom: 14px;
    }

    .info-card {
        background: linear-gradient(135deg, rgba(20, 44, 73, 0.96), rgba(9, 23, 40, 0.98));
        border: 1px solid var(--line);
        border-left: 4px solid var(--cyan);
        border-radius: 15px;
        padding: 20px 22px;
        margin: 10px 0 14px 0;
        line-height: 1.75;
        color: #EAF3FC;
    }

    .info-heading {
        color: var(--maize);
        font-size: 16px;
        font-weight: 900;
        letter-spacing: 1.1px;
        margin-bottom: 7px;
    }

    .highlight {
        color: var(--cyan);
        font-weight: 850;
    }

    .stat-card {
        background: linear-gradient(145deg, #142944, #0B1728);
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: 19px 12px;
        text-align: center;
        min-height: 118px;
        box-shadow: 0 7px 20px rgba(0, 0, 0, 0.15);
    }

    .stat-label {
        color: #B8D3E8;
        font-size: 11px;
        font-weight: 850;
        letter-spacing: 1px;
        text-transform: uppercase;
    }

    .stat-number {
        color: var(--maize);
        font-size: clamp(26px, 3vw, 34px);
        font-weight: 950;
        margin-top: 8px;
        line-height: 1.15;
    }

    .stat-note {
        color: #B8D3E8;
        font-size: 11px;
        margin-top: 7px;
    }

    .pillar-card {
        background: linear-gradient(145deg, #142944, #0B1728);
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 18px 14px;
        min-height: 145px;
        height: 100%;
    }

    .pillar-number {
        color: var(--cyan);
        font-size: 12px;
        font-weight: 900;
        letter-spacing: 1px;
    }

    .pillar-title {
        color: var(--maize);
        font-size: 16px;
        font-weight: 900;
        margin: 8px 0;
        letter-spacing: 0.6px;
    }

    .pillar-copy {
        color: #DCE8F3;
        font-size: 13px;
        line-height: 1.55;
    }

    .broadcast-card {
        background: linear-gradient(135deg, #142C49, #0B1728);
        border: 1px solid rgba(255, 203, 5, 0.7);
        border-radius: 15px;
        padding: 22px;
        margin: 12px 0;
        line-height: 1.7;
    }

    .broadcast-script {
        background: #081522;
        border: 1px solid var(--cyan);
        border-left: 5px solid var(--maize);
        border-radius: 13px;
        padding: 22px;
        color: #F4F7FB;
        line-height: 1.85;
        font-family: Arial, Helvetica, sans-serif;
        font-size: 16px;
        letter-spacing: 0.2px;
        white-space: pre-wrap;
        overflow-wrap: break-word;
    }

    .footer {
        text-align: center;
        color: #A9BED1;
        padding: 22px 10px 8px 10px;
        font-size: 12px;
        line-height: 1.9;
        letter-spacing: 0.6px;
    }

    div[data-testid="stTabs"] button {
        color: #E5EDF7 !important;
        font-weight: 850 !important;
        font-size: 13px !important;
    }

    div[data-testid="stTabs"] button[aria-selected="true"] {
        color: var(--maize) !important;
        border-bottom-color: var(--cyan) !important;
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
        color: var(--cyan) !important;
    }

    .stProgress > div > div > div > div {
        background-color: var(--cyan);
    }

    .js-plotly-plot .xtick text,
    .js-plotly-plot .ytick text,
    .js-plotly-plot .gtitle,
    .js-plotly-plot .xtitle,
    .js-plotly-plot .ytitle,
    .js-plotly-plot .legendtext {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
    }

    
    @media (max-width: 700px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
            padding-top: 1.2rem;
        }

        .brand-header {
            padding: 20px;
            text-align: center;
        }

        .brand-subtitle {
            letter-spacing: 1.2px;
        }

        div[data-testid="stImage"] {
            width: 100% !important;
            display: flex !important;
            justify-content: center !important;
            align-items: center !important;
            overflow: visible !important;
            padding-top: 15px !important;
        }

        div[data-testid="stImage"] img {
            width: 100% !important;
            max-width: 175px !important;
            height: auto !important;
            object-fit: contain !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------

# --------------------------------------------------
# HEADER
# --------------------------------------------------
logo_col, title_col = st.columns(
    [1, 4],
    vertical_alignment="center",
    gap="small",
)

with logo_col:
    try:
        st.markdown(
            """
            <div style="
                width: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 12px 4px 12px 4px;
                overflow: visible;
            ">
            """,
            unsafe_allow_html=True,
        )

        st.image(
            "Eagles Hill Sports Logo.png",
            width=175,
        )

        st.markdown("</div>", unsafe_allow_html=True)

    except Exception:
        st.markdown(
            '<div class="stat-card"><div class="stat-number">EH</div>'
            '<div class="stat-label">EAGLES HILL</div></div>',
            unsafe_allow_html=True,
        )

with title_col:
    st.markdown(
        """
        <div class="brand-header">
            <div class="brand-name">EAGLES HILL</div>
            <div class="brand-subtitle">SPORTS ANALYTICS &amp; BROADCASTING</div>
            <div class="brand-tagline">TURNING BASKETBALL DATA INTO STORIES</div>
            <div class="brand-motto">ANALYZE. &nbsp; UNDERSTAND. &nbsp; TEACH. &nbsp; COMMUNICATE.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------
home_tab, about_tab, analytics_tab, broadcast_tab, data_tab = st.tabs(
    [
        "🏠 HOME",
        "⚡ ABOUT EAGLES HILL",
        "📊 PLAYER ANALYTICS",
        "🎙️ BROADCASTER'S CORNER",
        "📡 DATA & SOURCES",
    ]
)



# --------------------------------------------------
# HOME
# --------------------------------------------------
with home_tab:
    st.markdown('<div class="eyebrow">WELCOME</div>', unsafe_allow_html=True)
    st.title("Basketball insight. Clear storytelling.")
    st.markdown(
        """
        <div class="info-card">
            <div class="info-heading">SPORTS. DATA. TECHNOLOGY. STORYTELLING.</div>
            Eagles Hill Sports Analytics and Broadcasting explores how
            statistics, Python programming, and data visualization can help
            audiences understand basketball beyond the scoreboard.
            <br><br>
            This prototype brings player statistics to life through
            performance metrics, visual explanations, and broadcasting.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">FEATURED PLAYER SPOTLIGHT</div>', unsafe_allow_html=True)
    image_col, profile_col = st.columns([1, 1.55], vertical_alignment="center")

    with image_col:
        st.image(TREY_IMAGE, use_container_width=True)
        st.caption("Trey McKenney | Michigan Wolverines")

    with profile_col:
        st.markdown(
            '<div class="eyebrow">PLAYER PERFORMANCE DASHBOARD</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<h1 style="color:#FFCB05 !important; margin-top:0;">Trey McKenney</h1>',
            unsafe_allow_html=True,
        )
        st.markdown(
            "Explore scoring, rebounding, playmaking, shooting, and playing time "
            "through one player-focused statistical snapshot."
        )
        st.markdown(
            f"""
            <div class="info-card">
                <b class="highlight">SEASON:</b> {SEASON}<br>
                <b class="highlight">GAMES REPRESENTED:</b> {GAMES}<br>
                <b class="highlight">STATISTICS THROUGH:</b> {UPDATED}<br>
                <b class="highlight">DATA PROVIDER:</b> University of Michigan Athletics
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-title">THE EAGLES HILL METHOD</div>', unsafe_allow_html=True)
    pillars = [
        ("01", "ANALYZE", "Study basketball statistics and performance."),
        ("02", "UNDERSTAND", "Find context and meaning in the numbers."),
        ("03", "TEACH", "Make sports analytics easier to learn."),
        ("04", "COMMUNICATE", "Turn insights into clear stories."),
    ]
    cols = st.columns(4)
    for col, (number, heading, description) in zip(cols, pillars):
        with col:
            st.markdown(
                f"""
                <div class="pillar-card">
                    <div class="pillar-number">{number}</div>
                    <div class="pillar-title">{heading}</div>
                    <div class="pillar-copy">{description}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-title">EXPLORE THE PLATFORM</div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-heading">PLAYER ANALYTICS</div>
                Explore season averages, shooting percentages, performance
                comparisons, and automatically generated statistical observations.
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-heading">BROADCASTER'S CORNER</div>
                Turn player statistics and a featured game recap into a
                structured basketball presentation.
            </div>
            """,
            unsafe_allow_html=True,
        )

# --------------------------------------------------
# ABOUT EAGLES HILL
# --------------------------------------------------
with about_tab:
    st.markdown('<div class="eyebrow">WHO WE ARE</div>', unsafe_allow_html=True)
    st.title("About Eagles Hill")
    st.markdown(
        """
        <div class="info-card">
            Eagles Hill Sports Analytics and Broadcasting is a project built
            around the connection between basketball, technology, data,
            education, and storytelling.
            <br><br>
            We believe statistics become more powerful when people can
            understand what they mean and communicate the story behind them.
        </div>
        """,
        unsafe_allow_html=True,
    )

    mission_tab, approach_tab, vision_tab = st.tabs(
        ["🎯 OUR MISSION", "💻 OUR APPROACH", "🚀 OUR VISION"]
    )

    with mission_tab:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-heading">OUR MISSION</div>
                To use sports analytics, data visualization, and storytelling
                to make basketball statistics easier to understand, inform
                audiences, and connect fans with the game beyond the numbers.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with approach_tab:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-heading">OUR APPROACH</div>
                We combine Python programming, statistical analysis,
                data visualization, and sports broadcasting to transform
                basketball data into meaningful insights and compelling stories.
                <br><br>
                Analytics should not just display numbers. It should help
                explain what those numbers mean.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with vision_tab:
        st.markdown(
            """
            <div class="info-card">
                <div class="info-heading">OUR VISION</div>
                To build an accessible sports analytics and broadcasting
                platform that connects basketball fans, students, and the
                sports community through interactive data, player analysis,
                education, and storytelling.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-title">OUR FOUNDATION</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="info-card">
            <div class="info-heading">FROM NUMBERS TO KNOWLEDGE</div>
            <b class="highlight">PYTHON:</b> Organizing and analyzing data.<br>
            <b class="highlight">STATISTICS:</b> Understanding performance.<br>
            <b class="highlight">VISUALIZATION:</b> Making information visible.<br>
            <b class="highlight">BROADCASTING:</b> Communicating the story.
        </div>
        """,
        unsafe_allow_html=True,
    )

# --------------------------------------------------
# PLAYER ANALYTICS
# --------------------------------------------------
with analytics_tab:
    st.markdown('<div class="eyebrow">PLAYER PERFORMANCE</div>', unsafe_allow_html=True)
    st.title("Trey McKenney | Player Analytics")
    st.caption(f"{SEASON} season snapshot · {GAMES} games represented · Through {UPDATED}")
    st.image(TREY_IMAGE, width=220)
    st.caption("Trey McKenney | Michigan Wolverines")

    st.markdown('<div class="section-title">KEY PERFORMANCE METRICS</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    for col, (label, value) in zip(cols, stats.items()):
        with col:
            col.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-label">{label}</div>
                    <div class="stat-number">{value:.1f}</div>
                    <div class="stat-note">PER GAME</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-title">SHOOTING PERFORMANCE</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for col, (label, value) in zip(cols, shooting.items()):
        with col:
            col.markdown(
                f"""
                <div class="stat-card">
                    <div class="stat-label">{label}</div>
                    <div class="stat-number">{value:.1f}%</div>
                    <div class="stat-note">SEASON PERCENTAGE</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-title">PERFORMANCE PROFILE</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">A side-by-side view of three per-game contributions. '
        'Each category keeps its own unit; bar heights should not be read as a direct ranking '
        'of overall player value.</div>',
        unsafe_allow_html=True,
    )

    profile = go.Figure(
        go.Bar(
            x=["Points", "Rebounds", "Assists"],
            y=[points, rebounds, assists],
            marker=dict(
                color=["#FFCB05", "#38BDF8", "#8B91FF"],
                line=dict(color="#FFFFFF", width=1),
            ),
            text=[f"{points:.1f}", f"{rebounds:.1f}", f"{assists:.1f}"],
            textposition="outside",
            textfont=dict(color="white", size=15),
        )
    )
    profile.update_layout(
        title=dict(text="AVERAGES PER GAME", font=dict(color="#38BDF8", size=19)),
        xaxis=dict(title="Statistical category", color="white"),
        yaxis=dict(title="Average", color="white", gridcolor="rgba(255,255,255,0.12)"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8,20,36,0.8)",
        font=dict(color="white"),
        height=370,
        margin=dict(t=65, b=45, l=35, r=20),
    )
    st.plotly_chart(profile, use_container_width=True)

    st.markdown('<div class="section-title">EAGLES HILL TARGET TRACKER</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="section-subtitle">
            These are proposed Eagles Hill reference benchmarks, not official
            University of Michigan or coaching-staff goals. Progress is shown
            as a percentage of each benchmark so different units can be compared
            without putting points, rebounds, assists, and minutes on one raw scale.
        </div>
        """,
        unsafe_allow_html=True,
    )

    actuals = {
        "Points": points,
        "Rebounds": rebounds,
        "Assists": assists,
        "Minutes": minutes,
    }

    target_rows = []
    for category, actual in actuals.items():
        target = targets[category]
        progress = (actual / target * 100) if target else 0
        target_rows.append(
            {
                "Category": category,
                "Actual": actual,
                "Benchmark": target,
                "Benchmark reached": progress,
            }
        )

    target_df = pd.DataFrame(target_rows)
    target_fig = go.Figure()
    target_fig.add_trace(
        go.Bar(
            name="Benchmark reached",
            x=target_df["Category"],
            y=target_df["Benchmark reached"],
            marker_color="#38BDF8",
            text=[f"{v:.0f}%" for v in target_df["Benchmark reached"]],
            textposition="outside",
            textfont=dict(color="white"),
        )
    )
    target_fig.add_hline(
        y=100,
        line_dash="dash",
        line_color="#FFCB05",
        annotation_text="100% of benchmark",
        annotation_font_color="#FFCB05",
    )
    target_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8,20,36,0.8)",
        font=dict(color="white"),
        height=360,
        yaxis=dict(
            title="Percent of proposed benchmark",
            range=[0, max(125, float(target_df["Benchmark reached"].max()) + 20)],
            gridcolor="rgba(0,217,255,0.16)",
            ticksuffix="%",
        ),
        xaxis=dict(title="Performance category"),
        showlegend=False,
        margin=dict(t=45, b=45, l=35, r=20),
    )
    st.plotly_chart(target_fig, use_container_width=True)

    
    st.dataframe(
        target_df.rename(
            columns={
                "Actual": "Current average",
                "Benchmark": "Proposed benchmark",
                "Benchmark reached": "Benchmark reached (%)",
            }
        ).style.format(
            {
                "Current average": "{:.1f}",
                "Proposed benchmark": "{:.1f}",
                "Benchmark reached (%)": "{:.1f}%",
            }
        ).set_properties(
            **{
                "background-color": "#091827",
                "color": "#EAF6FF",
                "border-color": "#164B68",
            }
        ).set_table_styles(
            [
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#102A43"),
                        ("color", "#FFCB05"),
                        ("border-color", "#38BDF8"),
                    ],
                }
            ]
        ),
        use_container_width=True,
        hide_index=True,
    )



    st.markdown('<div class="section-title">INTERACTIVE STAT EXPLORER</div>', unsafe_allow_html=True)
    all_stats = {**stats, **shooting}
    selected = st.selectbox("Choose a statistic to explore:", list(all_stats.keys()))
    selected_value = all_stats[selected]
    selected_display = (
        f"{selected_value:.1f}%"
        if "Percentage" in selected
        else f"{selected_value:.1f}"
    )
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">SELECTED PERFORMANCE METRIC</div>
            <div class="stat-number">{selected_display}</div>
            <div class="stat-note">{html.escape(selected.upper())}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">AUTOMATED PERFORMANCE INSIGHTS</div>', unsafe_allow_html=True)
    insights = [
        ("SCORING", f"Trey is averaging {points:.1f} points per game."),
        ("REBOUNDING", f"Trey is averaging {rebounds:.1f} rebounds per game."),
        ("PLAYMAKING", f"Trey is averaging {assists:.1f} assists per game."),
        (
            "SHOOTING",
            f"Trey is shooting {shooting['Three-Point Percentage']:.1f}% "
            "from three-point range.",
        ),
        ("PLAYING TIME", f"Trey is averaging {minutes:.1f} minutes per game."),
    ]

    for heading, message in insights:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-heading">{heading} INSIGHT</div>
                {message}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-title">BEYOND THE NUMBERS</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="info-card">
            <div class="info-heading">THE STORY BEHIND THE STATISTICS</div>
            Trey is averaging {points:.1f} points, {rebounds:.1f} rebounds,
            and {assists:.1f} assists per game while playing {minutes:.1f}
            minutes per game.
            <br><br>
            His shooting profile adds another layer of context:
            {shooting['Field Goal Percentage']:.1f}% from the field,
            {shooting['Three-Point Percentage']:.1f}% from three-point range,
            and {shooting['Free Throw Percentage']:.1f}% from the free-throw line.
            <br><br>
            Looking at several measures together gives audiences a broader
            statistical snapshot than any single number can provide.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="info-card">
            <div class="info-heading">THE EAGLES HILL TAKEAWAY</div>
            Basketball analytics is about more than displaying statistics.
            It is about adding context, asking useful questions, and
            communicating what the numbers can—and cannot—tell us.
        </div>
        """,
        unsafe_allow_html=True,
    )

# --------------------------------------------------
# BROADCASTER'S CORNER
# --------------------------------------------------
with broadcast_tab:
    st.markdown('<div class="eyebrow">SPORTS STORYTELLING</div>', unsafe_allow_html=True)
    st.title("Broadcaster's Corner")
    st.markdown(
        """
        <div class="broadcast-card">
            <div class="info-heading">TURN NUMBERS INTO A STORY</div>
            Sports broadcasting connects statistics with the audience.
            Generate a structured player spotlight using the saved season
            snapshot and featured game recap.
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("🎙️ GENERATE BROADCASTING SCRIPT", use_container_width=True):
        script = f"""PLAYER SPOTLIGHT: {PLAYER}

2026–27 SEASON SNAPSHOT — THROUGH {UPDATED}

Through {GAMES} games this season, Trey is averaging:
• {points:.1f} points per game
• {rebounds:.1f} rebounds per game
• {assists:.1f} assists per game
• {minutes:.1f} minutes per game

SHOOTING PERFORMANCE

Trey is shooting {shooting['Field Goal Percentage']:.1f}% from the field,
including {shooting['Three-Point Percentage']:.1f}% from three-point range.
At the free-throw line, he is shooting {shooting['Free Throw Percentage']:.1f}%.

FEATURED PERFORMANCE: NORTHWESTERN — DECEMBER 12

Michigan defeated Northwestern 90–74.
Trey scored 20 points and grabbed a career-best 9 rebounds
in 32 minutes. He shot 6-for-15 from the field,
2-for-7 from three-point range, and 6-for-6
from the free-throw line.

THE STORY BEHIND THE NUMBERS

Trey's season averages show his scoring and his contributions
beyond scoring. His performance against Northwestern is one
example: he paired 20 points with 9 rebounds.

THE EAGLES HILL TAKEAWAY

Basketball analytics is about more than displaying statistics.
It is about identifying meaningful performances, understanding
what the numbers reveal, and communicating the story
behind the game to the audience.

ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.

This is Eagles Hill Sports Analytics and Broadcasting.
TURNING BASKETBALL DATA INTO STORIES."""

        st.session_state["eagles_hill_broadcast_script"] = script

    if "eagles_hill_broadcast_script" in st.session_state:
        st.markdown(
            '<div class="section-title">YOUR BROADCASTING SCRIPT</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="broadcast-script">'
            + html.escape(
                st.session_state["eagles_hill_broadcast_script"]
            )
            + '</div>',
            unsafe_allow_html=True,
        )

        st.caption("Your script is displayed in the Eagles Hill theme.")

# --------------------------------------------------
# DATA & SOURCES
# --------------------------------------------------
with data_tab:
    st.markdown('<div class="eyebrow">TRANSPARENCY & METHODOLOGY</div>', unsafe_allow_html=True)
    st.title("Data & Sources")
    st.markdown(
        f"""
        <div class="info-card">
            <div class="info-heading">DATA PROVIDER</div>
            University of Michigan Athletics — Men's Basketball
            <br><br>
            <b class="highlight">Season:</b> {SEASON}<br>
            <b class="highlight">Games represented:</b> {GAMES}<br>
            <b class="highlight">Statistics through:</b> {UPDATED}
            <br><br>
            The figures displayed on this prototype are a saved statistical
            snapshot entered into the application. They are not a live data feed
            and may change as the season continues. Please verify the figures
            against the official source before relying on or republishing them.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button("VIEW OFFICIAL MICHIGAN ATHLETICS STATISTICS", OFFICIAL_STATS_URL)

    st.markdown('<div class="section-title">HOW THIS PROJECT WORKS</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="info-card">
            <div class="info-heading">THE ANALYTICS PROCESS</div>
            <b class="highlight">1. COLLECT</b> — Gather basketball statistics.<br>
            <b class="highlight">2. ANALYZE</b> — Examine performance data using Python.<br>
            <b class="highlight">3. VISUALIZE</b> — Build charts and interactive graphics.<br>
            <b class="highlight">4. INTERPRET</b> — Explain what the numbers mean.<br>
            <b class="highlight">5. COMMUNICATE</b> — Turn insights into stories.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">IMPORTANT CONTEXT</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="info-card">
            Eagles Hill is an independent sports analytics and broadcasting
            project. Player statistics and game details are presented for
            educational and storytelling purposes. Proposed target benchmarks
            are illustrative and are not official team objectives.
        </div>
        """,
        unsafe_allow_html=True,
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("---")
st.markdown(
    f"""
    <div class="footer">
        <b style="color:#FFCB05;">🏀 EAGLES HILL SPORTS ANALYTICS &amp; BROADCASTING</b><br>
        ANALYZE. UNDERSTAND. TEACH. COMMUNICATE.<br>
        TURNING BASKETBALL DATA INTO STORIES<br><br>
        <a href="{YOUTUBE_URL}" target="_blank"
           style="display:inline-block; background:#D71920; color:white !important;
                  padding:11px 22px; border-radius:8px; text-decoration:none;
                  font-weight:900;">
            ▶ VISIT EAGLES HILL ON YOUTUBE
        </a>
        <br><br>
        <a href="{WEBSITE_URL}" target="_blank">EAGLESHILLSPORTS.COM</a><br>
        <span style="color:#7892AA;">© 2026 Eagles Hill Sports Analytics &amp; Broadcasting</span>
    </div>
    """,
    unsafe_allow_html=True,
)

