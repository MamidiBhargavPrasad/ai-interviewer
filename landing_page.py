"""Presentation-only landing page for the AI Interviewer Streamlit app."""

import streamlit.components.v1 as components


def icon(name):
    """Return a small inline SVG icon for a landing-page card."""
    icons = {
        "spark": '<path d="M12 3l1.8 4.2L18 9l-4.2 1.8L12 15l-1.8-4.2L6 9l4.2-1.8L12 3z"/><path d="M19 15l.8 1.8L22 18l-2.2 1.2L19 21l-.8-1.8L16 18l2.2-1.2L19 15z"/>',
        "chat": '<path d="M21 15a4 4 0 0 1-4 4H8l-5 3V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4v8z"/><path d="M8 9h8M8 13h5"/>',
        "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3M22 12h-3"/>',
        "skill": '<path d="M4 19V9M9 19V5M14 19v-7M19 19V3"/><path d="M3 19h18"/>',
        "bot": '<rect x="5" y="7" width="14" height="12" rx="3"/><path d="M12 3v4M9 12h.01M15 12h.01M9 16h6"/>',
        "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="l5-4 5 4v8l-5-4"/>',
        "check": '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 9l2 2 5-5M8 15h8"/>',
        "search": '<circle cx="10" cy="10" r="6"/><path d="M15 15l5 5M8 10h4M10 8v4"/>',
        "profile": '<circle cx="12" cy="8" r="4"/><path d="M5 21v-2a7 7 0 0 1 14 0v2"/>',
        "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M5 20h14"/>',
        "mic": '<rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/>',
        "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20V7"/>',
        "shield": '<path d="M12 3l8 3v6c0 5-3.4 8-8 9-4.6-1-8-4-8-9V6l8-3z"/><path d="M9 12l2 2 4-5"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    }
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
        'aria-hidden="true">' + icons[name] + "</svg>"
    )


def render_landing_page():
    """Render the complete landing page inside Streamlit."""
    svg = icon
    html = f"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Interviewer - Interview Preparation</title>
<style>
:root {{
  --navy:#0f172a; --blue:#2563eb; --blue-dark:#1e40af; --blue-pale:#eff6ff;
  --ink:#111827; --muted:#64748b; --line:#e2e8f0; --surface:#f8fafc;
}}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; }}
section[id] {{ scroll-margin-top:84px; }}
body {{ margin:0; color:var(--ink); background:#fff; font-family:Inter,Manrope,"Segoe UI",Arial,sans-serif;
  -webkit-font-smoothing:antialiased; }}
a {{ color:inherit; text-decoration:none; }}
button, a {{ -webkit-tap-highlight-color:transparent; }}
.container {{ width:min(1180px,calc(100% - 48px)); margin:0 auto; }}
.nav {{ position:sticky; top:0; z-index:50; background:rgba(255,255,255,.94); border-bottom:1px solid rgba(226,232,240,.85);
  backdrop-filter:blur(12px); }}
.nav-inner {{ height:72px; display:flex; align-items:center; justify-content:space-between; }}
.brand {{ display:flex; align-items:center; gap:10px; font-size:18px; font-weight:800; letter-spacing:-.02em; }}
.brand-mark {{ width:36px; height:36px; display:grid; place-items:center; color:#fff; background:var(--blue);
  border-radius:10px; box-shadow:0 8px 18px rgba(37,99,235,.18); }}
