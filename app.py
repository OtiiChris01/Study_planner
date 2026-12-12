"""
GradeLift Study Planner — distinctive landing page
Run: streamlit run app.py
"""
from pathlib import Path
import streamlit as st
st.set_page_config(
    page_title="GradeLift | Study Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed",
)
ROOT = Path(__file__).parent
LOGO = ROOT / "assets" / "gradelift_logo.png"
# Brand palette
PURPLE = "#6736C8"
PURPLE_DARK = "#45218F"
INK = "#211A35"
CREAM = "#FFFCF7"
LAVENDER = "#F0EAFE"
LILAC = "#E2D5FF"
CORAL = "#F28B78"
MUTED = "#716B7D"
WHITE = "#FFFFFF"
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    :root {{
      --purple:{PURPLE}; --ink:{INK}; --cream:{CREAM}; --muted:{MUTED};
      --lavender:{LAVENDER}; --lilac:{LILAC}; --coral:{CORAL};
    }}
    html, body, [class*="st-"] {{font-family:'DM Sans',sans-serif;}}
    .stApp {{background:var(--cream); color:var(--ink);}}
    #MainMenu, footer, header {{visibility:hidden;}}
    [data-testid="stHeader"] {{height:0;}}
    .block-container {{max-width:1160px;padding:1.1rem 1.35rem 3rem;}}
    /* Header */
    .brand-name {{font-family:'Manrope',sans-serif;font-weight:800;font-size:1.55rem;
      letter-spacing:-1px;color:var(--ink);}}
    .brand-dot {{color:var(--purple);}}
    .nav {{display:flex;justify-content:flex-end;align-items:center;gap:1.5rem;
      min-height:48px;font-size:.92rem;font-weight:700;color:#625A70;}}
    .nav a {{color:inherit;text-decoration:none;}}
    .nav a:hover {{color:var(--purple);}}
    .header-line {{height:1px;background:#EDE7F2;margin:.7rem 0 2.6rem;}}
    /* Hero */
    .hero-grid {{display:grid;grid-template-columns:1.08fr .92fr;gap:2rem;
      align-items:center;padding:1.1rem 0 3.6rem;}}
    .eyebrow {{display:inline-flex;align-items:center;gap:.55rem;background:var(--lavender);
      color:var(--purple-dark);border-radius:999px;padding:.5rem .85rem;
      font-size:.82rem;font-weight:800;letter-spacing:.2px;margin-bottom:1.2rem;}}
    .eyebrow-mark {{width:8px;height:8px;border-radius:50%;background:var(--coral);}}
    .hero-title {{font-family:'Manrope',sans-serif;font-size:clamp(2.7rem,6vw,5rem);
      line-height:1.02;letter-spacing:-3px;font-weight:800;color:var(--ink);
      margin:0 0 1.1rem;}}
    .hero-title .accent {{color:var(--purple);}}
    .hero-copy {{font-size:1.12rem;line-height:1.75;color:var(--muted);
      max-width:570px;margin:0 0 1.5rem;}}
    .micro-note {{font-size:.86rem;color:#81798D;margin-top:1rem;}}
    /* Dashboard preview */
    .preview-shell {{background:#EEE7FC;border-radius:34px;padding:1.15rem;
      position:relative;overflow:hidden;min-height:405px;}}
    .flight-orbit {{position:absolute;width:300px;height:300px;border:2px dashed #BDA7EE;
      border-radius:50%;right:-125px;top:-125px;}}
    .preview-card {{position:relative;background:#fff;border:1px solid #E8E0F4;
      border-radius:22px;padding:1.25rem;box-shadow:0 15px 35px rgba(51,30,91,.09);}}
    .preview-top {{display:flex;justify-content:space-between;align-items:center;
      margin-bottom:1.1rem;}}
    .preview-label {{font-size:.75rem;color:#81798D;font-weight:700;}}
    .preview-date {{font-size:.78rem;color:var(--purple);font-weight:800;
      background:var(--lavender);padding:.35rem .6rem;border-radius:999px;}}
    .preview-heading {{font-family:'Manrope',sans-serif;font-size:1.35rem;
      font-weight:800;color:var(--ink);margin-bottom:.2rem;}}
    .preview-sub {{font-size:.85rem;color:var(--muted);margin-bottom:1rem;}}
    .progress-track {{height:9px;border-radius:99px;background:#EEEAF4;overflow:hidden;}}
    .progress-fill {{height:100%;width:62%;border-radius:99px;background:var(--purple);}}
    .progress-caption {{display:flex;justify-content:space-between;font-size:.75rem;
      color:var(--muted);margin-top:.45rem;}}
    .task {{display:flex;align-items:center;gap:.75rem;padding:.8rem .1rem;
      border-bottom:1px solid #F0ECF4;}}
    .task:last-child {{border-bottom:0;padding-bottom:.1rem;}}
    .task-check {{width:25px;height:25px;display:flex;align-items:center;justify-content:center;
      border-radius:8px;background:var(--lavender);color:var(--purple);font-weight:800;}}
    .task-title {{font-size:.88rem;font-weight:700;color:var(--ink);}}
    .task-meta {{font-size:.73rem;color:#8A8294;margin-top:.15rem;}}
    .task-time {{margin-left:auto;font-size:.75rem;color:#776D88;font-weight:700;white-space:nowrap;}}
    .rest-note {{position:relative;margin:1rem 0 0 auto;width:75%;background:#FFF2EC;
      border:1px solid #F9D7CC;border-radius:16px;padding:.8rem 1rem;color:#7A5148;
      font-size:.82rem;font-weight:700;}}
    .rest-note span {{color:var(--coral);margin-right:.35rem;}}
    /* Buttons */
    div.stButton>button {{width:100%;min-height:3.2rem;border-radius:13px;
      font-weight:800;font-size:.96rem;border:1.5px solid var(--ink);
      transition:transform .15s ease,box-shadow .15s ease;}}
    div.stButton>button[kind="primary"] {{background:var(--purple);color:#fff;
      box-shadow:4px 4px 0 var(--ink);}}
    div.stButton>button[kind="primary"]:hover {{background:var(--purple-dark);color:#fff;
      transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink);}}
    div.stButton>button[kind="secondary"] {{background:#fff;color:var(--ink);
      box-shadow:3px 3px 0 #D8CBEF;}}
    div.stButton>button[kind="secondary"]:hover {{background:var(--lavender);color:var(--ink);}}
    /* Sections */
    .section {{padding:3rem 0 1.2rem;}}
    .section-label {{font-size:.76rem;text-transform:uppercase;letter-spacing:1.8px;
      color:var(--purple);font-weight:800;text-align:center;margin-bottom:.65rem;}}
    .section-title {{font-family:'Manrope',sans-serif;font-size:clamp(2rem,4.5vw,3.1rem);
      font-weight:800;letter-spacing:-1.7px;line-height:1.12;text-align:center;
      color:var(--ink);margin:0 0 .75rem;}}
    .section-copy {{max-width:680px;text-align:center;margin:0 auto 2rem;
      color:var(--muted);line-height:1.7;font-size:1.05rem;}}
    .feature {{background:#fff;border:1px solid #EAE3F1;border-radius:20px;
      padding:1.3rem;min-height:175px;margin-bottom:1rem;}}
    .feature-top {{display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem;}}
    .feature-symbol {{width:42px;height:42px;border-radius:13px;background:var(--lavender);
      display:flex;align-items:center;justify-content:center;color:var(--purple);
      font-size:1.15rem;font-weight:800;}}
    .feature-number {{font-size:.75rem;font-weight:800;color:#A59BB4;}}
    .feature h3 {{font-size:1.04rem;font-weight:800;margin:0 0 .4rem;color:var(--ink);}}
    .feature p {{font-size:.91rem;line-height:1.6;color:var(--muted);margin:0;}}
    /* Journey */
    .journey {{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem;margin-top:1.7rem;}}
    .journey-step {{background:#fff;border-radius:18px;padding:1.15rem;
      border:1px solid #EAE3F1;position:relative;}}
    .journey-step:nth-child(even) {{background:#F1EBFC;}}
    .journey-num {{font-family:'Manrope',sans-serif;color:var(--purple);
      font-weight:800;font-size:1.45rem;margin-bottom:.65rem;}}
    .journey-step h3 {{font-size:.95rem;font-weight:800;margin:0 0 .35rem;color:var(--ink);}}
    .journey-step p {{font-size:.82rem;line-height:1.55;color:var(--muted);margin:0;}}
    .rest-banner {{display:flex;align-items:center;justify-content:space-between;gap:1.5rem;
      background:var(--ink);color:#fff;border-radius:24px;padding:1.8rem 2rem;margin-top:3.2rem;}}
    .rest-banner h2 {{font-family:'Manrope',sans-serif;font-size:clamp(1.45rem,3vw,2.1rem);
      font-weight:800;margin:0 0 .4rem;color:#fff;letter-spacing:-.8px;}}
    .rest-banner p {{margin:0;color:#DDD5EA;line-height:1.6;max-width:650px;font-size:.95rem;}}
    .rest-icon {{flex:0 0 62px;width:62px;height:62px;border-radius:19px;
      background:#3B2B56;color:#F5C6B8;display:flex;align-items:center;
      justify-content:center;font-size:1.8rem;}}
    .footer {{text-align:center;border-top:1px solid #EDE7F2;margin-top:3rem;
      padding:1.4rem 0 .4rem;color:#898194;font-size:.84rem;line-height:1.8;}}
    @media(max-width:760px) {{
      .block-container {{padding:.7rem 1rem 2rem;}}
      .header-line {{margin:.55rem 0 1.5rem;}}
      .nav {{gap:.75rem;font-size:.75rem;}}
      .brand-name {{font-size:1.25rem;}}
      .hero-grid {{grid-template-columns:1fr;gap:1.6rem;padding:.4rem 0 2.5rem;}}
      .hero-title {{font-size:clamp(2.7rem,12vw,4rem);letter-spacing:-2px;}}
      .hero-copy {{font-size:1rem;}}
      .preview-shell {{min-height:0;padding:.85rem;}}
      .journey {{grid-template-columns:1fr 1fr;}}
      .rest-banner {{padding:1.4rem;}}
    }}
    @media(max-width:430px) {{
      .nav {{gap:.55rem;font-size:.69rem;}}
      .journey {{grid-template-columns:1fr 1fr;gap:.55rem;}}
      .journey-step {{padding:.9rem;}}
      .rest-icon {{display:none;}}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)
# Header
h1, h2 = st.columns([1, 1.6], vertical_alignment="center")
with h1:
    if LOGO.exists():
        st.image(str(LOGO), width=190)
    else:
        st.markdown(
            '<div class="brand-name">GradeLift<span class="brand-dot">.</span></div>',
            unsafe_allow_html=True,
        )
with h2:
    st.markdown(
        '<div class="nav"><a href="#features">Features</a><a href="#journey">How it works</a><a href="#about">Our approach</a><a href="#signin">Sign in</a></div>',
        unsafe_allow_html=True,
    )
st.markdown('<div class="header-line"></div>', unsafe_allow_html=True)
# Hero
left, right = st.columns([1.05, .95], gap="large", vertical_alignment="center")
with left:
    st.markdown(
        """
        <div class="eyebrow"><span class="eyebrow-mark"></span> A calmer way to study</div>
        <h1 class="hero-title">Make your study time <span class="accent">count.</span></h1>
        <p class="hero-copy">
          Your courses, study materials and daily plans — brought together in one
          thoughtful space. Build a study routine that fits your workload and your life.
        </p>
        """,
        unsafe_allow_html=True,
    )
    b1, b2 = st.columns(2, gap="small")
    with b1:
        if st.button("Get started  →", type="primary", key="start"):
            st.info("Student registration is coming in the next development stage.")
    with b2:
        if st.button("Sign in", type="secondary", key="login"):
            st.info("Student login will be available when account features are added.")
    st.markdown(
        '<div class="micro-note">For university students across every discipline · Free to get started</div>',
        unsafe_allow_html=True,
    )
with right:
    st.markdown(
        """
        <div class="preview-shell">
          <div class="flight-orbit"></div>
          <div class="preview-card">
            <div class="preview-top">
              <div class="preview-label">YOUR STUDY SPACE</div>
              <div class="preview-date">TODAY · MON</div>
            </div>
            <div class="preview-heading">A little progress adds up.</div>
            <div class="preview-sub">Your day, at a glance</div>
            <div class="progress-track"><div class="progress-fill"></div></div>
            <div class="progress-caption"><span>Daily plan</span><strong>2 of 3 sessions</strong></div>
            <div style="height:15px"></div>
            <div class="task">
              <div class="task-check">✓</div>
              <div><div class="task-title">Review lecture notes</div><div class="task-meta">Cell Biology · Topic 03</div></div>
              <div class="task-time">9:00 AM</div>
            </div>
            <div class="task">
              <div class="task-check">✓</div>
              <div><div class="task-title">Practice questions</div><div class="task-meta">Biochemistry · 20 questions</div></div>
              <div class="task-time">11:00 AM</div>
            </div>
            <div class="task">
              <div class="task-check">2</div>
              <div><div class="task-title">Continue your reading</div><div class="task-meta">Course topic · 12 pages</div></div>
              <div class="task-time">2:00 PM</div>
            </div>
          </div>
          <div class="rest-note"><span>✦</span> Break time belongs in the plan, too.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
# Features
st.markdown('<div id="features"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="section">
      <div class="section-label">Built around the way students work</div>
      <h2 class="section-title">Everything has its place.</h2>
      <p class="section-copy">From the first topic you add to the final revision session, keep your academic workload clear and manageable.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
features = [
    ("▦", "Course organisation", "Keep courses and topics organised, and add new ones as your semester moves forward."),
    ("▤", "Material-aware planning", "Record pages, slides, videos and questions so your workload is more than just a list of topics."),
    ("◷", "Realistic daily plans", "Plan around your available time, personal study pace, priorities and commitments."),
    ("↗", "Progress you can see", "Track completed work, identify topics that need attention and reflect on your consistency."),
    ("⇄", "Flexible rescheduling", "Move unfinished tasks and adjust your day when lectures or life get in the way."),
    ("☼", "Rest built in", "Make space for breaks and personal time instead of treating rest as an afterthought."),
]
for i in range(0, len(features), 3):
    cols = st.columns(3, gap="medium")
    for col, item in zip(cols, features[i:i+3]):
        symbol, title, desc = item
        with col:
            st.markdown(
                f'<div class="feature"><div class="feature-top"><div class="feature-symbol">{symbol}</div><div class="feature-number">0{features.index(item)+1}</div></div><h3>{title}</h3><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )
# Journey
st.markdown('<div id="journey"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="section">
      <div class="section-label">A simple starting point</div>
      <h2 class="section-title">Your study journey,<br>one step at a time.</h2>
      <p class="section-copy">GradeLift helps turn a busy semester into a sequence of manageable actions.</p>
    </div>
    <div class="journey">
      <div class="journey-step"><div class="journey-num">01</div><h3>Bring in your courses</h3><p>Add the courses and topics you're working through.</p></div>
      <div class="journey-step"><div class="journey-num">02</div><h3>Map your materials</h3><p>Enter pages, slides, videos or question counts.</p></div>
      <div class="journey-step"><div class="journey-num">03</div><h3>Shape your day</h3><p>Generate a plan that respects your time and study pace.</p></div>
      <div class="journey-step"><div class="journey-num">04</div><h3>Keep moving forward</h3><p>Track progress and adjust as your schedule changes.</p></div>
    </div>
    """,
    unsafe_allow_html=True,
)
# Philosophy / footer
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="rest-banner">
      <div><h2>Progress needs breathing room.</h2>
      <p>GradeLift is built on a simple idea: a good study plan should help you learn consistently without asking you to fill every hour of your day.</p></div>
      <div class="rest-icon">✦</div>
    </div>
    <div class="footer"><strong>GradeLift Study Planner</strong><br>
    Plan with purpose. Learn at your pace. Make room for rest.<br>
    © 2026 GradeLift. All rights reserved.</div>
    """,
    unsafe_allow_html=True,
)
