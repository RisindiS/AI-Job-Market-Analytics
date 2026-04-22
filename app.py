import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="DSJobScope — AI Job Market Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── PROFESSIONAL THEME CSS (matching screenshot exactly) ──────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&family=Outfit:wght@700;800;900&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0f1117;
    color: #c8d0e8;
}
.main { background-color: #0f1117; }
.block-container { padding-top: 1rem !important; padding-bottom: 2rem !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #161b2c !important;
    border-right: 1px solid rgba(99,115,177,0.2);
}
[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }
.sidebar-logo {
    display: flex; align-items: center; gap: 10px;
    padding: 0 4px 20px; border-bottom: 1px solid rgba(99,115,177,0.2);
    margin-bottom: 20px;
}
.sidebar-logo-icon {
    width: 36px; height: 36px; border-radius: 8px;
    background: linear-gradient(135deg,#3b82f6,#8b5cf6);
    display: flex; align-items: center; justify-content: center;
    font-size: 18px; flex-shrink:0;
}
.sidebar-logo-text { font-family:'Outfit',sans-serif; font-size:1.1rem; font-weight:800; color:#fff; }
.sidebar-logo-sub { font-size:0.6rem; letter-spacing:2px; color:#6b7fad; text-transform:uppercase; }
.filter-label {
    font-size: 0.7rem; letter-spacing: 1.5px; text-transform: uppercase;
    color: #a8c0f0; font-weight: 700; margin: 20px 0 6px;
}

/* ── Hero Card ── */
.hero-card {
    background: linear-gradient(135deg, #1a2035 0%, #1e2640 60%, #1a2035 100%);
    border: 1px solid rgba(99,115,177,0.25);
    border-radius: 20px; padding: 36px 40px; margin-bottom: 24px;
    position: relative; overflow: hidden;
}
.hero-card::before {
    content: ''; position: absolute; top: -80px; right: -80px;
    width: 300px; height: 300px; border-radius: 50%;
    background: radial-gradient(circle, rgba(99,115,177,0.08) 0%, transparent 70%);
    pointer-events: none;
}
.hero-badges { display:flex; gap:10px; flex-wrap:wrap; margin-bottom:20px; }
.hero-badge {
    display:inline-flex; align-items:center; gap:6px;
    padding: 5px 14px; border-radius: 999px; font-size:0.72rem;
    font-weight:600; letter-spacing:0.5px;
}
.badge-blue  { background:rgba(59,130,246,0.15); border:1px solid rgba(59,130,246,0.35); color:#93c5fd; }
.badge-green { background:rgba(16,185,129,0.15); border:1px solid rgba(16,185,129,0.35); color:#6ee7b7; }
.badge-gold  { background:rgba(245,158,11,0.15); border:1px solid rgba(245,158,11,0.35); color:#fcd34d; }

.hero-title {
    font-family:'Outfit',sans-serif; font-size:3rem; font-weight:900;
    line-height:1.1; margin-bottom:14px;
    background: linear-gradient(90deg, #60a5fa 0%, #a78bfa 35%, #f472b6 65%, #fb923c 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-desc { color:#8a96b8; font-size:1rem; line-height:1.7; max-width:680px; margin-bottom:24px; }
.hero-desc strong { color:#c8d0e8; }

.tag-row { display:flex; gap:8px; flex-wrap:wrap; }
.tag-pill {
    display:inline-flex; align-items:center; gap:6px;
    background:#1e2640; border:1px solid rgba(99,115,177,0.3);
    border-radius:10px; padding:7px 14px; font-size:0.78rem;
    color:#a8b4d0; cursor:default; transition:all 0.2s;
}
.tag-pill:hover { border-color:rgba(99,115,177,0.6); color:#c8d0e8; }

/* ── KPI Cards ── */
.kpi-grid { display:grid; grid-template-columns:repeat(5,1fr); gap:14px; margin-bottom:28px; }
.kpi-card {
    border-radius:16px; padding:20px 18px 16px;
    border: 1px solid rgba(99,115,177,0.15);
    position:relative; overflow:hidden;
}
.kpi-card::after {
    content:''; position:absolute; bottom:0; left:0; right:0; height:3px;
    border-radius:0 0 16px 16px;
}
.kpi-blue   { background:linear-gradient(135deg,#1a2f5e,#1e3a6e); }
.kpi-blue::after   { background:linear-gradient(90deg,#3b82f6,#60a5fa); }
.kpi-green  { background:linear-gradient(135deg,#0d3528,#0f4030); }
.kpi-green::after  { background:linear-gradient(90deg,#10b981,#34d399); }
.kpi-amber  { background:linear-gradient(135deg,#3d2800,#4a3200); }
.kpi-amber::after  { background:linear-gradient(90deg,#f59e0b,#fbbf24); }
.kpi-purple { background:linear-gradient(135deg,#2d1b5e,#371f72); }
.kpi-purple::after { background:linear-gradient(90deg,#8b5cf6,#a78bfa); }
.kpi-rose   { background:linear-gradient(135deg,#4c1528,#5c1a30); }
.kpi-rose::after   { background:linear-gradient(90deg,#f43f5e,#fb7185); }

.kpi-icon-row { display:flex; align-items:center; gap:8px; margin-bottom:14px; }
.kpi-icon { font-size:1.1rem; }
.kpi-label { font-size:0.65rem; letter-spacing:1.5px; text-transform:uppercase; font-weight:700; color:#7a8ab0; }
.kpi-value { font-family:'Outfit',sans-serif; font-size:1.9rem; font-weight:800; color:#fff; line-height:1; margin-bottom:4px; }
.kpi-sub { font-size:0.72rem; color:#5a6a90; }

/* ── Section Headers ── */
.section-hdr {
    display:flex; align-items:center; gap:10px; margin:28px 0 14px;
    padding-bottom:10px; border-bottom:1px solid rgba(99,115,177,0.15);
}
.section-hdr-dot { width:8px; height:8px; border-radius:50%; flex-shrink:0; }
.section-hdr-text { font-family:'DM Sans',sans-serif; font-size:0.9rem; font-weight:700; letter-spacing:0.5px; color:#000000 !important; text-transform:uppercase; }
.dot-blue   { background:#3b82f6; box-shadow:0 0 8px #3b82f6; }
.dot-green  { background:#10b981; box-shadow:0 0 8px #10b981; }
.dot-amber  { background:#f59e0b; box-shadow:0 0 8px #f59e0b; }
.dot-purple { background:#8b5cf6; box-shadow:0 0 8px #8b5cf6; }
.dot-rose   { background:#f43f5e; box-shadow:0 0 8px #f43f5e; }
.dot-cyan   { background:#06b6d4; box-shadow:0 0 8px #06b6d4; }

/* ── Chart wrapper ── */
.chart-card {
    background:#131928; border:1px solid rgba(99,115,177,0.15);
    border-radius:16px; padding:4px; margin-bottom:4px;
}

/* ── Tabs ── */
[data-testid="stTabs"] { border-bottom:1px solid rgba(99,115,177,0.15); }
button[data-baseweb="tab"] {
    font-family:'DM Sans',sans-serif !important; font-weight:600 !important;
    font-size:0.82rem !important; letter-spacing:0.3px;
    color:#000000 !important; background:transparent !important;
    border:none !important; padding:10px 18px !important;
}
button[data-baseweb="tab"][aria-selected="true"] { color:#000000 !important; font-weight:800 !important; }

/* ── Streamlit overrides ── */
[data-testid="stMetric"] { display:none; }
div[data-testid="stSelectbox"] > div > div {
    background: #1e2640 !important;
    border-color: rgba(99,115,177,0.3) !important;
    color: #ffffff !important;
}
div[data-testid="stSelectbox"] > div > div > div {
    color: #ffffff !important;
}
div[data-testid="stSelectbox"] label {
    color: #c8d0e8 !important;
}
/* Selectbox dropdown option list */
[data-baseweb="select"] [data-baseweb="menu"] {
    background: #1e2640 !important;
}
[data-baseweb="select"] [data-baseweb="menu"] li {
    color: #ffffff !important;
    background: #1e2640 !important;
}
[data-baseweb="select"] [data-baseweb="menu"] li:hover {
    background: rgba(59,130,246,0.2) !important;
}

/* ── Sidebar: Year Range slider labels & track ── */
[data-testid="stSidebar"] [data-testid="stSlider"] label,
[data-testid="stSidebar"] [data-testid="stSelectSlider"] label {
    color: #e2e8f8 !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
}
/* Slider tick/value text */
[data-testid="stSidebar"] .stSlider [data-testid="stTickBarMin"],
[data-testid="stSidebar"] .stSlider [data-testid="stTickBarMax"],
[data-testid="stSidebar"] [data-testid="stSlider"] p,
[data-testid="stSidebar"] [data-testid="stSelectSlider"] p {
    color: #f0f4ff !important;
    font-size: 0.8rem !important;
    font-weight: 700 !important;
}
/* Slider thumb */
[data-testid="stSidebar"] [data-testid="stThumbValue"] {
    color: #ffffff !important;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
    border-radius: 8px !important;
    padding: 3px 8px !important;
    font-weight: 800 !important;
    font-size: 0.78rem !important;
    box-shadow: 0 2px 8px rgba(59,130,246,0.5) !important;
}
/* Slider track filled */
[data-testid="stSidebar"] [data-testid="stSlider"] > div > div > div > div {
    background: linear-gradient(90deg, #3b82f6, #8b5cf6) !important;
}

/* ── Sidebar: Multiselect chips ── */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] span[data-baseweb="tag"] {
    background: linear-gradient(135deg, #3b82f6, #8b5cf6) !important;
    border: none !important;
    border-radius: 6px !important;
    color: #ffffff !important;
    font-size: 0.78rem !important;
    font-weight: 700 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] span[data-baseweb="tag"] span {
    color: #ffffff !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] span[data-baseweb="tag"] button {
    color: #ffffff !important;
    opacity: 0.8;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="input"] {
    background: #1a2240 !important;
    border: 1px solid rgba(99,115,177,0.35) !important;
    border-radius: 8px !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="input"]:focus-within {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.2) !important;
}

/* ── Sidebar: Skill checkbox labels ── */
[data-testid="stSidebar"] [data-testid="stCheckbox"] label,
[data-testid="stSidebar"] [data-testid="stCheckbox"] span,
[data-testid="stSidebar"] [data-testid="stCheckbox"] p {
    color: #d4e0ff !important;
    font-size: 0.85rem !important;
    font-weight: 600 !important;
}
[data-testid="stSidebar"] [data-testid="stCheckbox"] {
    background: rgba(30,38,64,0.6) !important;
    border: 1px solid rgba(99,115,177,0.2) !important;
    border-radius: 8px !important;
    padding: 6px 10px !important;
    margin-bottom: 4px !important;
    transition: all 0.2s !important;
}
[data-testid="stSidebar"] [data-testid="stCheckbox"]:hover {
    border-color: rgba(59,130,246,0.5) !important;
    background: rgba(59,130,246,0.08) !important;
    box-shadow: 0 0 10px rgba(59,130,246,0.15) !important;
}

/* ── Sidebar salary slider ── */
[data-testid="stSidebar"] [data-testid="stSlider"] {
    padding: 4px 0 !important;
}

/* ── Tab labels colour ── */
button[data-baseweb="tab"] { color: #000000 !important; }
button[data-baseweb="tab"][aria-selected="true"] { color: #000000 !important; font-weight: 700 !important; }

/* ── Section header text ── */
.section-hdr-text { color: #000000 !important; }
</style>
""", unsafe_allow_html=True)

# ── Colour palettes & plot defaults ──────────────────────────────────────────
C6    = ["#3b82f6","#10b981","#f59e0b","#8b5cf6","#f43f5e","#06b6d4"]
C10   = C6 + ["#a78bfa","#34d399","#fbbf24","#fb7185"]
BG    = "#131928"
GRID  = "rgba(99,115,177,0.08)"
FONT  = "#8a96b8"

def plo(fig, h=340):
    fig.update_layout(
        height=h, plot_bgcolor=BG, paper_bgcolor=BG,
        font=dict(family="DM Sans", color=FONT, size=12),
        margin=dict(l=12,r=12,t=28,b=12),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8a96b8",size=11)),
        xaxis=dict(gridcolor=GRID, zeroline=False, linecolor="rgba(99,115,177,0.15)"),
        yaxis=dict(gridcolor=GRID, zeroline=False, linecolor="rgba(99,115,177,0.15)"),
    )
    return fig

def sh(icon, label, dot_cls):
    st.markdown(f'<div class="section-hdr"><div class="section-hdr-dot {dot_cls}"></div>'
                f'<span class="section-hdr-text">{icon} &nbsp;{label}</span></div>', unsafe_allow_html=True)

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_excel(r"AI Job Market Dataset.csv.xlsx")
    for c in ["skills_python","skills_sql","skills_ml","skills_deep_learning","skills_cloud"]:
        df[c] = df[c].astype(bool)
    return df

df = load_data()

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
      <div class="sidebar-logo-icon">📊</div>
      <div>
        <div class="sidebar-logo-text">DSJobScope</div>
        <div class="sidebar-logo-sub">Job Market Analytics</div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="filter-label">⚡ Filters</div>', unsafe_allow_html=True)

    years = sorted(df["job_posting_year"].unique())
    yr_range = st.select_slider("📅 Year Range", options=years, value=(min(years), max(years)))

    st.markdown('<div class="filter-label">💼 Job Titles</div>', unsafe_allow_html=True)
    job_titles = st.multiselect("", sorted(df["job_title"].unique()),
                                default=list(df["job_title"].unique()), label_visibility="collapsed")

    st.markdown('<div class="filter-label">📈 Experience Level</div>', unsafe_allow_html=True)
    exp_lvls = st.multiselect("", sorted(df["experience_level"].unique()),
                               default=list(df["experience_level"].unique()), label_visibility="collapsed")

    st.markdown('<div class="filter-label">🏢 Industry</div>', unsafe_allow_html=True)
    industries = st.multiselect("", sorted(df["company_industry"].unique()),
                                 default=list(df["company_industry"].unique()), label_visibility="collapsed")

    st.markdown('<div class="filter-label">🌍 Country</div>', unsafe_allow_html=True)
    countries = st.multiselect("", sorted(df["country"].unique()),
                                default=list(df["country"].unique()), label_visibility="collapsed")

    st.markdown('<div class="filter-label">🏠 Remote Type</div>', unsafe_allow_html=True)
    rem_types = st.multiselect("", sorted(df["remote_type"].unique()),
                                default=list(df["remote_type"].unique()), label_visibility="collapsed")

    st.markdown('<div class="filter-label">🏗️ Company Size</div>', unsafe_allow_html=True)
    co_sizes = st.multiselect("", sorted(df["company_size"].unique()),
                               default=list(df["company_size"].unique()), label_visibility="collapsed")

    s0, s1 = int(df["salary"].min()), int(df["salary"].max())
    st.markdown('<div class="filter-label">💰 Salary Range (USD)</div>', unsafe_allow_html=True)
    sal_range = st.slider("", s0, s1, (s0, s1), step=1000, label_visibility="collapsed")

    st.markdown('<div class="filter-label">🛠️ Skills</div>', unsafe_allow_html=True)
    fp = st.checkbox("🐍 Python Required")
    fs = st.checkbox("🗄️ SQL Required")
    fm = st.checkbox("🧠 ML Required")
    fd = st.checkbox("🔬 Deep Learning Required")
    fc = st.checkbox("☁️ Cloud Required")

# ── FILTER DATA ───────────────────────────────────────────────────────────────
dff = df[
    df["job_title"].isin(job_titles) &
    df["experience_level"].isin(exp_lvls) &
    df["company_industry"].isin(industries) &
    df["country"].isin(countries) &
    df["remote_type"].isin(rem_types) &
    df["company_size"].isin(co_sizes) &
    df["salary"].between(sal_range[0], sal_range[1]) &
    df["job_posting_year"].between(yr_range[0], yr_range[1])
]
if fp: dff = dff[dff["skills_python"]]
if fs: dff = dff[dff["skills_sql"]]
if fm: dff = dff[dff["skills_ml"]]
if fd: dff = dff[dff["skills_deep_learning"]]
if fc: dff = dff[dff["skills_cloud"]]

yr0, yr1 = yr_range
total = len(dff)
top_country = dff["country"].value_counts().idxmax() if total else "N/A"
remote_pct  = (dff["remote_type"]=="Remote").mean()*100 if total else 0
skill_cols  = ["skills_python","skills_sql","skills_ml","skills_deep_learning","skills_cloud"]
skill_clean = ["Python","SQL","ML","Deep Learning","Cloud"]

# ── HERO CARD ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero-card">
  <div class="hero-badges">
    <span class="hero-badge badge-blue">📊 INTERACTIVE DASHBOARD</span>
    <span class="hero-badge badge-green">✅ {total:,} JOB RECORDS</span>
    <span class="hero-badge badge-gold">📅 {yr0} – {yr1}</span>
  </div>
  <div class="hero-title">AI Job Market Analytics</div>
  <div class="hero-desc">
    Explore <strong>hiring trends</strong>, <strong>in-demand skills</strong>, and
    <strong>salary benchmarks</strong> across the data &amp; AI profession
    — from entry-level analysts to senior AI engineers.
  </div>
  <div class="tag-row">
    <div class="tag-pill">🐍 Python</div>
    <div class="tag-pill">🧠 Machine Learning</div>
    <div class="tag-pill">📊 Statistics</div>
    <div class="tag-pill">☁️ Cloud &amp; MLOps</div>
    <div class="tag-pill">📈 Data Viz</div>
    <div class="tag-pill">🔬 Deep Learning</div>
    <div class="tag-pill">🗄️ SQL &amp; Data Eng.</div>
    <div class="tag-pill">💰 Salary Intel</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="kpi-grid">
  <div class="kpi-card kpi-blue">
    <div class="kpi-icon-row"><span class="kpi-icon">📋</span><span class="kpi-label">Total Postings</span></div>
    <div class="kpi-value">{total:,}</div>
    <div class="kpi-sub">filtered job listings</div>
  </div>
  <div class="kpi-card kpi-green">
    <div class="kpi-icon-row"><span class="kpi-icon">💰</span><span class="kpi-label">Avg Salary</span></div>
    <div class="kpi-value">${dff["salary"].mean():,.0f}</div>
    <div class="kpi-sub">USD per year</div>
  </div>
  <div class="kpi-card kpi-amber">
    <div class="kpi-icon-row"><span class="kpi-icon">🚪</span><span class="kpi-label">Total Openings</span></div>
    <div class="kpi-value">{dff["job_openings"].sum():,}</div>
    <div class="kpi-sub">across all listings</div>
  </div>
  <div class="kpi-card kpi-purple">
    <div class="kpi-icon-row"><span class="kpi-icon">🌐</span><span class="kpi-label">Remote Jobs</span></div>
    <div class="kpi-value">{remote_pct:.1f}%</div>
    <div class="kpi-sub">of filtered listings</div>
  </div>
  <div class="kpi-card kpi-rose">
    <div class="kpi-icon-row"><span class="kpi-icon">🛠️</span><span class="kpi-label">Unique Skills</span></div>
    <div class="kpi-value">{len(skill_cols)}</div>
    <div class="kpi-sub">tracked skill categories</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── TABS ──────────────────────────────────────────────────────────────────────
t1,t2,t3,t4,t5,t6 = st.tabs([
    "🏠  Overview", "💰  Salary", "🌍  Geography",
    "🛠️  Skills", "📅  Trends", "📋  Data"
])

# ════════════════════ TAB 1 — OVERVIEW ═══════════════════════════════════════
with t1:
    c1, c2 = st.columns(2)
    with c1:
        sh("💼", "Job Postings by Role", "dot-blue")
        jt = dff["job_title"].value_counts().reset_index(); jt.columns=["Role","Count"]
        fig = px.bar(jt, x="Count", y="Role", orientation="h", color="Role",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)

    with c2:
        sh("🏠", "Remote Work Distribution", "dot-green")
        rt = dff["remote_type"].value_counts().reset_index(); rt.columns=["Type","Count"]
        fig = px.pie(rt, names="Type", values="Count", hole=0.55,
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(textfont_size=12, pull=[0.04,0,0],
                          marker=dict(line=dict(color="#131928",width=2)))
        st.plotly_chart(plo(fig), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        sh("🏢", "Postings by Industry", "dot-amber")
        ind = dff["company_industry"].value_counts().reset_index(); ind.columns=["Industry","Count"]
        fig = px.bar(ind, x="Industry", y="Count", color="Industry",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)

    with c4:
        sh("🎓", "Experience Level Breakdown", "dot-purple")
        el = dff["experience_level"].value_counts().reset_index(); el.columns=["Level","Count"]
        fig = px.pie(el, names="Level", values="Count", hole=0.55,
                     color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"], template="plotly_dark")
        fig.update_traces(textfont_size=12, marker=dict(line=dict(color="#131928",width=2)))
        st.plotly_chart(plo(fig), use_container_width=True)

    c5, c6 = st.columns(2)
    with c5:
        sh("🏗️", "Company Size Distribution", "dot-cyan")
        cs = dff["company_size"].value_counts().reset_index(); cs.columns=["Size","Count"]
        fig = px.bar(cs, x="Size", y="Count", color="Size",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)

    with c6:
        sh("⚡", "Hiring Urgency", "dot-rose")
        hu = dff["hiring_urgency"].value_counts().reset_index(); hu.columns=["Urgency","Count"]
        fig = px.pie(hu, names="Urgency", values="Count", hole=0.55,
                     color_discrete_sequence=["#10b981","#f59e0b","#f43f5e"], template="plotly_dark")
        fig.update_traces(textfont_size=12, marker=dict(line=dict(color="#131928",width=2)))
        st.plotly_chart(plo(fig), use_container_width=True)

# ════════════════════ TAB 2 — SALARY ═════════════════════════════════════════
with t2:
    # Second row KPIs
    st.markdown(f"""
    <div class="kpi-grid" style="grid-template-columns:repeat(5,1fr)">
      <div class="kpi-card kpi-blue">
        <div class="kpi-icon-row"><span class="kpi-icon">💵</span><span class="kpi-label">Min Salary</span></div>
        <div class="kpi-value" style="font-size:1.4rem">${dff["salary"].min():,}</div>
        <div class="kpi-sub">USD / year</div>
      </div>
      <div class="kpi-card kpi-green">
        <div class="kpi-icon-row"><span class="kpi-icon">💸</span><span class="kpi-label">Max Salary</span></div>
        <div class="kpi-value" style="font-size:1.4rem">${dff["salary"].max():,}</div>
        <div class="kpi-sub">USD / year</div>
      </div>
      <div class="kpi-card kpi-amber">
        <div class="kpi-icon-row"><span class="kpi-icon">📊</span><span class="kpi-label">Median</span></div>
        <div class="kpi-value" style="font-size:1.4rem">${dff["salary"].median():,.0f}</div>
        <div class="kpi-sub">USD / year</div>
      </div>
      <div class="kpi-card kpi-purple">
        <div class="kpi-icon-row"><span class="kpi-icon">📈</span><span class="kpi-label">Average</span></div>
        <div class="kpi-value" style="font-size:1.4rem">${dff["salary"].mean():,.0f}</div>
        <div class="kpi-sub">USD / year</div>
      </div>
      <div class="kpi-card kpi-rose">
        <div class="kpi-icon-row"><span class="kpi-icon">📉</span><span class="kpi-label">Std Dev</span></div>
        <div class="kpi-value" style="font-size:1.4rem">${dff["salary"].std():,.0f}</div>
        <div class="kpi-sub">spread</div>
      </div>
    </div>""", unsafe_allow_html=True)

    c1,c2 = st.columns(2)
    with c1:
        sh("📊", "Salary Distribution", "dot-blue")
        fig = px.histogram(dff, x="salary", nbins=45, template="plotly_dark",
                           color_discrete_sequence=["#3b82f6"])
        fig.update_traces(marker_line_color="rgba(255,255,255,0.05)", marker_line_width=0.5)
        st.plotly_chart(plo(fig), use_container_width=True)
    with c2:
        sh("🎯", "Salary by Experience Level", "dot-green")
        fig = px.box(dff, x="experience_level", y="salary", color="experience_level",
                     color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"], template="plotly_dark")
        fig.update_layout(showlegend=False)
        st.plotly_chart(plo(fig), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sh("💼", "Avg Salary by Job Title", "dot-amber")
        st2 = dff.groupby("job_title")["salary"].mean().sort_values().reset_index()
        fig = px.bar(st2, x="salary", y="job_title", orientation="h",
                     color="salary",
                     color_continuous_scale=[[0,"#3b82f6"],[0.5,"#8b5cf6"],[1,"#f43f5e"]],
                     template="plotly_dark")
        fig.update_coloraxes(showscale=False)
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)
    with c4:
        sh("🏢", "Avg Salary by Industry", "dot-purple")
        si = dff.groupby("company_industry")["salary"].mean().sort_values().reset_index()
        fig = px.bar(si, x="salary", y="company_industry", orientation="h",
                     color="salary",
                     color_continuous_scale=[[0,"#10b981"],[1,"#06b6d4"]],
                     template="plotly_dark")
        fig.update_coloraxes(showscale=False)
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)

    sh("🔬", "Salary vs Years of Experience — Trend Lines by Level", "dot-cyan")
    import numpy as np
    exp_colors = {"Senior": "#3b82f6", "Mid": "#f59e0b", "Entry": "#10b981"}
    fig = go.Figure()
    for level, color in exp_colors.items():
        sub = dff[dff["experience_level"] == level].copy()
        if len(sub) == 0:
            continue
        fig.add_trace(go.Scatter(
            x=sub["years_experience"], y=sub["salary"],
            mode="markers", name=level,
            marker=dict(color=color, size=5, opacity=0.3, line=dict(width=0)),
            hovertemplate=f"<b>{level}</b><br>Exp: %{{x}} yrs<br>Salary: $%{{y:,.0f}}<extra></extra>"
        ))
        if len(sub) > 2:
            import numpy as np
            z = np.polyfit(sub["years_experience"], sub["salary"], 1)
            p = np.poly1d(z)
            x_line = np.linspace(sub["years_experience"].min(), sub["years_experience"].max(), 100)
            fig.add_trace(go.Scatter(
                x=x_line, y=p(x_line),
                mode="lines", name=f"{level} trend",
                line=dict(color=color, width=3),
                showlegend=False
            ))
    fig.update_layout(
        height=420, plot_bgcolor=BG, paper_bgcolor=BG,
        font=dict(family="DM Sans", color=FONT, size=12),
        margin=dict(l=12, r=12, t=28, b=12),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8a96b8", size=12),
                    orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(title="Years of Experience", gridcolor=GRID, zeroline=False,
                   linecolor="rgba(99,115,177,0.15)"),
        yaxis=dict(title="Salary (USD)", gridcolor=GRID, zeroline=False,
                   linecolor="rgba(99,115,177,0.15)", tickprefix="$", tickformat=","),
    )
    st.plotly_chart(fig, use_container_width=True)

    c5,c6 = st.columns(2)
    with c5:
        sh("🎓", "Salary by Education (Violin)", "dot-rose")
        fig = px.violin(dff, x="education_level", y="salary", color="education_level",
                        box=True, color_discrete_sequence=C6, template="plotly_dark")
        fig.update_layout(showlegend=False)
        st.plotly_chart(plo(fig), use_container_width=True)
    with c6:
        sh("🏗️", "Salary by Company Size", "dot-blue")
        fig = px.box(dff, x="company_size", y="salary", color="company_size",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_layout(showlegend=False)
        st.plotly_chart(plo(fig), use_container_width=True)

# ════════════════════ TAB 3 — GEOGRAPHY ══════════════════════════════════════
with t3:
    c1,c2 = st.columns(2)
    with c1:
        sh("🌍", "Job Postings by Country", "dot-blue")
        cc = dff["country"].value_counts().reset_index(); cc.columns=["Country","Count"]
        fig = px.bar(cc, x="Country", y="Count", color="Country",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)
    with c2:
        sh("💰", "Average Salary by Country", "dot-green")
        sc = dff.groupby("country")["salary"].mean().sort_values(ascending=False).reset_index()
        fig = px.bar(sc, x="country", y="salary", color="salary",
                     color_continuous_scale=[[0,"#3b82f6"],[0.5,"#8b5cf6"],[1,"#f43f5e"]],
                     template="plotly_dark")
        fig.update_coloraxes(showscale=False)
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(plo(fig), use_container_width=True)

    sh("💼", "Job Title Distribution by Country", "dot-amber")
    ct = dff.groupby(["country","job_title"]).size().reset_index(name="count")
    fig = px.bar(ct, x="country", y="count", color="job_title", barmode="stack",
                 color_discrete_sequence=C6, template="plotly_dark")
    st.plotly_chart(plo(fig, 380), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sh("🏠", "Remote Work by Country", "dot-purple")
        cr = dff.groupby(["country","remote_type"]).size().reset_index(name="count")
        fig = px.bar(cr, x="country", y="count", color="remote_type", barmode="group",
                     color_discrete_sequence=["#3b82f6","#10b981","#f43f5e"],
                     template="plotly_dark")
        st.plotly_chart(plo(fig), use_container_width=True)
    with c4:
        sh("🏢", "Industry Mix by Country", "dot-cyan")
        ci = dff.groupby(["country","company_industry"]).size().reset_index(name="count")
        fig = px.bar(ci, x="country", y="count", color="company_industry", barmode="stack",
                     color_discrete_sequence=C6, template="plotly_dark")
        st.plotly_chart(plo(fig), use_container_width=True)

    sh("📈", "Experience Level by Country", "dot-rose")
    ce = dff.groupby(["country","experience_level"]).size().reset_index(name="count")
    fig = px.bar(ce, x="country", y="count", color="experience_level", barmode="group",
                 color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"], template="plotly_dark")
    st.plotly_chart(plo(fig, 340), use_container_width=True)

# ════════════════════ TAB 4 — SKILLS ═════════════════════════════════════════
with t4:
    pct = (dff[skill_cols].mean()*100).values
    skill_icons = ["🐍","🗄️","🧠","🔬","☁️"]
    kpi_cls = ["kpi-blue","kpi-green","kpi-amber","kpi-purple","kpi-rose"]

    cards_html = '<div class="kpi-grid">'
    for ic, sc2, lb, p in zip(skill_icons, kpi_cls, skill_clean, pct):
        cards_html += f'<div class="kpi-card {sc2}"><div class="kpi-icon-row"><span class="kpi-icon">{ic}</span><span class="kpi-label">{lb} Demand</span></div><div class="kpi-value">{p:.1f}%</div><div class="kpi-sub">of filtered jobs</div></div>'
    cards_html += '</div>'
    st.markdown(cards_html, unsafe_allow_html=True)

    c1,c2 = st.columns(2)
    with c1:
        sh("🛠️", "Overall Skill Demand (%)", "dot-blue")
        sdf = pd.DataFrame({"Skill":[f"{i} {n}" for i,n in zip(skill_icons,skill_clean)],"Demand (%)":pct})
        fig = px.bar(sdf.sort_values("Demand (%)"), x="Demand (%)", y="Skill",
                     orientation="h", color="Skill", color_discrete_sequence=C6,
                     template="plotly_dark", text_auto=".1f")
        fig.update_traces(marker_line_width=0, textfont_size=11)
        st.plotly_chart(plo(fig), use_container_width=True)
    with c2:
        sh("🎯", "Skills Radar — by Job Title", "dot-green")
        sel = st.selectbox("Select Job Title", sorted(dff["job_title"].unique()), key="radar")
        sub = dff[dff["job_title"]==sel][skill_cols].mean().values*100
        fig = go.Figure(go.Scatterpolar(
            r=list(sub)+[sub[0]], theta=skill_clean+[skill_clean[0]],
            fill="toself", line=dict(color="#3b82f6",width=2),
            fillcolor="rgba(59,130,246,0.15)",
            marker=dict(size=6, color="#60a5fa", line=dict(color="#131928",width=1))
        ))
        fig.update_layout(height=340,
            polar=dict(bgcolor=BG,
                radialaxis=dict(visible=True,range=[0,100],
                    gridcolor="rgba(99,115,177,0.15)",tickfont=dict(color="#6b7fad",size=9)),
                angularaxis=dict(gridcolor="rgba(99,115,177,0.15)",
                    tickfont=dict(color="#8a96b8",size=11))),
            paper_bgcolor=BG, font=dict(family="DM Sans",color=FONT),
            margin=dict(l=20,r=20,t=30,b=20))
        st.plotly_chart(fig, use_container_width=True)

    sh("🏢", "Skill Demand by Industry", "dot-amber")
    sbi = dff.groupby("company_industry")[skill_cols].mean()*100
    sbi.columns = skill_clean
    sbi = sbi.reset_index().melt(id_vars="company_industry",var_name="Skill",value_name="Demand (%)")
    fig = px.bar(sbi, x="company_industry", y="Demand (%)", color="Skill", barmode="group",
                 color_discrete_sequence=C6, template="plotly_dark")
    st.plotly_chart(plo(fig, 380), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sh("💰", "Salary Impact of Each Skill", "dot-purple")
        rows=[]
        for c,l in zip(skill_cols,skill_clean):
            rows.append({"Skill":l,"Condition":"With","Avg Salary":dff[dff[c]==True]["salary"].mean()})
            rows.append({"Skill":l,"Condition":"Without","Avg Salary":dff[dff[c]==False]["salary"].mean()})
        fig = px.bar(pd.DataFrame(rows), x="Skill", y="Avg Salary", color="Condition", barmode="group",
                     color_discrete_sequence=["#3b82f6","#f43f5e"], template="plotly_dark")
        st.plotly_chart(plo(fig), use_container_width=True)
    with c4:
        sh("🌍", "Skills by Country — Heatmap", "dot-cyan")
        sbc = dff.groupby("country")[skill_cols].mean()*100
        sbc.columns = skill_clean
        fig = px.imshow(sbc, color_continuous_scale=[[0,"#131928"],[0.5,"#3b82f6"],[1,"#06b6d4"]],
                        template="plotly_dark", text_auto=".0f", aspect="auto")
        fig.update_coloraxes(showscale=False)
        st.plotly_chart(plo(fig), use_container_width=True)

    sh("🎓", "Skills by Experience Level", "dot-rose")
    sbl = dff.groupby("experience_level")[skill_cols].mean()*100
    sbl.columns = skill_clean
    sbl = sbl.reset_index().melt(id_vars="experience_level",var_name="Skill",value_name="Demand (%)")
    fig = px.bar(sbl, x="experience_level", y="Demand (%)", color="Skill", barmode="group",
                 color_discrete_sequence=C6, template="plotly_dark")
    st.plotly_chart(plo(fig,360), use_container_width=True)

# ════════════════════ TAB 5 — TRENDS ═════════════════════════════════════════
with t5:
    sh("📅", "Job Postings Over Time", "dot-blue")
    trend = dff.groupby(["job_posting_year","job_posting_month"]).size().reset_index(name="count")
    trend["date"] = pd.to_datetime(dict(year=trend["job_posting_year"],month=trend["job_posting_month"],day=1))
    trend = trend.sort_values("date")
    fig = px.area(trend, x="date", y="count", template="plotly_dark",
                  color_discrete_sequence=["#3b82f6"])
    fig.update_traces(fillcolor="rgba(59,130,246,0.12)", line_width=2)
    st.plotly_chart(plo(fig,300), use_container_width=True)

    c1,c2 = st.columns(2)
    with c1:
        sh("💼", "Postings by Year & Job Title", "dot-green")
        ty = dff.groupby(["job_posting_year","job_title"]).size().reset_index(name="count")
        fig = px.bar(ty, x="job_posting_year", y="count", color="job_title", barmode="stack",
                     color_discrete_sequence=C6, template="plotly_dark")
        st.plotly_chart(plo(fig), use_container_width=True)
    with c2:
        sh("📈", "Average Salary Trend by Year", "dot-amber")
        sty = dff.groupby("job_posting_year")["salary"].mean().reset_index()
        fig = px.line(sty, x="job_posting_year", y="salary", markers=True,
                      template="plotly_dark", color_discrete_sequence=["#10b981"])
        fig.update_traces(line_width=3, marker_size=9,
                          marker=dict(color="#10b981",line=dict(color="#131928",width=2)))
        st.plotly_chart(plo(fig), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sh("🌍", "Country Hiring Trends", "dot-purple")
        cty = dff.groupby(["job_posting_year","country"]).size().reset_index(name="count")
        fig = px.line(cty, x="job_posting_year", y="count", color="country", markers=True,
                      color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(line_width=2, marker_size=7)
        st.plotly_chart(plo(fig), use_container_width=True)
    with c4:
        sh("🏠", "Remote Type Trend by Year", "dot-cyan")
        rty = dff.groupby(["job_posting_year","remote_type"]).size().reset_index(name="count")
        fig = px.bar(rty, x="job_posting_year", y="count", color="remote_type", barmode="group",
                     color_discrete_sequence=["#3b82f6","#10b981","#f43f5e"], template="plotly_dark")
        st.plotly_chart(plo(fig), use_container_width=True)

    sh("🔬", "Skill Adoption Over Years — Heatmap", "dot-rose")
    sky = dff.groupby("job_posting_year")[skill_cols].mean()*100
    sky.columns = skill_clean
    fig = px.imshow(sky.T, color_continuous_scale=[[0,"#131928"],[0.5,"#8b5cf6"],[1,"#f43f5e"]],
                    template="plotly_dark", text_auto=".0f", aspect="auto",
                    labels=dict(x="Year",y="Skill",color="Demand (%)"))
    fig.update_coloraxes(showscale=True)
    st.plotly_chart(plo(fig,300), use_container_width=True)

# ════════════════════ TAB 6 — DATA EXPLORER ══════════════════════════════════
with t6:
    sh("📋", "Raw Data Explorer", "dot-blue")
    c1,c2,c3 = st.columns([2,1.5,1])
    with c1:
        sort_col = st.selectbox("Sort by column", dff.columns.tolist(),
                                index=list(dff.columns).index("salary"))
    with c2:
        sort_asc = st.radio("Order",["⬇️ Descending","⬆️ Ascending"],horizontal=True)=="⬆️ Ascending"
    with c3:
        show_n = st.slider("Rows", 10, 500, 50, step=10)

    display_df = dff.sort_values(sort_col, ascending=sort_asc).head(show_n).reset_index(drop=True)
    st.dataframe(display_df, use_container_width=True, height=440)

    sh("📊", "Summary Statistics", "dot-green")
    st.dataframe(dff.describe().round(2), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1,c2,c3 = st.columns([2,1,1])
    with c1:
        csv = dff.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Export Filtered Data (CSV)", data=csv,
                           file_name="ai_jobs_filtered.csv", mime="text/csv",
                           use_container_width=True)
    with c2:
        st.markdown(f"""<div class="kpi-card kpi-green" style="padding:14px">
          <div class="kpi-icon-row"><span class="kpi-icon">✅</span><span class="kpi-label">Records</span></div>
          <div class="kpi-value" style="font-size:1.4rem">{len(dff):,}</div></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class="kpi-card kpi-purple" style="padding:14px">
          <div class="kpi-icon-row"><span class="kpi-icon">📐</span><span class="kpi-label">Columns</span></div>
          <div class="kpi-value" style="font-size:1.4rem">{len(dff.columns)}</div></div>""", unsafe_allow_html=True)
