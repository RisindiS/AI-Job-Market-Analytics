import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="DSJobScope — AI Job Market",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&family=DM+Mono:wght@400;500&family=Outfit:wght@700;800;900&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif !important; }
.main { background-color: #0d1117 !important; }
.block-container { padding: 1.2rem 2rem 3rem !important; max-width: 100% !important; }
section[data-testid="stSidebar"] > div { background: #13192b !important; }
section[data-testid="stSidebar"] { border-right: 1px solid rgba(255,255,255,0.06) !important; }

/* ── Sidebar branding ── */
.sb-brand {
    display: flex; align-items: center; gap: 10px;
    padding-bottom: 18px; border-bottom: 1px solid rgba(255,255,255,0.07);
    margin-bottom: 6px;
}
.sb-icon {
    width: 38px; height: 38px; border-radius: 10px;
    background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
    display: flex; align-items: center; justify-content: center;
    font-size: 19px; flex-shrink: 0; box-shadow: 0 4px 14px rgba(59,130,246,0.35);
}
.sb-name { font-family: 'Outfit', sans-serif; font-size: 1.05rem; font-weight: 800; color: #fff; line-height: 1.1; }
.sb-sub  { font-size: 0.58rem; letter-spacing: 2px; color: #4a5580; text-transform: uppercase; }
.sb-flabel {
    font-size: 0.65rem; letter-spacing: 1.8px; text-transform: uppercase;
    font-weight: 700; color: #4a5580; margin: 18px 0 5px;
}
.sb-foot { font-size: 0.72rem; color: #3a4460; margin-top: 22px; line-height: 1.8; }

/* ── Hero Card ── */
.hero-wrap {
    background: linear-gradient(140deg, #161e35 0%, #1b2540 55%, #141c32 100%);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 22px; padding: 38px 44px 34px;
    margin-bottom: 22px; position: relative; overflow: hidden;
}
.hero-wrap::after {
    content: ''; position: absolute; top: -120px; right: -120px;
    width: 380px; height: 380px; border-radius: 50%;
    background: radial-gradient(circle, rgba(59,130,246,0.07) 0%, transparent 65%);
    pointer-events: none;
}
.badge-row { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 22px; }
.hbadge {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 5px 14px; border-radius: 999px;
    font-size: 0.68rem; font-weight: 700; letter-spacing: 0.6px;
    text-transform: uppercase;
}
.hb-blue   { background: rgba(59,130,246,0.14); border: 1px solid rgba(59,130,246,0.32); color: #93c5fd; }
.hb-green  { background: rgba(16,185,129,0.14); border: 1px solid rgba(16,185,129,0.32); color: #6ee7b7; }
.hb-amber  { background: rgba(245,158,11,0.14); border: 1px solid rgba(245,158,11,0.32); color: #fcd34d; }

/* ── Hero title — word-by-word colour (matching screenshot) ── */
.hero-title {
    font-family: 'Outfit', sans-serif; font-size: 3.1rem; font-weight: 900;
    line-height: 1.08; margin-bottom: 16px; letter-spacing: -0.5px;
}
.w1 { color: #3b82f6; }   /* Data   – blue   */
.w2 { color: #a78bfa; }   /* Science – purple */
.w3 { color: #34d399; }   /* Job    – green  */
.w4 { color: #f59e0b; }   /* Market – amber  */

.hero-desc { color: #7a8baa; font-size: 0.97rem; line-height: 1.75; max-width: 680px; margin-bottom: 26px; }
.hero-desc strong { color: #c0cce8; font-weight: 600; }

/* ── Tag pills ── */
.pill-row { display: flex; gap: 9px; flex-wrap: wrap; }
.pill {
    display: inline-flex; align-items: center; gap: 7px;
    background: #1a2240; border: 1px solid rgba(255,255,255,0.08);
    border-radius: 11px; padding: 7px 15px;
    font-size: 0.77rem; font-weight: 500; color: #8a98c0;
    transition: all 0.18s ease; cursor: default;
}
.pill:hover { border-color: rgba(99,130,220,0.45); color: #c0cce8; background: #1e2a50; }

/* ── Floating emoji sidebar icons (right of hero) ── */
.hero-float {
    position: absolute; right: 24px; top: 50%; transform: translateY(-50%);
    display: flex; flex-direction: column; gap: 18px; z-index: 2;
}
.float-btn {
    width: 44px; height: 44px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 22px; cursor: pointer;
    backdrop-filter: blur(6px);
}
.fb1 { background: rgba(30,40,70,0.85); border: 1px solid rgba(255,255,255,0.1); }
.fb2 { background: rgba(59,130,246,0.18); border: 1px solid rgba(59,130,246,0.3); }
.fb3 { background: rgba(236,72,153,0.18); border: 1px solid rgba(236,72,153,0.3); }

/* ── KPI Cards ── */
.kpi-row { display: grid; grid-template-columns: repeat(5,1fr); gap: 14px; margin-bottom: 26px; }
.kpi {
    border-radius: 18px; padding: 22px 20px 18px;
    border: 1px solid rgba(255,255,255,0.06);
    position: relative; overflow: hidden;
}
.kpi::after {
    content: ''; position: absolute; bottom: 0; left: 0; right: 0; height: 3px;
}
.kpi-b  { background: linear-gradient(135deg, #1b3166, #1d3b7a); }
.kpi-b::after  { background: linear-gradient(90deg,#3b82f6,#60a5fa); }
.kpi-g  { background: linear-gradient(135deg, #0d3528, #0e4035); }
.kpi-g::after  { background: linear-gradient(90deg,#10b981,#34d399); }
.kpi-a  { background: linear-gradient(135deg, #3e2a00, #4c3300); }
.kpi-a::after  { background: linear-gradient(90deg,#f59e0b,#fbbf24); }
.kpi-p  { background: linear-gradient(135deg, #2d1b60, #361f75); }
.kpi-p::after  { background: linear-gradient(90deg,#8b5cf6,#a78bfa); }
.kpi-r  { background: linear-gradient(135deg, #4a1525, #5c1a2e); }
.kpi-r::after  { background: linear-gradient(90deg,#f43f5e,#fb7185); }

.kpi-top { display: flex; align-items: center; gap: 7px; margin-bottom: 16px; }
.kpi-ico { font-size: 1rem; }
.kpi-lbl { font-size: 0.6rem; letter-spacing: 1.8px; text-transform: uppercase; font-weight: 700; color: #5a6a90; }
.kpi-val { font-family: 'Outfit', sans-serif; font-size: 2rem; font-weight: 900; color: #fff; line-height: 1; margin-bottom: 5px; }
.kpi-sub { font-size: 0.68rem; color: #3d4e70; }

/* ── Section headings ── */
.sec {
    display: flex; align-items: center; gap: 11px;
    margin: 30px 0 14px; padding-bottom: 11px;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
.sec-dot { width: 9px; height: 9px; border-radius: 50%; flex-shrink: 0; }
.sec-lbl { font-size: 0.78rem; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; color: #b0bcd8; }
.sec-emoji { font-size: 1.1rem; }
.sd-b { background:#3b82f6; box-shadow:0 0 9px #3b82f6aa; }
.sd-g { background:#10b981; box-shadow:0 0 9px #10b981aa; }
.sd-a { background:#f59e0b; box-shadow:0 0 9px #f59e0baa; }
.sd-p { background:#8b5cf6; box-shadow:0 0 9px #8b5cf6aa; }
.sd-r { background:#f43f5e; box-shadow:0 0 9px #f43f5eaa; }
.sd-c { background:#06b6d4; box-shadow:0 0 9px #06b6d4aa; }

/* ── Popup toast notification ── */
@keyframes popIn {
    0%   { opacity:0; transform:scale(0.6) translateY(20px); }
    70%  { transform:scale(1.08) translateY(-4px); }
    100% { opacity:1; transform:scale(1) translateY(0); }
}
@keyframes popOut {
    0%   { opacity:1; transform:scale(1); }
    100% { opacity:0; transform:scale(0.7) translateY(-20px); }
}
.popup-container {
    position: fixed; top: 80px; right: 28px; z-index: 9999;
    display: flex; flex-direction: column; gap: 12px; pointer-events: none;
}
.popup-toast {
    display: flex; align-items: center; gap: 12px;
    background: linear-gradient(135deg, #1a2240 0%, #1e2a50 100%);
    border: 1px solid rgba(99,130,220,0.3); border-radius: 14px;
    padding: 12px 18px; min-width: 240px; max-width: 300px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.5);
    animation: popIn 0.45s cubic-bezier(0.34,1.56,0.64,1) forwards;
    pointer-events: auto;
}
.pt-icon { font-size: 1.8rem; flex-shrink: 0; }
.pt-title { font-size: 0.78rem; font-weight: 700; color: #c0cce8; }
.pt-sub   { font-size: 0.68rem; color: #5a6a90; }

/* ── Tabs ── */
button[data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important; font-size: 0.82rem !important;
    color: #4a5a80 !important; background: transparent !important;
    border: none !important; padding: 10px 20px !important; letter-spacing: 0.3px;
}
button[data-baseweb="tab"][aria-selected="true"] { color: #fff !important; }
[data-testid="stTabs"] { border-bottom: 1px solid rgba(255,255,255,0.06); }

/* Streamlit widget theming */
div[data-testid="stSelectbox"] > div > div,
div[data-testid="stMultiSelect"] > div > div { background: #1a2240 !important; border-color: rgba(99,130,220,0.25) !important; }
</style>

<!-- Popup toasts shown on load -->
<div class="popup-container" id="toasts">
  <div class="popup-toast" style="animation-delay:0.2s">
    <div class="pt-icon">📊</div>
    <div><div class="pt-title">Dashboard Loaded!</div><div class="pt-sub">10,345 AI job records ready</div></div>
  </div>
  <div class="popup-toast" style="animation-delay:0.55s">
    <div class="pt-icon">🧠</div>
    <div><div class="pt-title">5 Skills Tracked</div><div class="pt-sub">Python, SQL, ML, DL & Cloud</div></div>
  </div>
  <div class="popup-toast" style="animation-delay:0.9s">
    <div class="pt-icon">🌍</div>
    <div><div class="pt-title">7 Countries</div><div class="pt-sub">Global AI hiring data</div></div>
  </div>
</div>
<script>
  setTimeout(() => {
    const t = document.getElementById('toasts');
    if(t){ t.style.transition='opacity 0.5s'; t.style.opacity='0';
      setTimeout(()=>{ if(t) t.style.display='none'; }, 600); }
  }, 4500);
</script>
""", unsafe_allow_html=True)

# ── Colour palette & plot helper ─────────────────────────────────────────────
C6  = ["#3b82f6","#10b981","#f59e0b","#8b5cf6","#f43f5e","#06b6d4"]
BG  = "#131928"
GR  = "rgba(255,255,255,0.05)"
FT  = "#7a8baa"

def pl(fig, h=340):
    fig.update_layout(
        height=h, plot_bgcolor=BG, paper_bgcolor=BG,
        font=dict(family="DM Sans", color=FT, size=12),
        margin=dict(l=12,r=12,t=28,b=12),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8a98c0",size=11)),
    )
    fig.update_xaxes(gridcolor=GR, zeroline=False, linecolor="rgba(255,255,255,0.05)")
    fig.update_yaxes(gridcolor=GR, zeroline=False, linecolor="rgba(255,255,255,0.05)")
    return fig

def sec(emoji, label, dot):
    st.markdown(
        f'<div class="sec"><div class="sec-dot {dot}"></div>'
        f'<span class="sec-emoji">{emoji}</span>'
        f'<span class="sec-lbl">{label}</span></div>',
        unsafe_allow_html=True
    )

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load():
    df = pd.read_excel(r"AI Job Market Dataset.csv.xlsx")
    for c in ["skills_python","skills_sql","skills_ml","skills_deep_learning","skills_cloud"]:
        df[c] = df[c].astype(bool)
    return df

df = load()
SK_COLS  = ["skills_python","skills_sql","skills_ml","skills_deep_learning","skills_cloud"]
SK_NAMES = ["Python","SQL","ML","Deep Learning","Cloud"]
SK_ICONS = ["🐍","🗄️","🧠","🔬","☁️"]

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-brand">
      <div class="sb-icon">📊</div>
      <div>
        <div class="sb-name">DSJobScope</div>
        <div class="sb-sub">Job Market Analytics</div>
      </div>
    </div>""", unsafe_allow_html=True)

    years = sorted(df["job_posting_year"].unique())
    st.markdown('<div class="sb-flabel">📅 Year Range</div>', unsafe_allow_html=True)
    yr = st.select_slider("", options=years, value=(min(years), max(years)), label_visibility="collapsed")

    st.markdown('<div class="sb-flabel">💼 Job Titles</div>', unsafe_allow_html=True)
    jt_sel = st.multiselect("", sorted(df["job_title"].unique()),
                             default=list(df["job_title"].unique()), label_visibility="collapsed")

    st.markdown('<div class="sb-flabel">📈 Experience Level</div>', unsafe_allow_html=True)
    exp_sel = st.multiselect("", sorted(df["experience_level"].unique()),
                              default=list(df["experience_level"].unique()), label_visibility="collapsed")

    st.markdown('<div class="sb-flabel">🏢 Industry</div>', unsafe_allow_html=True)
    ind_sel = st.multiselect("", sorted(df["company_industry"].unique()),
                              default=list(df["company_industry"].unique()), label_visibility="collapsed")

    st.markdown('<div class="sb-flabel">🌍 Country</div>', unsafe_allow_html=True)
    cty_sel = st.multiselect("", sorted(df["country"].unique()),
                              default=list(df["country"].unique()), label_visibility="collapsed")

    st.markdown('<div class="sb-flabel">🏠 Remote Option</div>', unsafe_allow_html=True)
    rem_sel = st.multiselect("", sorted(df["remote_type"].unique()),
                              default=list(df["remote_type"].unique()), label_visibility="collapsed")

    st.markdown('<div class="sb-flabel">🏗️ Company Size</div>', unsafe_allow_html=True)
    sz_sel = st.multiselect("", sorted(df["company_size"].unique()),
                             default=list(df["company_size"].unique()), label_visibility="collapsed")

    s0, s1 = int(df["salary"].min()), int(df["salary"].max())
    st.markdown('<div class="sb-flabel">💰 Salary Range (USD)</div>', unsafe_allow_html=True)
    sal = st.slider("", s0, s1, (s0, s1), step=1000, label_visibility="collapsed",
                    format="$%d")

    st.markdown('<div class="sb-flabel">🛠️ Required Skills</div>', unsafe_allow_html=True)
    fp = st.checkbox("🐍 Python")
    fs = st.checkbox("🗄️ SQL")
    fm = st.checkbox("🧠 Machine Learning")
    fd = st.checkbox("🔬 Deep Learning")
    fc = st.checkbox("☁️ Cloud")

    st.markdown(f'<div class="sb-foot">Dataset: {len(df):,} job postings<br>'
                f'{min(years)} – {max(years)} &nbsp;|&nbsp; {df["job_title"].nunique()} roles</div>',
                unsafe_allow_html=True)

# ── Filter ────────────────────────────────────────────────────────────────────
dff = df[
    df["job_title"].isin(jt_sel) &
    df["experience_level"].isin(exp_sel) &
    df["company_industry"].isin(ind_sel) &
    df["country"].isin(cty_sel) &
    df["remote_type"].isin(rem_sel) &
    df["company_size"].isin(sz_sel) &
    df["salary"].between(sal[0], sal[1]) &
    df["job_posting_year"].between(yr[0], yr[1])
]
if fp: dff = dff[dff["skills_python"]]
if fs: dff = dff[dff["skills_sql"]]
if fm: dff = dff[dff["skills_ml"]]
if fd: dff = dff[dff["skills_deep_learning"]]
if fc: dff = dff[dff["skills_cloud"]]

n = len(dff)
rem_pct = (dff["remote_type"]=="Remote").mean()*100 if n else 0
top_cty = dff["country"].value_counts().idxmax() if n else "N/A"

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero-wrap">
  <!-- Floating icons (right side, matching screenshot) -->
  <div class="hero-float">
    <div class="float-btn fb1" title="Analytics">😎</div>
    <div class="float-btn fb2" title="Charts">📊</div>
    <div class="float-btn fb3" title="AI Brain">🧠</div>
  </div>

  <div class="badge-row">
    <span class="hbadge hb-blue">📊 &nbsp;Interactive Dashboard</span>
    <span class="hbadge hb-green">✅ &nbsp;{n:,} Job Records</span>
    <span class="hbadge hb-amber">📅 &nbsp;{yr[0]} – {yr[1]}</span>
  </div>

  <div class="hero-title">
    <span class="w1">Data</span>&nbsp;
    <span class="w2">Science</span>&nbsp;
    <span class="w3">Job</span>&nbsp;
    <span class="w4">Market</span>
  </div>

  <div class="hero-desc">
    Explore <strong>hiring trends</strong>, <strong>in-demand skills</strong>, and
    <strong>salary benchmarks</strong> across the data profession
    — from entry-level analysts to AI engineers.
  </div>

  <div class="pill-row">
    <div class="pill">🐍&nbsp; Python</div>
    <div class="pill">🧠&nbsp; Machine Learning</div>
    <div class="pill">📊&nbsp; Statistics</div>
    <div class="pill">☁️&nbsp; Cloud &amp; MLOps</div>
    <div class="pill">📈&nbsp; Data Viz</div>
    <div class="pill">🔬&nbsp; NLP &amp; CV</div>
    <div class="pill">🗄️&nbsp; SQL &amp; Spark</div>
    <div class="pill">💰&nbsp; Salary Intel</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── KPI ROW ───────────────────────────────────────────────────────────────────
avg_sal = dff["salary"].mean() if n else 0
tot_op  = dff["job_openings"].sum() if n else 0
st.markdown(f"""
<div class="kpi-row">
  <div class="kpi kpi-b">
    <div class="kpi-top"><span class="kpi-ico">📋</span><span class="kpi-lbl">Total Postings</span></div>
    <div class="kpi-val">{n:,}</div>
    <div class="kpi-sub">filtered job listings</div>
  </div>
  <div class="kpi kpi-g">
    <div class="kpi-top"><span class="kpi-ico">💰</span><span class="kpi-lbl">Avg Salary</span></div>
    <div class="kpi-val">${avg_sal:,.0f}</div>
    <div class="kpi-sub">USD per year</div>
  </div>
  <div class="kpi kpi-a">
    <div class="kpi-top"><span class="kpi-ico">🚪</span><span class="kpi-lbl">Total Openings</span></div>
    <div class="kpi-val">{tot_op:,}</div>
    <div class="kpi-sub">across all listings</div>
  </div>
  <div class="kpi kpi-p">
    <div class="kpi-top"><span class="kpi-ico">🌐</span><span class="kpi-lbl">Remote Jobs</span></div>
    <div class="kpi-val">{rem_pct:.1f}%</div>
    <div class="kpi-sub">of filtered listings</div>
  </div>
  <div class="kpi kpi-r">
    <div class="kpi-top"><span class="kpi-ico">🛠️</span><span class="kpi-lbl">Unique Skills</span></div>
    <div class="kpi-val">{len(SK_COLS)}</div>
    <div class="kpi-sub">tracked categories</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── TABS ──────────────────────────────────────────────────────────────────────
T1,T2,T3,T4,T5,T6 = st.tabs([
    "🏠  Overview", "💰  Salary", "🌍  Geography",
    "🛠️  Skills", "📅  Trends", "📋  Data Explorer"
])

# ══════════════════════ TAB 1 – OVERVIEW ══════════════════════════════════════
with T1:
    # Popup-style metric highlights at top of tab
    c0a, c0b, c0c, c0d = st.columns(4)
    def mini_kpi(col, cls, icon, val, lbl):
        col.markdown(f"""
        <div class="kpi {cls}" style="padding:16px 16px 12px; border-radius:14px;">
          <div class="kpi-top"><span class="kpi-ico">{icon}</span><span class="kpi-lbl">{lbl}</span></div>
          <div class="kpi-val" style="font-size:1.5rem">{val}</div>
        </div>""", unsafe_allow_html=True)

    mini_kpi(c0a, "kpi-b", "💼", df["job_title"].nunique(), "Job Roles")
    mini_kpi(c0b, "kpi-g", "🌍", df["country"].nunique(), "Countries")
    mini_kpi(c0c, "kpi-a", "🏢", df["company_industry"].nunique(), "Industries")
    mini_kpi(c0d, "kpi-p", "📅", f'{df["job_posting_year"].min()}–{df["job_posting_year"].max()}', "Year Span")

    c1,c2 = st.columns(2)
    with c1:
        sec("💼","Job Postings by Role","sd-b")
        jt = dff["job_title"].value_counts().reset_index(); jt.columns=["Role","Count"]
        fig = px.bar(jt, x="Count", y="Role", orientation="h", color="Role",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c2:
        sec("🏠","Remote Work Distribution","sd-g")
        rt = dff["remote_type"].value_counts().reset_index(); rt.columns=["Type","Count"]
        fig = px.pie(rt, names="Type", values="Count", hole=0.54,
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(textfont_size=12, pull=[0.04,0,0],
                          marker=dict(line=dict(color="#0d1117",width=2)))
        st.plotly_chart(pl(fig), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sec("🏢","Postings by Industry","sd-a")
        ind = dff["company_industry"].value_counts().reset_index(); ind.columns=["Industry","Count"]
        fig = px.bar(ind, x="Industry", y="Count", color="Industry",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c4:
        sec("🎓","Experience Level Breakdown","sd-p")
        el = dff["experience_level"].value_counts().reset_index(); el.columns=["Level","Count"]
        fig = px.pie(el, names="Level", values="Count", hole=0.54,
                     color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"], template="plotly_dark")
        fig.update_traces(textfont_size=12, marker=dict(line=dict(color="#0d1117",width=2)))
        st.plotly_chart(pl(fig), use_container_width=True)

    c5,c6 = st.columns(2)
    with c5:
        sec("🏗️","Company Size Distribution","sd-c")
        cs = dff["company_size"].value_counts().reset_index(); cs.columns=["Size","Count"]
        fig = px.bar(cs, x="Size", y="Count", color="Size",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c6:
        sec("⚡","Hiring Urgency","sd-r")
        hu = dff["hiring_urgency"].value_counts().reset_index(); hu.columns=["Urgency","Count"]
        fig = px.pie(hu, names="Urgency", values="Count", hole=0.54,
                     color_discrete_sequence=["#10b981","#f59e0b","#f43f5e"], template="plotly_dark")
        fig.update_traces(textfont_size=12, marker=dict(line=dict(color="#0d1117",width=2)))
        st.plotly_chart(pl(fig), use_container_width=True)

# ══════════════════════ TAB 2 – SALARY ════════════════════════════════════════
with T2:
    st.markdown(f"""
    <div class="kpi-row">
      <div class="kpi kpi-b"><div class="kpi-top"><span class="kpi-ico">💵</span><span class="kpi-lbl">Min Salary</span></div>
        <div class="kpi-val" style="font-size:1.5rem">${dff["salary"].min():,}</div><div class="kpi-sub">USD / year</div></div>
      <div class="kpi kpi-g"><div class="kpi-top"><span class="kpi-ico">💸</span><span class="kpi-lbl">Max Salary</span></div>
        <div class="kpi-val" style="font-size:1.5rem">${dff["salary"].max():,}</div><div class="kpi-sub">USD / year</div></div>
      <div class="kpi kpi-a"><div class="kpi-top"><span class="kpi-ico">📊</span><span class="kpi-lbl">Median</span></div>
        <div class="kpi-val" style="font-size:1.5rem">${dff["salary"].median():,.0f}</div><div class="kpi-sub">USD / year</div></div>
      <div class="kpi kpi-p"><div class="kpi-top"><span class="kpi-ico">📈</span><span class="kpi-lbl">Average</span></div>
        <div class="kpi-val" style="font-size:1.5rem">${dff["salary"].mean():,.0f}</div><div class="kpi-sub">USD / year</div></div>
      <div class="kpi kpi-r"><div class="kpi-top"><span class="kpi-ico">📉</span><span class="kpi-lbl">Std Dev</span></div>
        <div class="kpi-val" style="font-size:1.5rem">${dff["salary"].std():,.0f}</div><div class="kpi-sub">spread</div></div>
    </div>""", unsafe_allow_html=True)

    c1,c2 = st.columns(2)
    with c1:
        sec("📊","Salary Distribution","sd-b")
        fig = px.histogram(dff, x="salary", nbins=45, template="plotly_dark",
                           color_discrete_sequence=["#3b82f6"])
        fig.update_traces(marker_line_color="rgba(255,255,255,0.04)",marker_line_width=0.5)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c2:
        sec("🎯","Salary by Experience Level","sd-g")
        fig = px.box(dff, x="experience_level", y="salary", color="experience_level",
                     color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"], template="plotly_dark")
        fig.update_layout(showlegend=False)
        st.plotly_chart(pl(fig), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sec("💼","Avg Salary by Job Title","sd-a")
        s2 = dff.groupby("job_title")["salary"].mean().sort_values().reset_index()
        fig = px.bar(s2, x="salary", y="job_title", orientation="h",
                     color="salary", color_continuous_scale=[[0,"#3b82f6"],[.5,"#8b5cf6"],[1,"#f43f5e"]],
                     template="plotly_dark")
        fig.update_coloraxes(showscale=False); fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c4:
        sec("🏢","Avg Salary by Industry","sd-p")
        si = dff.groupby("company_industry")["salary"].mean().sort_values().reset_index()
        fig = px.bar(si, x="salary", y="company_industry", orientation="h",
                     color="salary", color_continuous_scale=[[0,"#10b981"],[1,"#06b6d4"]],
                     template="plotly_dark")
        fig.update_coloraxes(showscale=False); fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)

    sec("🔬","Salary vs Years of Experience  —  Bubble Chart","sd-c")
    fig = px.scatter(dff, x="years_experience", y="salary", color="experience_level",
                     size="job_openings", hover_data=["job_title","country","company_industry"],
                     color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"],
                     template="plotly_dark", opacity=0.75)
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(pl(fig, 420), use_container_width=True)

    c5,c6 = st.columns(2)
    with c5:
        sec("🎓","Salary by Education — Violin","sd-r")
        fig = px.violin(dff, x="education_level", y="salary", color="education_level",
                        box=True, color_discrete_sequence=C6, template="plotly_dark")
        fig.update_layout(showlegend=False)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c6:
        sec("🏗️","Salary by Company Size","sd-b")
        fig = px.box(dff, x="company_size", y="salary", color="company_size",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_layout(showlegend=False)
        st.plotly_chart(pl(fig), use_container_width=True)

# ══════════════════════ TAB 3 – GEOGRAPHY ════════════════════════════════════
with T3:
    c1,c2 = st.columns(2)
    with c1:
        sec("🌍","Job Postings by Country","sd-b")
        cc = dff["country"].value_counts().reset_index(); cc.columns=["Country","Count"]
        fig = px.bar(cc, x="Country", y="Count", color="Country",
                     color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c2:
        sec("💰","Average Salary by Country","sd-g")
        sc = dff.groupby("country")["salary"].mean().sort_values(ascending=False).reset_index()
        fig = px.bar(sc, x="country", y="salary",
                     color="salary", color_continuous_scale=[[0,"#3b82f6"],[.5,"#8b5cf6"],[1,"#f43f5e"]],
                     template="plotly_dark")
        fig.update_coloraxes(showscale=False); fig.update_traces(marker_line_width=0)
        st.plotly_chart(pl(fig), use_container_width=True)

    sec("💼","Job Title Distribution by Country","sd-a")
    ct = dff.groupby(["country","job_title"]).size().reset_index(name="count")
    fig = px.bar(ct, x="country", y="count", color="job_title", barmode="stack",
                 color_discrete_sequence=C6, template="plotly_dark")
    st.plotly_chart(pl(fig,380), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sec("🏠","Remote Work by Country","sd-p")
        cr = dff.groupby(["country","remote_type"]).size().reset_index(name="count")
        fig = px.bar(cr, x="country", y="count", color="remote_type", barmode="group",
                     color_discrete_sequence=["#3b82f6","#10b981","#f43f5e"], template="plotly_dark")
        st.plotly_chart(pl(fig), use_container_width=True)
    with c4:
        sec("🏢","Industry Mix by Country","sd-c")
        ci = dff.groupby(["country","company_industry"]).size().reset_index(name="count")
        fig = px.bar(ci, x="country", y="count", color="company_industry", barmode="stack",
                     color_discrete_sequence=C6, template="plotly_dark")
        st.plotly_chart(pl(fig), use_container_width=True)

    sec("📈","Experience Level by Country","sd-r")
    ce = dff.groupby(["country","experience_level"]).size().reset_index(name="count")
    fig = px.bar(ce, x="country", y="count", color="experience_level", barmode="group",
                 color_discrete_sequence=["#3b82f6","#f59e0b","#10b981"], template="plotly_dark")
    st.plotly_chart(pl(fig,340), use_container_width=True)

# ══════════════════════ TAB 4 – SKILLS ═══════════════════════════════════════
with T4:
    pct = (dff[SK_COLS].mean()*100).values
    kc  = ["kpi-b","kpi-g","kpi-a","kpi-p","kpi-r"]
    html = '<div class="kpi-row">'
    for ic,kc_,lb,p in zip(SK_ICONS,kc,SK_NAMES,pct):
        html += (f'<div class="kpi {kc_}"><div class="kpi-top">'
                 f'<span class="kpi-ico">{ic}</span>'
                 f'<span class="kpi-lbl">{lb} Demand</span></div>'
                 f'<div class="kpi-val">{p:.1f}%</div>'
                 f'<div class="kpi-sub">of filtered jobs</div></div>')
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

    c1,c2 = st.columns(2)
    with c1:
        sec("🛠️","Overall Skill Demand (%)","sd-b")
        sdf = pd.DataFrame({"Skill":[f"{i} {n}" for i,n in zip(SK_ICONS,SK_NAMES)],"Demand (%)":pct})
        fig = px.bar(sdf.sort_values("Demand (%)"), x="Demand (%)", y="Skill",
                     orientation="h", color="Skill", color_discrete_sequence=C6,
                     template="plotly_dark", text_auto=".1f")
        fig.update_traces(marker_line_width=0, textfont_size=11)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c2:
        sec("🎯","Skills Radar — by Job Title","sd-g")
        sel = st.selectbox("Select Job Title", sorted(dff["job_title"].unique()), key="radar")
        sub = dff[dff["job_title"]==sel][SK_COLS].mean().values*100
        fig = go.Figure(go.Scatterpolar(
            r=list(sub)+[sub[0]], theta=SK_NAMES+[SK_NAMES[0]],
            fill="toself", line=dict(color="#3b82f6",width=2),
            fillcolor="rgba(59,130,246,0.13)",
            marker=dict(size=6,color="#60a5fa",line=dict(color="#0d1117",width=1))
        ))
        fig.update_layout(height=340,
            polar=dict(bgcolor=BG,
                radialaxis=dict(visible=True,range=[0,100],
                    gridcolor="rgba(255,255,255,0.06)",tickfont=dict(color="#4a5580",size=9)),
                angularaxis=dict(gridcolor="rgba(255,255,255,0.06)",
                    tickfont=dict(color="#7a8baa",size=11))),
            paper_bgcolor=BG, font=dict(family="DM Sans",color=FT),
            margin=dict(l=20,r=20,t=30,b=20))
        st.plotly_chart(fig, use_container_width=True)

    sec("🏢","Skill Demand by Industry","sd-a")
    sbi = dff.groupby("company_industry")[SK_COLS].mean()*100
    sbi.columns = SK_NAMES
    sbi = sbi.reset_index().melt(id_vars="company_industry",var_name="Skill",value_name="Demand (%)")
    fig = px.bar(sbi, x="company_industry", y="Demand (%)", color="Skill", barmode="group",
                 color_discrete_sequence=C6, template="plotly_dark")
    st.plotly_chart(pl(fig,380), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sec("💰","Salary Impact of Each Skill","sd-p")
        rows=[]
        for c,l in zip(SK_COLS,SK_NAMES):
            rows.append({"Skill":l,"Status":"With Skill","Avg Salary":dff[dff[c]]["salary"].mean()})
            rows.append({"Skill":l,"Status":"Without","Avg Salary":dff[~dff[c]]["salary"].mean()})
        fig = px.bar(pd.DataFrame(rows), x="Skill", y="Avg Salary", color="Status", barmode="group",
                     color_discrete_sequence=["#3b82f6","#f43f5e"], template="plotly_dark")
        st.plotly_chart(pl(fig), use_container_width=True)
    with c4:
        sec("🌍","Skills Heatmap by Country","sd-c")
        sbc = dff.groupby("country")[SK_COLS].mean()*100; sbc.columns=SK_NAMES
        fig = px.imshow(sbc, color_continuous_scale=[[0,BG],[.5,"#3b82f6"],[1,"#06b6d4"]],
                        template="plotly_dark", text_auto=".0f", aspect="auto")
        fig.update_coloraxes(showscale=False)
        st.plotly_chart(pl(fig), use_container_width=True)

    sec("🎓","Skill Demand by Experience Level","sd-r")
    sbl = dff.groupby("experience_level")[SK_COLS].mean()*100; sbl.columns=SK_NAMES
    sbl = sbl.reset_index().melt(id_vars="experience_level",var_name="Skill",value_name="Demand (%)")
    fig = px.bar(sbl, x="experience_level", y="Demand (%)", color="Skill", barmode="group",
                 color_discrete_sequence=C6, template="plotly_dark")
    st.plotly_chart(pl(fig,360), use_container_width=True)

# ══════════════════════ TAB 5 – TRENDS ═══════════════════════════════════════
with T5:
    sec("📅","Job Postings Over Time","sd-b")
    tr = dff.groupby(["job_posting_year","job_posting_month"]).size().reset_index(name="count")
    tr["date"] = pd.to_datetime(dict(year=tr["job_posting_year"],month=tr["job_posting_month"],day=1))
    tr = tr.sort_values("date")
    fig = px.area(tr, x="date", y="count", template="plotly_dark", color_discrete_sequence=["#3b82f6"])
    fig.update_traces(fillcolor="rgba(59,130,246,0.1)", line_width=2)
    st.plotly_chart(pl(fig,300), use_container_width=True)

    c1,c2 = st.columns(2)
    with c1:
        sec("💼","Postings by Year & Job Title","sd-g")
        ty = dff.groupby(["job_posting_year","job_title"]).size().reset_index(name="count")
        fig = px.bar(ty, x="job_posting_year", y="count", color="job_title", barmode="stack",
                     color_discrete_sequence=C6, template="plotly_dark")
        st.plotly_chart(pl(fig), use_container_width=True)
    with c2:
        sec("📈","Average Salary Trend by Year","sd-a")
        sty = dff.groupby("job_posting_year")["salary"].mean().reset_index()
        fig = px.line(sty, x="job_posting_year", y="salary", markers=True,
                      template="plotly_dark", color_discrete_sequence=["#10b981"])
        fig.update_traces(line_width=3, marker_size=9,
                          marker=dict(color="#10b981",line=dict(color="#0d1117",width=2)))
        st.plotly_chart(pl(fig), use_container_width=True)

    c3,c4 = st.columns(2)
    with c3:
        sec("🌍","Country Hiring Trends","sd-p")
        cty2 = dff.groupby(["job_posting_year","country"]).size().reset_index(name="count")
        fig = px.line(cty2, x="job_posting_year", y="count", color="country", markers=True,
                      color_discrete_sequence=C6, template="plotly_dark")
        fig.update_traces(line_width=2, marker_size=7)
        st.plotly_chart(pl(fig), use_container_width=True)
    with c4:
        sec("🏠","Remote Type Trend by Year","sd-c")
        rty = dff.groupby(["job_posting_year","remote_type"]).size().reset_index(name="count")
        fig = px.bar(rty, x="job_posting_year", y="count", color="remote_type", barmode="group",
                     color_discrete_sequence=["#3b82f6","#10b981","#f43f5e"], template="plotly_dark")
        st.plotly_chart(pl(fig), use_container_width=True)

    sec("🔬","Skill Adoption Over Years — Heatmap","sd-r")
    sky = dff.groupby("job_posting_year")[SK_COLS].mean()*100; sky.columns=SK_NAMES
    fig = px.imshow(sky.T, color_continuous_scale=[[0,BG],[.5,"#8b5cf6"],[1,"#f43f5e"]],
                    template="plotly_dark", text_auto=".0f", aspect="auto",
                    labels=dict(x="Year",y="Skill",color="Demand (%)"))
    st.plotly_chart(pl(fig,300), use_container_width=True)

# ══════════════════════ TAB 6 – DATA EXPLORER ════════════════════════════════
with T6:
    sec("📋","Raw Data Explorer","sd-b")
    col1,col2,col3 = st.columns([2,1.5,1])
    with col1:
        sort_c = st.selectbox("Sort by", dff.columns.tolist(), index=list(dff.columns).index("salary"))
    with col2:
        asc = st.radio("Order",["⬇️ Descending","⬆️ Ascending"],horizontal=True)=="⬆️ Ascending"
    with col3:
        rows_n = st.slider("Rows", 10, 500, 50, step=10)

    st.dataframe(dff.sort_values(sort_c,ascending=asc).head(rows_n).reset_index(drop=True),
                 use_container_width=True, height=440)

    sec("📊","Summary Statistics","sd-g")
    st.dataframe(dff.describe().round(2), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1,col2,col3 = st.columns([2,1,1])
    with col1:
        csv = dff.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Export Filtered Data (CSV)", data=csv,
                           file_name="ai_jobs_filtered.csv", mime="text/csv",
                           use_container_width=True)
    with col2:
        st.markdown(f"""<div class="kpi kpi-g" style="padding:14px;border-radius:14px">
          <div class="kpi-top"><span class="kpi-ico">✅</span><span class="kpi-lbl">Records</span></div>
          <div class="kpi-val" style="font-size:1.4rem">{n:,}</div></div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""<div class="kpi kpi-p" style="padding:14px;border-radius:14px">
          <div class="kpi-top"><span class="kpi-ico">📐</span><span class="kpi-lbl">Columns</span></div>
          <div class="kpi-val" style="font-size:1.4rem">{len(dff.columns)}</div></div>""", unsafe_allow_html=True)