.brand-mark svg {{ width:21px; height:21px; }}
.nav-links {{ display:flex; align-items:center; gap:34px; font-size:14px; font-weight:650; color:#475569; }}
.nav-links a {{ transition:.2s ease; }}
.nav-links a:hover {{ color:var(--blue); }}
.btn {{ min-height:48px; display:inline-flex; align-items:center; justify-content:center; gap:9px; padding:0 20px;
  border-radius:9px; border:1px solid transparent; font-weight:750; font-size:14px; transition:.2s ease;
  cursor:pointer; }}
.btn-primary {{ background:var(--blue); color:#fff; box-shadow:0 8px 20px rgba(37,99,235,.16); }}
.btn-primary:hover {{ background:var(--blue-dark); transform:translateY(-1px); box-shadow:0 12px 24px rgba(37,99,235,.22); }}
.btn-secondary {{ background:#fff; color:#334155; border-color:var(--line); }}
.btn-secondary:hover {{ border-color:#bfdbfe; color:var(--blue); transform:translateY(-1px); }}
.nav-cta {{ min-height:42px; padding:0 16px; }}
.menu-btn {{ display:none; width:42px; height:42px; border:1px solid var(--line); border-radius:9px; background:#fff; color:var(--ink); }}
.menu-btn svg {{ width:21px; }}
.hero {{ overflow:hidden; background:linear-gradient(180deg,#fff 0%,#fbfdff 100%); border-bottom:1px solid #edf2f7; }}
.hero-grid {{ min-height:660px; display:grid; grid-template-columns:.92fr 1.08fr; align-items:center; gap:58px; padding:58px 0 66px; }}
.eyebrow {{ display:inline-flex; align-items:center; gap:8px; height:30px; padding:0 11px; border:1px solid #dbeafe;
  border-radius:999px; background:#eff6ff; color:#1d4ed8; font-size:11px; font-weight:800; letter-spacing:.09em; }}
.eyebrow-dot {{ width:6px; height:6px; border-radius:50%; background:#2563eb; }}
h1 {{ max-width:620px; margin:20px 0 20px; font-size:64px; line-height:1.02; letter-spacing:-.055em; }}
.blue {{ color:var(--blue); }}
.hero-copy {{ max-width:610px; margin:0; color:#64748b; font-size:18px; line-height:1.75; }}
.hero-actions {{ display:flex; gap:12px; margin-top:30px; }}
.trust {{ display:flex; align-items:center; gap:9px; margin-top:19px; color:#718096; font-size:13px; }}
.trust svg {{ width:16px; color:#2563eb; }}
.showcase {{ position:relative; min-height:520px; }}
.showcase-grid {{ position:absolute; inset:-40px -55px -40px 20px; opacity:.32;
  background-image:linear-gradient(#dbeafe 1px,transparent 1px),linear-gradient(90deg,#dbeafe 1px,transparent 1px);
  background-size:28px 28px; mask-image:linear-gradient(to bottom,transparent,#000 15%,#000 82%,transparent); }}
.product-window {{ position:absolute; z-index:2; top:38px; right:0; width:590px; height:430px; background:#fff;
  border:1px solid #dbe5f2; border-radius:16px; box-shadow:0 28px 70px rgba(15,23,42,.12); overflow:hidden; }}
.window-bar {{ height:48px; display:flex; align-items:center; justify-content:space-between; padding:0 16px;
  border-bottom:1px solid #edf2f7; background:#fbfdff; }}
.window-dots {{ display:flex; gap:6px; }} .window-dots i {{ width:7px; height:7px; border-radius:50%; background:#cbd5e1; }}
.status {{ display:flex; align-items:center; gap:7px; color:#64748b; font-size:11px; font-weight:700; }}
.status i {{ width:7px; height:7px; border-radius:50%; background:#22c55e; box-shadow:0 0 0 3px #dcfce7; }}
.interview-body {{ height:382px; display:grid; grid-template-columns:1.25fr .75fr; }}
.video-pane {{ position:relative; margin:14px; border-radius:12px; background:linear-gradient(145deg,#dbeafe,#eff6ff);
  display:flex; flex-direction:column; align-items:center; justify-content:center; overflow:hidden; }}
.video-pane:before {{ content:""; position:absolute; width:330px; height:330px; bottom:-230px; border-radius:50%; background:#bfdbfe; opacity:.5; }}
.avatar {{ position:relative; width:112px; height:112px; border-radius:50%; background:#1e40af; display:grid; place-items:center;
  border:8px solid rgba(255,255,255,.76); box-shadow:0 16px 30px rgba(30,64,175,.18); }}
.avatar svg {{ width:54px; height:54px; color:#fff; }}
.avatar-label {{ position:absolute; left:16px; top:16px; padding:6px 9px; border-radius:7px; background:rgba(15,23,42,.82);
  color:#fff; font-size:10px; font-weight:750; }}
.timer {{ position:absolute; right:16px; top:16px; padding:6px 9px; border-radius:7px; background:#fff; color:#334155;
  font-size:11px; font-weight:800; box-shadow:0 5px 14px rgba(15,23,42,.08); }}
.question {{ position:absolute; left:16px; right:16px; bottom:16px; padding:12px 14px; border:1px solid rgba(219,234,254,.9);
  border-radius:9px; background:rgba(255,255,255,.94); }}
.question small {{ color:#64748b; font-weight:700; }} .question p {{ margin:5px 0 0; font-size:12px; line-height:1.45; font-weight:750; }}
.side-pane {{ border-left:1px solid #edf2f7; padding:20px 16px; }}
.role-label {{ color:#94a3b8; font-size:9px; font-weight:800; letter-spacing:.08em; }} .role-name {{ margin-top:5px; font-size:13px; font-weight:800; }}
.progress-label {{ display:flex; justify-content:space-between; margin-top:18px; color:#64748b; font-size:10px; }}
.progress {{ height:5px; margin-top:8px; border-radius:5px; background:#edf2f7; overflow:hidden; }} .progress i {{ display:block; width:66%; height:100%; background:#2563eb; }}
.mic {{ margin-top:18px; height:44px; display:flex; align-items:center; justify-content:center; gap:8px; border-radius:9px;
  background:#eff6ff; color:#2563eb; font-size:11px; font-weight:800; }} .mic svg {{ width:17px; }}
.floating-score {{ position:absolute; z-index:4; left:-28px; bottom:12px; width:170px; padding:15px; border:1px solid #e2e8f0;
  border-radius:12px; background:#fff; box-shadow:0 18px 38px rgba(15,23,42,.12); }}
.floating-score .top {{ display:flex; justify-content:space-between; align-items:center; }} .floating-score strong {{ font-size:22px; }}
.ring {{ width:44px; height:44px; border-radius:50%; display:grid; place-items:center; background:conic-gradient(#2563eb 82%,#dbeafe 0);
  position:relative; }} .ring:after {{ content:""; width:34px; height:34px; border-radius:50%; background:#fff; position:absolute; }}
.ring span {{ position:relative; z-index:1; font-size:9px; font-weight:900; }}
.floating-score p {{ margin:8px 0 0; color:#64748b; font-size:10px; }}
.skills-card {{ position:absolute; z-index:4; right:-24px; top:-5px; width:205px; padding:14px; border:1px solid #e2e8f0;
  border-radius:12px; background:#fff; box-shadow:0 16px 34px rgba(15,23,42,.1); }}
.skills-card strong {{ font-size:11px; }} .skill-row {{ display:flex; gap:6px; flex-wrap:wrap; margin-top:10px; }}
.skill-row span {{ padding:5px 7px; border-radius:6px; background:#eff6ff; color:#1d4ed8; font-size:9px; font-weight:750; }}
.section {{ padding:92px 0; }}
.section-head {{ max-width:680px; margin:0 auto 44px; text-align:center; }}
.section-head .eyebrow {{ margin-bottom:16px; }}
.section-head h2 {{ margin:0 0 14px; font-size:43px; line-height:1.12; letter-spacing:-.04em; }}
.section-head p {{ margin:0; color:var(--muted); font-size:17px; line-height:1.7; }}
.problem-grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }}
.problem-card {{ min-height:220px; padding:28px; border:1px solid #e8eef6; border-radius:12px; background:#fff;
  box-shadow:0 8px 24px rgba(15,23,42,.035); transition:.22s ease; }}
.problem-card:hover {{ transform:translateY(-4px); border-color:#d6e4f5; box-shadow:0 16px 34px rgba(15,23,42,.07); }}
.icon-box {{ width:44px; height:44px; display:grid; place-items:center; border-radius:10px; background:#eff6ff; color:#2563eb; }}
.icon-box svg {{ width:21px; height:21px; }} .problem-card h3 {{ margin:20px 0 9px; font-size:18px; }}
.problem-card p {{ margin:0; color:var(--muted); line-height:1.65; font-size:14px; }}
.features {{ background:#f8fafc; border-top:1px solid #edf2f7; border-bottom:1px solid #edf2f7; }}
.feature-grid {{ display:grid; grid-template-columns:repeat(4,1fr); gap:16px; }}
.feature-card {{ min-height:300px; padding:24px; border:1px solid #e7edf5; border-radius:12px; background:#fff;
  box-shadow:0 7px 20px rgba(15,23,42,.025); transition:.22s ease; }}
.feature-card:hover {{ transform:translateY(-4px); box-shadow:0 16px 34px rgba(15,23,42,.07); }}
.feature-card h3 {{ margin:19px 0 9px; font-size:17px; }} .feature-card p {{ color:var(--muted); font-size:14px; line-height:1.65; }}
.highlight {{ display:inline-flex; margin-top:12px; color:#1d4ed8; font-size:11px; font-weight:800; }}
.timeline {{ display:grid; grid-template-columns:repeat(4,1fr); gap:28px; position:relative; }}
.timeline:before {{ content:""; position:absolute; left:10%; right:10%; top:19px; height:1px; background:#cbdcf5; }}
.step {{ position:relative; }} .step-num {{ position:relative; z-index:2; width:38px; height:38px; display:grid; place-items:center;
  border:5px solid #fff; border-radius:50%; background:#2563eb; color:#fff; font-size:11px; font-weight:900;
  box-shadow:0 0 0 1px #bfdbfe; }} .step h3 {{ margin:18px 0 7px; font-size:16px; }}
.step p {{ margin:0 0 16px; min-height:66px; color:var(--muted); font-size:13px; line-height:1.55; }}
.mini-preview {{ height:150px; padding:14px; border:1px solid #e2e8f0; border-radius:10px; background:#fff; box-shadow:0 8px 22px rgba(15,23,42,.05); }}
.form-line {{ height:30px; margin-bottom:8px; border:1px solid #e2e8f0; border-radius:6px; padding:8px; color:#94a3b8; font-size:9px; }}
.file-preview {{ display:flex; align-items:center; gap:9px; height:54px; border:1px dashed #bfdbfe; border-radius:8px; background:#f8fbff; padding:8px; }}
.file-icon {{ width:32px; height:32px; display:grid; place-items:center; border-radius:7px; background:#dbeafe; color:#2563eb; }}
.file-icon svg {{ width:16px; }} .file-preview strong {{ display:block; font-size:9px; }} .file-preview small {{ color:#94a3b8; font-size:8px; }}
.mini-interview {{ height:82px; border-radius:8px; background:#eff6ff; display:flex; align-items:center; padding:10px; gap:10px; }}
.mini-avatar {{ width:54px; height:54px; border-radius:50%; background:#1e40af; display:grid; place-items:center; }} .mini-avatar svg {{ width:28px; color:#fff; }}
.mini-score {{ display:flex; align-items:flex-end; gap:8px; }} .mini-score strong {{ font-size:30px; color:#2563eb; }} .mini-score span {{ margin-bottom:5px; color:#94a3b8; font-size:9px; }}
.score-section {{ background:#0f172a; color:#fff; }}
.score-grid {{ display:grid; grid-template-columns:.8fr 1.2fr; gap:72px; align-items:center; }}
.score-copy .eyebrow {{ background:#172554; border-color:#1e3a8a; color:#bfdbfe; }} .score-copy h2 {{ margin:18px 0 16px; font-size:43px; line-height:1.12; letter-spacing:-.04em; }}
.score-copy > p {{ color:#b8c4d6; line-height:1.75; }} .benefit-list {{ margin:24px 0 28px; display:grid; gap:12px; }}
.benefit {{ display:flex; align-items:flex-start; gap:10px; color:#dbe5f3; font-size:14px; }} .benefit i {{ flex:0 0 18px; height:18px; display:grid; place-items:center;
  border-radius:50%; background:#2563eb; color:#fff; font-size:11px; font-style:normal; }}
.score-copy .btn-primary {{ background:#fff; color:#1e3a8a; }}
.score-card {{ border:1px solid #273449; border-radius:14px; background:#fff; color:var(--ink); padding:22px; box-shadow:0 30px 70px rgba(0,0,0,.25); }}
.score-card-head {{ display:flex; justify-content:space-between; align-items:flex-start; padding-bottom:16px; border-bottom:1px solid #edf2f7; }}
.score-card-head h3 {{ margin:0; font-size:16px; }} .sample {{ color:#94a3b8; font-size:9px; }}
.metric-row {{ display:grid; grid-template-columns:150px 1fr; gap:16px; margin-top:16px; }}
.score-metric {{ height:122px; display:grid; place-items:center; border-radius:10px; background:#eff6ff; text-align:center; }}
.score-metric strong {{ display:block; color:#2563eb; font-size:34px; }} .score-metric span {{ color:#64748b; font-size:10px; }}
.performance {{ display:grid; gap:9px; align-content:center; }} .performance-row {{ display:flex; justify-content:space-between; align-items:center;
  color:#64748b; font-size:11px; }} .performance-row b {{ color:#334155; }}
.feedback-grid {{ display:grid; grid-template-columns:1.2fr .8fr; gap:14px; margin-top:14px; }}
.score-panel {{ border:1px solid #e8eef5; border-radius:9px; padding:14px; }} .score-panel h4 {{ margin:0 0 10px; font-size:11px; }}
.answer-question {{ color:#334155; font-size:10px; font-weight:800; }} .feedback-text {{ margin-top:7px; color:#64748b; font-size:9px; line-height:1.55; }}
.tag-row {{ display:flex; gap:6px; flex-wrap:wrap; }} .tag-row span {{ padding:6px 8px; border-radius:6px; background:#eff6ff; color:#1d4ed8; font-size:9px; font-weight:750; }}
.project {{ margin-top:10px; padding:10px; border-left:3px solid #2563eb; background:#f8fafc; }} .project strong {{ display:block; font-size:10px; }} .project p {{ margin:5px 0 0; color:#64748b; font-size:9px; }}
.why-grid {{ display:grid; grid-template-columns:repeat(3,1fr); column-gap:48px; row-gap:34px; }}
.why-item {{ display:grid; grid-template-columns:42px 1fr; gap:12px; }} .why-item h3 {{ margin:2px 0 6px; font-size:15px; }}
.why-item p {{ margin:0; color:var(--muted); font-size:13px; line-height:1.55; }} .why-item .icon-box {{ width:42px; height:42px; }}
.final {{ padding:70px 0; }} .cta-box {{ min-height:300px; display:flex; flex-direction:column; align-items:center; justify-content:center;
  text-align:center; border:1px solid #dbeafe; border-radius:16px; background:#eff6ff; }}
.cta-box h2 {{ max-width:760px; margin:0 0 13px; font-size:43px; line-height:1.12; letter-spacing:-.04em; }}
.cta-box p {{ margin:0; color:#64748b; }} .cta-box .btn {{ margin-top:24px; }} .cta-sub {{ margin-top:13px; color:#94a3b8; font-size:12px; }}
.footer {{ border-top:1px solid #e9eef5; padding:42px 0 26px; }} .footer-top {{ display:flex; justify-content:space-between; gap:40px; }}
.footer-desc {{ max-width:330px; margin:12px 0 0; color:#64748b; font-size:13px; line-height:1.6; }}
.footer-links {{ display:flex; align-items:flex-start; gap:28px; font-size:13px; font-weight:700; color:#475569; }}
.footer-links a:hover {{ color:#2563eb; }} .footer-bottom {{ margin-top:34px; padding-top:20px; border-top:1px solid #edf2f7;
  color:#94a3b8; font-size:12px; }}
:focus-visible {{ outline:3px solid rgba(37,99,235,.28); outline-offset:3px; }}
@media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior:auto; }} * {{ transition:none!important; animation:none!important; }} }}
@media (max-width:1050px) {{
  .hero-grid {{ grid-template-columns:1fr 1fr; gap:24px; }} h1 {{ font-size:52px; }} .product-window {{ width:520px; }}
  .feature-grid {{ grid-template-columns:repeat(2,1fr); }} .feature-card {{ min-height:260px; }}
}}
@media (max-width:820px) {{
  .container {{ width:min(100% - 32px,680px); }} .nav-links {{ display:none; position:absolute; left:16px; right:16px; top:64px;
    flex-direction:column; align-items:stretch; gap:0; padding:8px; border:1px solid var(--line); border-radius:12px;
    background:#fff; box-shadow:0 18px 40px rgba(15,23,42,.12); }}
  .nav-links.open {{ display:flex; }} .nav-links a {{ padding:13px 12px; }} .nav-links .nav-cta {{ margin:4px 0 0; }}
  .menu-btn {{ display:grid; place-items:center; }} .nav-cta {{ display:none; }} .nav-inner {{ height:64px; }}
  .hero-grid {{ grid-template-columns:1fr; padding:48px 0 60px; }} h1 {{ max-width:680px; font-size:54px; }}
  .showcase {{ width:680px; max-width:100%; margin:0 auto; }} .product-window {{ left:50%; right:auto; transform:translateX(-50%); }}
  .problem-grid {{ grid-template-columns:1fr; }} .problem-card {{ min-height:180px; }}
  .timeline {{ grid-template-columns:repeat(2,1fr); }} .timeline:before {{ display:none; }}
  .score-grid {{ grid-template-columns:1fr; }} .score-copy {{ max-width:620px; }}
  .why-grid {{ grid-template-columns:repeat(2,1fr); }} .section {{ padding:72px 0; }}
}}
@media (max-width:620px) {{
  .container {{ width:calc(100% - 28px); }} .brand {{ font-size:16px; }} .brand-mark {{ width:34px; height:34px; }}
  .hero-grid {{ min-height:auto; gap:34px; padding-top:38px; }} h1 {{ font-size:43px; line-height:1.06; letter-spacing:-.05em; }}
  .hero-copy {{ font-size:16px; line-height:1.65; }} .hero-actions {{ flex-direction:column; }} .hero-actions .btn {{ width:100%; }}
  .trust {{ align-items:flex-start; }} .showcase {{ min-height:440px; }} .product-window {{ width:520px; height:390px; top:20px; transform:translateX(-50%) scale(.78); transform-origin:top center; }}
  .showcase-grid {{ inset:-20px -20px; }} .floating-score {{ left:6px; bottom:-45px; }} .skills-card {{ right:2px; top:-20px; }}
  .section {{ padding:58px 0; }} .section-head {{ margin-bottom:32px; }} .section-head h2 {{ font-size:34px; }}
  .section-head p {{ font-size:15px; }} .feature-grid {{ grid-template-columns:1fr; }} .feature-card {{ min-height:220px; }}
  .timeline {{ grid-template-columns:1fr; gap:24px; }} .step p {{ min-height:auto; }}
  .score-grid {{ gap:38px; }} .score-copy h2 {{ font-size:35px; }} .score-card {{ padding:14px; }}
  .metric-row {{ grid-template-columns:125px 1fr; }} .feedback-grid {{ grid-template-columns:1fr; }}
  .why-grid {{ grid-template-columns:1fr; }} .cta-box {{ min-height:330px; padding:28px 18px; }}
  .cta-box h2 {{ font-size:35px; }} .footer-top {{ flex-direction:column; }} .footer-links {{ flex-wrap:wrap; gap:18px; }}
}}
@media (max-width:390px) {{
  h1 {{ font-size:38px; }} .showcase {{ min-height:420px; }} .product-window {{ transform:translateX(-50%) scale(.68); }}
  .metric-row {{ grid-template-columns:110px 1fr; }} .score-metric strong {{ font-size:28px; }}
}}
</style>
</head>
<body>
<nav class="nav" aria-label="Main navigation">
  <div class="container nav-inner">
    <a class="brand" href="#home" aria-label="AI Interviewer home">
      <span class="brand-mark">{svg("chat")}</span><span>AI Interviewer</span>
    </a>
    <button class="menu-btn" type="button" aria-label="Open navigation menu" aria-expanded="false">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <div class="nav-links" id="nav-links">
      <a href="#home">Home</a><a href="#features">Features</a><a href="#how">How It Works</a><a href="#benefits">Benefits</a>
      <a href="?view=login" onclick="window.parent.location.assign('?view=login');return false;">Log in</a>
      <a href="?view=signup" onclick="window.parent.location.assign('?view=signup');return false;">Create account</a>
      <a class="btn btn-primary nav-cta" href="?view=interview&demo=1" onclick="window.parent.location.assign('?view=interview&demo=1');return false;">Try Demo <span aria-hidden="true">→</span></a>
    </div>
  </div>
</nav>

<main>
<section class="hero" id="home">
  <div class="container hero-grid">
    <div>
      <div class="eyebrow"><span class="eyebrow-dot"></span> AI-POWERED INTERVIEW PREPARATION</div>
      <h1>Your Next Interview. <span class="blue">Your Best Performance.</span></h1>
      <p class="hero-copy">Practice real-world job interviews with your personal AI interviewer. Get instant feedback, discover missing skills, and find out exactly what to build next — all in just 5 minutes.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="?view=login" onclick="window.parent.location.assign('?view=login');return false;">Start Your Interview <span aria-hidden="true">→</span></a>
        <a class="btn btn-secondary" href="?view=interview&demo=1" onclick="window.parent.location.assign('?view=interview&demo=1');return false;">Try Demo</a>
      </div>
      <div class="trust">{svg("shield")} Practice smarter. Improve faster. Get interview-ready.</div>
    </div>
    <div class="showcase" aria-label="Product preview">
      <div class="showcase-grid"></div>
      <div class="skills-card"><strong>Skills analysis</strong><div class="skill-row"><span>Testing</span><span>System Design</span></div></div>
      <div class="product-window">
        <div class="window-bar"><div class="window-dots"><i></i><i></i><i></i></div><div class="status"><i></i> Interview in progress</div></div>
        <div class="interview-body">
          <div class="video-pane">
            <div class="avatar-label">AI Interviewer</div><div class="timer">05:00</div>
            <div class="avatar">{svg("bot")}</div>
            <div class="question"><small>QUESTION 1 OF 3</small><p>Tell me about a challenging project you have worked on.</p></div>
          </div>
          <div class="side-pane">
            <div class="role-label">TARGET ROLE</div><div class="role-name">Frontend Developer</div>
            <div class="progress-label"><span>Interview progress</span><b>2 / 3</b></div>
            <div class="progress"><i></i></div>
            <div class="mic">{svg("mic")} Listening...</div>
          </div>
        </div>
      </div>
      <div class="floating-score"><div class="top"><div><small>Performance</small><br><strong>82</strong></div><div class="ring"><span>82%</span></div></div><p>Sample score preview</p></div>
    </div>
  </div>
</section>

<section class="section" id="problem">
  <div class="container">
    <div class="section-head"><h2>Preparing for Interviews<br>Shouldn't Be Guesswork.</h2><p>Knowing your resume isn't enough. You need to communicate your skills, think clearly under pressure, and understand what employers are looking for.</p></div>
    <div class="problem-grid">
      <article class="problem-card"><div class="icon-box">{svg("chat")}</div><h3>Don't Know What to Expect?</h3><p>Practice answering interview questions in a realistic environment before facing the real thing.</p></article>
      <article class="problem-card"><div class="icon-box">{svg("target")}</div><h3>Not Sure Where You Stand?</h3><p>Understand what you're doing well and identify exactly where your interview answers need improvement.</p></article>
      <article class="problem-card"><div class="icon-box">{svg("skill")}</div><h3>Don't Know What to Learn Next?</h3><p>Discover missing job-relevant skills and receive a practical project recommendation to improve your portfolio.</p></article>
    </div>
  </div>
</section>

<section class="section features" id="features">
  <div class="container">
    <div class="section-head"><div class="eyebrow">BUILT FOR YOUR GROWTH</div><h2>Everything You Need to Become Interview-Ready.</h2><p>One focused interview. Meaningful feedback. A clearer path forward.</p></div>
    <div class="feature-grid">
      <article class="feature-card"><div class="icon-box">{svg("bot")}</div><h3>Practice With Your AI Interviewer</h3><p>Experience a personalized mock interview designed around your target job role and professional goals.</p><span class="highlight">Personalized interview experience</span></article>
      <article class="feature-card"><div class="icon-box">{svg("video")}</div><h3>Choose How You Practice</h3><p>Take your interview through a video-based experience or use text-based responses. Practice in the format that works best for you.</p><span class="highlight">Two interview modes</span></article>
      <article class="feature-card"><div class="icon-box">{svg("check")}</div><h3>Understand Every Answer</h3><p>Get detailed feedback on each response, including what you did well and what could be improved.</p><span class="highlight">Feedback on every answer</span></article>
      <article class="feature-card"><div class="icon-box">{svg("search")}</div><h3>Discover Your Missing Skills</h3><p>Compare your resume against your target job role and identify the relevant skills you should develop.</p><span class="highlight">Personalized skill insights</span></article>
    </div>
  </div>
</section>

<section class="section" id="how">
  <div class="container">
    <div class="section-head"><div class="eyebrow">YOUR JOURNEY STARTS HERE</div><h2>From Preparation to Confidence in 5 Minutes.</h2><p>Getting started is simple. Follow four steps and discover where you stand.</p></div>
    <div class="timeline">
      <article class="step"><div class="step-num">01</div><h3>Set Your Career Goal</h3><p>Enter your name and the job role you're preparing for.</p><div class="mini-preview"><div class="form-line">Alex Morgan</div><div class="form-line">Frontend Developer</div></div></article>
      <article class="step"><div class="step-num">02</div><h3>Share Your Resume</h3><p>Upload your resume so the AI can understand your background and identify relevant skills.</p><div class="mini-preview"><div class="file-preview"><div class="file-icon">{svg("upload")}</div><div><strong>Alex_Morgan_Resume.pdf</strong><small>PDF • 1.2 MB</small></div></div></div></article>
      <article class="step"><div class="step-num">03</div><h3>Meet Your AI Interviewer</h3><p>Choose video or text mode and complete a focused five-minute mock interview.</p><div class="mini-preview"><div class="mini-interview"><div class="mini-avatar">{svg("bot")}</div><div><strong style="font-size:10px">Question 1 of 3</strong><div style="margin-top:7px;height:4px;width:90px;background:#cbd5e1;border-radius:4px"></div></div></div></div></article>
      <article class="step"><div class="step-num">04</div><h3>See Where You Stand</h3><p>Receive your interview score, detailed answer feedback, missing skills, and one recommended project.</p><div class="mini-preview"><div class="mini-score"><strong>82</strong><span>/ 100</span></div><div style="height:5px;margin-top:10px;border-radius:5px;background:#edf2f7"><div style="height:100%;width:82%;border-radius:5px;background:#2563eb"></div></div></div></article>
    </div>
  </div>
</section>

<section class="section score-section" id="scorecard">
  <div class="container score-grid">
    <div class="score-copy"><div class="eyebrow">MORE THAN JUST A SCORE</div><h2>Don't Just Finish an Interview. Learn From It.</h2><p>Your interview shouldn't end when the questions are over. AI Interviewer turns every response into an opportunity to improve.</p>
      <div class="benefit-list"><div class="benefit"><i>✓</i><span>Understand your overall interview performance.</span></div><div class="benefit"><i>✓</i><span>See strengths and weaknesses in every answer.</span></div><div class="benefit"><i>✓</i><span>Identify important skills missing from your resume.</span></div><div class="benefit"><i>✓</i><span>Get one actionable project recommendation for your next learning step.</span></div></div>
      <a class="btn btn-primary" href="?view=login" onclick="window.parent.location.assign('?view=login');return false;">Experience AI Interviewer <span>→</span></a>
    </div>
    <div class="score-card">
      <div class="score-card-head"><h3>Interview Performance</h3><span class="sample">Sample scorecard preview</span></div>
      <div class="metric-row"><div class="score-metric"><div><strong>82</strong><span>/ 100</span></div></div><div class="performance">
        <div class="performance-row"><span>Communication</span><b>Good</b></div><div class="performance-row"><span>Technical knowledge</span><b>Strong</b></div><div class="performance-row"><span>Problem solving</span><b>Needs improvement</b></div>
      </div></div>
      <div class="feedback-grid"><div class="score-panel"><h4>Answer Feedback</h4><div class="answer-question">Tell me about a challenging project you worked on.</div><div class="feedback-text">Good explanation of the technical approach. Consider providing more detail about the measurable impact of your contribution.</div></div>
      <div class="score-panel"><h4>Missing Skills</h4><div class="tag-row"><span>Testing</span><span>Performance Optimization</span><span>System Design</span></div></div></div>
      <div class="project"><strong>Recommended Next Project</strong><strong style="margin-top:5px;color:#1d4ed8">Build a Full-Stack Task Management Application</strong><p>A practical project to strengthen your frontend, backend, and API integration skills.</p></div>
    </div>
  </div>
</section>

<section class="section" id="benefits">
  <div class="container">
    <div class="section-head"><h2>A Smarter Way to Prepare for Your Future.</h2><p>Move beyond memorizing answers. Build the skills and confidence that help you perform better.</p></div>
    <div class="why-grid">
      <article class="why-item"><div class="icon-box">{svg("target")}</div><div><h3>Role-Specific Preparation</h3><p>Practice with your desired job role in mind.</p></div></article>
      <article class="why-item"><div class="icon-box">{svg("check")}</div><div><h3>Actionable Feedback</h3><p>Understand exactly how to improve your responses.</p></div></article>
      <article class="why-item"><div class="icon-box">{svg("search")}</div><div><h3>Resume-Based Insights</h3><p>Identify missing skills relevant to your career goals.</p></div></article>
      <article class="why-item"><div class="icon-box">{svg("chart")}</div><div><h3>Practical Learning Direction</h3><p>Get a project recommendation that turns feedback into action.</p></div></article>
      <article class="why-item"><div class="icon-box">{svg("video")}</div><div><h3>Flexible Practice</h3><p>Choose video or text-based interview experiences.</p></div></article>
      <article class="why-item"><div class="icon-box">{svg("clock")}</div><div><h3>Time-Efficient</h3><p>Complete a focused mock interview in just five minutes.</p></div></article>
    </div>
  </div>
</section>

<section class="final">
  <div class="container"><div class="cta-box"><h2>Your Next Opportunity Starts With Preparation.</h2><p>Take five minutes to understand your strengths, improve your answers, and discover what you should work on next.</p><a class="btn btn-primary" href="?view=login" onclick="window.parent.location.assign('?view=login');return false;">Start Your Free Interview <span>→</span></a><div class="cta-sub">One interview. Personalized feedback. A better direction forward.</div></div></div>
</section>
</main>

<footer class="footer">
  <div class="container"><div class="footer-top"><div><a class="brand" href="#home"><span class="brand-mark">{svg("chat")}</span><span>AI Interviewer</span></a><p class="footer-desc">Your AI-powered partner for smarter interview preparation and career growth.</p></div><div class="footer-links"><a href="#home">Home</a><a href="#features">Features</a><a href="#how">How It Works</a><a href="#benefits">Benefits</a><a href="?view=login" onclick="window.parent.location.assign('?view=login');return false;">Log in</a><a href="?view=signup" onclick="window.parent.location.assign('?view=signup');return false;">Create account</a><a href="?view=interview&demo=1" onclick="window.parent.location.assign('?view=interview&demo=1');return false;">Try Demo</a></div></div><div class="footer-bottom">© 2026 AI Interviewer. Built to help students prepare for their next opportunity.</div></div>
</footer>
<script>
const menuButton=document.querySelector(".menu-btn");
const navLinks=document.getElementById("nav-links");
menuButton.addEventListener("click",()=>{{const open=navLinks.classList.toggle("open");menuButton.setAttribute("aria-expanded",String(open));}});
document.querySelectorAll('a[href^="#"]').forEach(link=>link.addEventListener("click",event=>{{
  const target=document.getElementById(link.getAttribute("href").slice(1));
  if(target){{event.preventDefault();target.scrollIntoView({{behavior:"smooth",block:"start"}});}}
  if(navLinks.contains(link)){{navLinks.classList.remove("open");menuButton.setAttribute("aria-expanded","false");}}
}}));
</script>
</body>
</html>
"""
    components.html(html, height=900, scrolling=True)
