"""TRUTHSCAN — Warm Paper & Terracotta Theme"""

import os

import streamlit as st

# ─── Colour Palette (from design system) ───────────────────────
BG_MAIN = "#FCF9F6"  # Warm archival paper
BG_SIDEBAR = "#F6F3F0"  # surface-container-low
BG_CARD = "#FFFFFF"  # surface-container-lowest
BG_CARD_HOVER = "#F0EDEA"  # surface-container
BG_DARK = "#131312"

BORDER = "#DEC0B7"  # outline-variant
BORDER_DARK = "#57423C"  # surface-variant

PRIMARY = "#781F00"  # Terracotta
PRIMARY_DARK = "#9A3412"  # primary-container
PRIMARY_LIGHT = "#FFBDA9"  # on-primary-container

ACCENT = "#006398"  # Analytical sky blue
ACCENT_DARK = "#004172"  # tertiary
ACCENT_LIGHT = "#5BB8FE"  # secondary-container

SUCCESS = "#1B6B3A"
SUCCESS_CONTAINER = "#D3F2DF"
ON_SUCCESS_CONTAINER = "#0B3D1E"
WARNING = "#8C4A00"
WARNING_CONTAINER = "#FFECD6"
ON_WARNING_CONTAINER = "#522900"
ERROR = "#BA1A1A"
ERROR_CONTAINER = "#FFDAD6"
ON_ERROR_CONTAINER = "#93000A"

TEXT_PRIMARY = "#1B1C1A"  # on-surface / on-background
TEXT_SECONDARY = "#57423C"  # on-surface-variant
TEXT_MUTED = "#8B716A"  # outline

GRADIENT_MAIN = "linear-gradient(135deg, #781F00, #9A3412)"
GRADIENT_ACCENT = "linear-gradient(135deg, #006398, #005999)"
GRADIENT_CARD = "linear-gradient(180deg, #FFFFFF, #F6F3F0)"


def inject_css():
    st.markdown(
        f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Commissioner:wght@400;500;600&family=Schibsted+Grotesk:wght@600;700&family=Spline+Sans+Mono:wght@400;500&display=swap');

    /* ═══════════════════════════════════════════════════════════
       GLOBAL
       ═══════════════════════════════════════════════════════════ */
    html, body, [class*="css"] {{
        font-family: 'Commissioner', sans-serif !important;
    }}
    .stApp {{
        background-color: {BG_MAIN};
        color: {TEXT_PRIMARY};
    }}

    /* ═══════════════════════════════════════════════════════════
       HIDE STREAMLIT CHROME — targeted, NOT the whole toolbar.
       Hiding the entire stToolbar with display:none was breaking the
       sidebar collapse/expand state (the reopen button vanished).
       Only hide the theme toggle and the overflow menu; keep the
       toolbar container alive so sidebar controls keep working.
       ═══════════════════════════════════════════════════════════ */
    /* Theme / dark-mode toggle */
    [data-testid="stThemeToggle"],
    [data-testid="stToolbar"] [data-testid="stThemeToggle"],
    button[aria-label*="theme" i],
    button[aria-label*="dark" i],
    button[aria-label*="light" i],
    [data-testid="stToolbarActions"] button[title*="theme" i] {{
        display: none !important;
    }}
    /* The "⋮" overflow / main menu button */
    [data-testid="stMainMenu"],
    [data-testid="stToolbar"] [data-testid="stMainMenu"] {{
        display: none !important;
    }}
    header[data-testid="stHeader"] {{
        background-color: {BG_MAIN} !important;
        border-bottom: 1px solid {BORDER};
        box-shadow: none;
    }}
    header[data-testid="stHeader"] button {{
        color: {TEXT_SECONDARY} !important;
    }}
    header[data-testid="stHeader"] button:hover {{
        color: {PRIMARY} !important;
        background: rgba(120, 31, 0, 0.06) !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       SIDEBAR — Persistent Analyst Navigation (collapsible, 260px)
       ═══════════════════════════════════════════════════════════ */
    section[data-testid="stSidebar"] {{
        background: {BG_SIDEBAR} !important;
        border-right: 1px solid {BORDER} !important;
    }}
    section[data-testid="stSidebar"] .block-container {{
        padding: 24px !important;
        padding-top: 1.6rem !important;
    }}
    /* Reopen handle: keep a slim visible strip when collapsed so the
       sidebar can always be brought back. */
    section[data-testid="stSidebar"][data-collapsed="true"] {{
        width: 14px !important;
        min-width: 14px !important;
        overflow: visible !important;
    }}
    section[data-testid="stSidebar"][data-collapsed="true"] .block-container {{
        padding: 0 !important;
        opacity: 0;
        pointer-events: none;
    }}
    /* Streamlit renders TWO different buttons depending on state:
       - stSidebarCollapseButton (collapse, shown when expanded)
       - stExpandSidebarButton  (expand/reopen, shown when COLLAPSED, lives in
         the top header bar)
       Make both always visible and clickable so the sidebar can always be
       toggled. The expand button is the critical one for reopening. */
    [data-testid="stSidebarCollapseButton"],
    [data-testid="stExpandSidebarButton"],
    [data-testid="stExpandSidebarButton"] button,
    header [data-testid="stExpandSidebarButton"] {{
        opacity: 1 !important;
        visibility: visible !important;
        pointer-events: auto !important;
        display: inline-flex !important;
        z-index: 1000 !important;
    }}
    /* Give the collapsed-state expand button a clear, themed, prominent look
       so it is obvious where to click to reopen the sidebar. Pin it to the
       top-left and lift it above everything else. */
    header [data-testid="stExpandSidebarButton"] {{
        position: fixed !important;
        top: 12px !important;
        left: 12px !important;
        z-index: 9999 !important;
    }}
    header [data-testid="stExpandSidebarButton"] button {{
        background: {PRIMARY} !important;
        border: 2px solid {PRIMARY} !important;
        border-radius: 9999px !important;
        width: 40px !important;
        height: 40px !important;
        color: #FFFFFF !important;
        box-shadow: 0 2px 8px rgba(120, 31, 0, 0.35) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }}
    header [data-testid="stExpandSidebarButton"] button:hover {{
        background: {PRIMARY_DARK} !important;
        border-color: {PRIMARY_DARK} !important;
        transform: scale(1.08);
    }}
    /* Make the collapsed strip itself a visible, hoverable reopen target. */
    section[data-testid="stSidebar"][data-collapsed="true"]:hover {{
        border-right: 2px solid {PRIMARY} !important;
        box-shadow: 2px 0 8px rgba(120, 31, 0, 0.15) !important;
    }}
    section[data-testid="stSidebar"] .stRadio > label {{
        display: none !important;
    }}
    section[data-testid="stSidebar"] [data-testid="stRadioGroup"] {{
        gap: 4px !important;
    }}
    section[data-testid="stSidebar"] [data-testid="stRadioGroup"] > label {{
        display: flex !important;
        align-items: center !important;
        gap: 12px !important;
        padding: 10px 16px !important;
        border-radius: 9999px !important;
        font-family: 'Commissioner', sans-serif !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        color: {TEXT_SECONDARY} !important;
        cursor: pointer !important;
        transition: all 100ms ease-out !important;
        letter-spacing: 0.1px !important;
    }}
    section[data-testid="stSidebar"] [data-testid="stRadioGroup"] > label:hover {{
        background: {BG_CARD_HOVER} !important;
        color: {TEXT_PRIMARY} !important;
    }}
    section[data-testid="stSidebar"] [data-testid="stRadioGroup"] > label[data-checked="true"] {{
        background: {PRIMARY} !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }}
    section[data-testid="stSidebar"] hr {{
        border-color: {BORDER} !important;
        opacity: 0.5 !important;
    }}
    section[data-testid="stSidebar"] .stCaption {{
        color: {TEXT_MUTED} !important;
        font-size: 11px !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       TOP NAV BAR (page buttons in main area)
       ═══════════════════════════════════════════════════════════ */
    div[data-testid="stButton"] > button[kind="secondary"] {{
        padding: 8px 16px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        border-radius: 9999px !important;
        letter-spacing: 0.1px !important;
        text-transform: none !important;
        background: {BG_CARD} !important;
        border: 1px solid {BORDER} !important;
        color: {TEXT_PRIMARY} !important;
        box-shadow: none !important;
        min-height: unset !important;
        font-family: 'Commissioner', sans-serif !important;
        transition: all 100ms ease-out !important;
    }}
    div[data-testid="stButton"] > button[kind="secondary"]:hover {{
        background: {BG_CARD_HOVER} !important;
        border-color: {PRIMARY} !important;
        color: {PRIMARY} !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       TYPOGRAPHY
       ═══════════════════════════════════════════════════════════ */
    h1 {{
        font-family: 'Schibsted Grotesk', sans-serif !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        letter-spacing: -0.75px !important;
        color: {TEXT_PRIMARY} !important;
        line-height: 1.15 !important;
    }}
    h2 {{
        font-family: 'Schibsted Grotesk', sans-serif !important;
        font-size: 1.75rem !important;
        font-weight: 600 !important;
        letter-spacing: -0.4px !important;
        color: {TEXT_PRIMARY} !important;
        border-bottom: 2px solid {PRIMARY};
        padding-bottom: 6px;
        display: inline-block;
    }}
    h3 {{
        font-family: 'Schibsted Grotesk', sans-serif !important;
        font-size: 1.375rem !important;
        font-weight: 600 !important;
        letter-spacing: -0.25px !important;
        color: {TEXT_PRIMARY} !important;
    }}
    p, li, span, div {{
        color: {TEXT_PRIMARY};
    }}
    .stMarkdown p {{
        color: {TEXT_SECONDARY} !important;
        line-height: 1.7;
        font-size: 1rem;
        font-family: 'Commissioner', sans-serif !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       CARDS / EXPANDERS
       ═══════════════════════════════════════════════════════════ */
    div[data-testid="stExpander"] {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        box-shadow: none;
        transition: all 100ms ease-out;
    }}
    div[data-testid="stExpander"]:hover {{
        border-color: {PRIMARY};
    }}
    div[data-testid="stExpander"] summary {{
        color: {TEXT_PRIMARY} !important;
        font-weight: 600;
        padding: 12px 16px;
        font-family: 'Commissioner', sans-serif;
    }}

    /* ═══════════════════════════════════════════════════════════
       METRIC CARDS
       ═══════════════════════════════════════════════════════════ */
    div[data-testid="stMetric"] {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 16px 20px;
        transition: all 100ms ease-out;
        position: relative;
        overflow: hidden;
        box-shadow: none;
    }}
    div[data-testid="stMetric"]::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: {GRADIENT_MAIN};
        border-radius: 16px 16px 0 0;
    }}
    div[data-testid="stMetric"]:hover {{
        border-color: {PRIMARY};
    }}
    div[data-testid="stMetric"] label {{
        color: {TEXT_SECONDARY} !important;
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 0.25px;
        font-family: 'Commissioner', sans-serif;
        font-weight: 500;
    }}
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {{
        color: {TEXT_PRIMARY} !important;
        font-size: 1.75rem;
        font-weight: 700;
        font-family: 'Spline Sans Mono', monospace;
        font-variant-numeric: tabular-nums;
    }}

    /* ═══════════════════════════════════════════════════════════
       BUTTONS — Primary (Terracotta) & Secondary
       ═══════════════════════════════════════════════════════════ */
    .stButton > button {{
        background: {PRIMARY};
        color: white;
        border: none;
        border-radius: 9999px;
        padding: 10px 24px;
        font-weight: 600;
        font-size: 14px;
        letter-spacing: 0.1px;
        transition: all 100ms ease-out;
        box-shadow: none;
        font-family: 'Commissioner', sans-serif;
    }}
    .stButton > button:hover {{
        background: {PRIMARY_DARK};
        transform: none;
        box-shadow: none;
    }}
    .stButton > button[kind="secondary"] {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        color: {TEXT_PRIMARY};
        box-shadow: none;
    }}
    .stButton > button[kind="secondary"]:hover {{
        background: {BG_CARD_HOVER};
        border-color: {PRIMARY};
    }}

    /* ═══════════════════════════════════════════════════════════
       FILE UPLOADER
       ═══════════════════════════════════════════════════════════ */
    div[data-testid="stFileUploader"] {{
        background: {BG_CARD};
        border: 2px dashed {BORDER};
        border-radius: 16px;
        padding: 20px;
        transition: all 100ms ease-out;
    }}
    div[data-testid="stFileUploader"]:hover {{
        border-color: {PRIMARY};
        background: rgba(120, 31, 0, 0.02);
    }}

    /* ═══════════════════════════════════════════════════════════
       INPUTS
       ═══════════════════════════════════════════════════════════ */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        color: {TEXT_PRIMARY};
        border-radius: 12px;
        padding: 10px 14px;
        font-size: 14px;
        transition: all 100ms ease-out;
        font-family: 'Commissioner', sans-serif;
    }}
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {{
        border-color: {PRIMARY};
        box-shadow: 0 0 0 2px rgba(120, 31, 0, 0.12);
        outline: none;
    }}
    .stSelectbox > div > div {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 12px;
        color: {TEXT_PRIMARY};
    }}
    .stSelectbox label,
    .stTextInput label,
    .stTextArea label,
    .stSlider label {{
        color: {TEXT_PRIMARY} !important;
        font-weight: 600;
        font-family: 'Commissioner', sans-serif;
    }}

    /* ═══════════════════════════════════════════════════════════
       TABS
       ═══════════════════════════════════════════════════════════ */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 6px;
        background: transparent;
    }}
    .stTabs [data-baseweb="tab"] {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 9999px;
        color: {TEXT_SECONDARY};
        padding: 8px 18px;
        font-weight: 500;
        transition: all 100ms ease-out;
        font-family: 'Commissioner', sans-serif;
    }}
    .stTabs [aria-selected="true"] {{
        background: {PRIMARY};
        border-color: transparent;
        color: white !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       ALERTS
       ═══════════════════════════════════════════════════════════ */
    div[data-testid="stAlert"] {{
        border-radius: 12px;
        border: 1px solid {BORDER};
        background: {BG_CARD};
        box-shadow: none;
    }}
    div[data-testid="stAlert"] p {{
        color: {TEXT_PRIMARY} !important;
    }}
    div[data-testid="stWarning"] {{
        background: {WARNING_CONTAINER} !important;
        border-color: {WARNING} !important;
    }}
    div[data-testid="stWarning"] p {{
        color: {ON_WARNING_CONTAINER} !important;
    }}
    div[data-testid="stError"] {{
        background: {ERROR_CONTAINER} !important;
        border-color: {ERROR} !important;
    }}
    div[data-testid="stError"] p {{
        color: {ON_ERROR_CONTAINER} !important;
    }}
    div[data-testid="stInfo"] {{
        background: rgba(0, 99, 152, 0.08) !important;
        border-color: {ACCENT} !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       DIVIDERS
       ═══════════════════════════════════════════════════════════ */
    hr {{
        border-color: {BORDER} !important;
        opacity: 0.4;
    }}

    /* ═══════════════════════════════════════════════════════════
       SCROLLBAR
       ═══════════════════════════════════════════════════════════ */
    ::-webkit-scrollbar {{
        width: 8px;
    }}
    ::-webkit-scrollbar-track {{
        background: {BG_MAIN};
    }}
    ::-webkit-scrollbar-thumb {{
        background: {BORDER};
        border-radius: 4px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
        background: {PRIMARY};
    }}

    /* ═══════════════════════════════════════════════════════════
       HERO
       ═══════════════════════════════════════════════════════════ */
    .hero-title {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 3.25rem;
        font-weight: 700;
        letter-spacing: -0.75px;
        color: {TEXT_PRIMARY};
        margin-bottom: 8px;
        line-height: 1.15;
    }}
    .hero-subtitle {{
        font-family: 'Commissioner', sans-serif;
        font-size: 0.875rem;
        color: {TEXT_SECONDARY};
        letter-spacing: 3px;
        text-transform: uppercase;
        font-weight: 600;
    }}
    .hero-divider {{
        height: 4px;
        width: 160px;
        background: {GRADIENT_MAIN};
        border-radius: 3px;
        margin: 16px 0;
    }}
    .hero-tagline {{
        margin-top: 8px;
        font-style: italic;
        color: {TEXT_MUTED};
    }}

    /* ═══════════════════════════════════════════════════════════
       HERO WITH LOGO — big heading with logo beside it, text below
       ═══════════════════════════════════════════════════════════ */
    .hero-with-logo {{
        padding: 24px 0 8px 0;
    }}
    /* Row 1: the big title and the logo mark on the SAME line. */
    .hero-title-row {{
        display: flex;
        align-items: center;
        gap: 18px;
        flex-wrap: wrap;
    }}
    /* Row 2+: subtitle, tagline, divider stack underneath, full width. */
    .hero-with-logo .hero-subtitle,
    .hero-with-logo .hero-tagline,
    .hero-with-logo .hero-divider {{
        width: 100%;
    }}
    .hero-logo {{
        width: 96px;
        height: 96px;
        object-fit: contain;
        display: block;
        flex-shrink: 0;
    }}
    /* ═══════════════════════════════════════════════════════════
       HERO — MOBILE OPTIMISATION (phones, narrow viewports)
       Keeps the big title + logo on one line, scales the type down,
       and tightens spacing so nothing overflows or wraps badly.
       ═══════════════════════════════════════════════════════════ */
    @media (max-width: 640px) {{
        /* Smaller, responsive heading that still fits beside the logo. */
        .hero-title {{
            font-size: 2.1rem;
            letter-spacing: -0.5px;
            margin-bottom: 6px;
        }}
        .hero-subtitle {{
            font-size: 0.72rem;
            letter-spacing: 2px;
            margin-top: 6px;
        }}
        .hero-tagline {{
            font-size: 0.9rem;
            margin-top: 6px;
        }}
        .hero-divider {{
            width: 120px;
            margin: 12px 0;
        }}
        /* Title + logo row: tighter gap, never let the logo drop below. */
        .hero-title-row {{
            gap: 12px;
            flex-wrap: nowrap;
        }}
        .hero-logo {{
            width: 64px;
            height: 64px;
            flex-shrink: 0;
        }}
        .hero-with-logo {{
            padding: 18px 0 6px 0;
        }}
    }}

    /* Very small phones — shrink a bit more so it never clips. */
    @media (max-width: 400px) {{
        .hero-title {{
            font-size: 1.75rem;
        }}
        .hero-logo {{
            width: 52px;
            height: 52px;
        }}
    }}

    /* ═══════════════════════════════════════════════════════════
       MODULE CARDS
       ═══════════════════════════════════════════════════════════ */
    .module-card {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 24px;
        box-shadow: none;
        min-height: 280px;
        transition: border-color 100ms ease-out;
    }}
    .module-card:hover {{
        border-color: {PRIMARY};
    }}
    .module-card img {{
        display: block;
        width: 100%;
        max-width: 100%;
        height: 140px;
        object-fit: contain;
        margin: 0 auto 16px auto;
    }}
    .module-card-title {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 22px;
        font-weight: 600;
        color: {TEXT_PRIMARY};
        text-align: center;
        margin: 6px 0 10px 0;
        letter-spacing: -0.25px;
        line-height: 1.3;
    }}
    .module-card-desc {{
        font-family: 'Commissioner', sans-serif;
        font-size: 14px;
        line-height: 1.6;
        color: {TEXT_SECONDARY};
        text-align: center;
        margin: 0;
        font-weight: 400;
    }}

    /* ═══════════════════════════════════════════════════════════
       LOGO / SIDEBAR BRANDING
       ═══════════════════════════════════════════════════════════ */
    .sidebar-logo {{
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 0 0 24px 0;
    }}
    .sidebar-logo img {{
        width: 44px;
        height: 44px;
        border-radius: 50%;
        border: 1px solid {BORDER};
        background: {BG_CARD};
        object-fit: contain;
        padding: 4px;
        flex-shrink: 0;
    }}
    .sidebar-logo-text {{
        display: flex;
        flex-direction: column;
    }}
    .sidebar-logo-name {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 18px;
        font-weight: 600;
        color: {TEXT_PRIMARY};
        letter-spacing: -0.25px;
    }}
    .sidebar-logo-tagline {{
        font-family: 'Commissioner', sans-serif;
        font-size: 12px;
        color: {TEXT_SECONDARY};
        font-weight: 400;
    }}

    .session-counter {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 8px 16px;
        border-radius: 9999px;
        background: {BG_CARD_HOVER};
        font-family: 'Commissioner', sans-serif;
    }}
    .session-counter-label {{
        font-size: 12px;
        color: {TEXT_SECONDARY};
        font-weight: 500;
    }}
    .session-counter-badge {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 24px;
        height: 24px;
        padding: 0 8px;
        border-radius: 9999px;
        background: {PRIMARY};
        color: white;
        font-family: 'Spline Sans Mono', monospace;
        font-size: 12px;
        font-weight: 500;
        font-variant-numeric: tabular-nums;
    }}

    /* ═══════════════════════════════════════════════════════════
       CODE BLOCKS / MONO
       ═══════════════════════════════════════════════════════════ */
    .stCodeBlock {{
        background: {BG_CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 12px;
        color: {TEXT_PRIMARY} !important;
    }}
    code, .mono {{
        font-family: 'Spline Sans Mono', monospace !important;
        font-variant-numeric: tabular-nums;
    }}
    .stMarkdown code {{
        background: {BG_CARD_HOVER};
        color: {PRIMARY};
        padding: 2px 6px;
        border-radius: 6px;
        font-size: 13px;
    }}

    /* ═══════════════════════════════════════════════════════════
       DATA TABLE
       ═══════════════════════════════════════════════════════════ */
    .stDataFrame {{
        background: {BG_CARD};
        border-radius: 12px;
        border: 1px solid {BORDER};
        box-shadow: none;
    }}

    /* ═══════════════════════════════════════════════════════════
       SPINNER / PROGRESS
       ═══════════════════════════════════════════════════════════ */
    .stSpinner > div {{
        border-top-color: {PRIMARY} !important;
    }}
    .stProgress > div > div > div > div {{
        background-color: {PRIMARY} !important;
    }}
    .stProgress > div > div {{
        background-color: {BORDER} !important;
    }}

    /* ═══════════════════════════════════════════════════════════
       PAGE HEADER (eyebrow + title + subtitle)
       ═══════════════════════════════════════════════════════════ */
    .ts-eyebrow {{
        color: {ACCENT};
        text-transform: uppercase;
        letter-spacing: 3px;
        font-size: 11px;
        font-weight: 600;
        font-family: 'Commissioner', sans-serif;
        margin-bottom: 4px;
    }}
    .ts-page-title {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 1.75rem;
        font-weight: 600;
        letter-spacing: -0.4px;
        color: {TEXT_PRIMARY};
        margin: 0 0 4px 0;
        line-height: 1.3;
    }}
    .ts-page-subtitle {{
        font-family: 'Commissioner', sans-serif;
        font-size: 14px;
        color: {TEXT_SECONDARY};
        margin: 0 0 24px 0;
        line-height: 1.5;
    }}
    .ts-action-bar {{
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        padding-bottom: 16px;
        border-bottom: 1px solid {BORDER};
        margin-bottom: 24px;
    }}
    .ts-chip {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 12px;
        border-radius: 9999px;
        background: {BG_CARD_HOVER};
        color: {TEXT_PRIMARY};
        font-family: 'Commissioner', sans-serif;
        font-size: 12px;
        font-weight: 500;
    }}

    /* ═══════════════════════════════════════════════════════════
       TOP BAR — logo + Home button on ONE line, desktop & mobile
       ═══════════════════════════════════════════════════════════ */
    /* The row that holds the logo and the Home button side by side.
       flex-nowrap + shrink:0 keeps both on a single line even on phones. */
    .home-topbar {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: nowrap;
        gap: 10px;
        padding: 4px 0 14px 0;
    }}
    /* Logo block (mark + wordmark) — never shrinks, never wraps */
    .home-logo-block {{
        display: flex;
        align-items: center;
        gap: 10px;
        flex-shrink: 0;
        white-space: nowrap;
    }}
    .home-logo-mark {{
        width: 40px;
        height: 40px;
        border-radius: 50%;
        border: 1px solid {BORDER};
        background: {BG_CARD};
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        flex-shrink: 0;
    }}
    .home-logo-mark img {{
        width: 100%;
        height: 100%;
        object-fit: contain;
        padding: 4px;
    }}
    .home-logo-fallback {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-weight: 700;
        font-size: 16px;
        color: #FFFFFF;
        background: {PRIMARY};
        display: flex;
        align-items: center;
        justify-content: center;
        width: 100%;
        height: 100%;
    }}
    .home-logo-text {{
        display: flex;
        flex-direction: column;
        gap: 0;
        line-height: 1.1;
    }}
    .home-logo-name {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 16px;
        font-weight: 600;
        color: {TEXT_PRIMARY};
        letter-spacing: -0.25px;
    }}
    .home-logo-tagline {{
        font-family: 'Commissioner', sans-serif;
        font-size: 11px;
        color: {TEXT_SECONDARY};
        font-weight: 400;
    }}
    /* Top-bar logo banner — renders the circular mark, sized to sit neatly
       on one line with the Home button. */
    .home-logo-banner {{
        display: inline-flex;
        align-items: center;
        cursor: pointer;
    }}
    .home-logo-banner img {{
        height: 44px;
        width: 44px;
        object-fit: contain;
        display: block;
    }}
    /* Module-page top bar: push the logo to the far right edge. */
    .home-logo-right {{
        justify-content: flex-end !important;
        width: 100% !important;
    }}
    /* Keep the Home-button column and the logo column on the SAME row on every
       screen width. Streamlit's st.columns stack vertically on narrow viewports;
       force them back into a horizontal flex row so the top bar never wraps. */
    div[data-testid="stHorizontalBlock"]:has(.home-logo-right) {{
        flex-wrap: nowrap !important;
        align-items: center !important;
        gap: 10px !important;
    }}
    div[data-testid="stHorizontalBlock"]:has(.home-logo-right) > div {{
        min-width: 0 !important;
    }}
    /* Home button — themed pill, left side of the same row */
    .st-key-homeTextButton {{
        margin: 0 !important;
        padding: 0 !important;
        flex-shrink: 0;
        width: fit-content !important;
    }}
    .st-key-homeTextButton button {{
        display: block;
        margin-left: 0;
        font-family: 'Commissioner', sans-serif;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 0.1px;
        padding: 7px 16px;
        border-radius: 9999px;
        min-height: unset;
        background: {BG_CARD};
        border: 1px solid {BORDER};
        color: {TEXT_PRIMARY};
        box-shadow: none;
        white-space: nowrap;
        transition: all 100ms ease-out;
    }}
    .st-key-homeTextButton button:hover {{
        background: {PRIMARY};
        border-color: {PRIMARY};
        color: #FFFFFF;
    }}
    /* Mobile: shrink the mark and hide the tagline so the row still fits
       on one line without overflow. */
    @media (max-width: 480px) {{
        .home-logo-mark {{
            width: 34px;
            height: 34px;
        }}
        .home-logo-name {{
            font-size: 14px;
        }}
        .home-logo-tagline {{
            display: none;
        }}
        .st-key-homeTextButton button {{
            font-size: 12px;
            padding: 6px 12px;
        }}
    }}

    /* ═══════════════════════════════════════════════════════════
       ABOUT PAGE — themed content blocks
       ═══════════════════════════════════════════════════════════ */
    .about-section {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 20px;
    }}
    .about-section h3 {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 1.375rem;
        font-weight: 600;
        letter-spacing: -0.25px;
        color: {TEXT_PRIMARY};
        margin: 0 0 6px 0;
    }}
    .about-section .about-lead {{
        font-family: 'Commissioner', sans-serif;
        font-size: 15px;
        line-height: 1.7;
        color: {TEXT_SECONDARY};
        margin: 0 0 16px 0;
    }}
    .about-eyebrow {{
        color: {ACCENT};
        text-transform: uppercase;
        letter-spacing: 3px;
        font-size: 11px;
        font-weight: 600;
        font-family: 'Commissioner', sans-serif;
        margin-bottom: 4px;
    }}
    /* Module detail cards */
    .about-module {{
        background: {BG_CARD};
        border: 1px solid {BORDER};
        border-left: 4px solid {PRIMARY};
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 14px;
    }}
    .about-module-title {{
        font-family: 'Schibsted Grotesk', sans-serif;
        font-size: 17px;
        font-weight: 600;
        color: {TEXT_PRIMARY};
        letter-spacing: -0.25px;
        margin: 0 0 6px 0;
    }}
    .about-module-desc {{
        font-family: 'Commissioner', sans-serif;
        font-size: 14px;
        line-height: 1.65;
        color: {TEXT_SECONDARY};
        margin: 0;
    }}
    .about-module-desc strong {{
        color: {TEXT_PRIMARY};
        font-weight: 600;
    }}
    /* Build-step list */
    .about-steps {{
        list-style: none;
        counter-reset: step;
        padding: 0;
        margin: 0;
    }}
    .about-steps li {{
        position: relative;
        padding: 10px 0 10px 44px;
        font-family: 'Commissioner', sans-serif;
        font-size: 14px;
        line-height: 1.6;
        color: {TEXT_SECONDARY};
        border-bottom: 1px solid {BORDER};
    }}
    .about-steps li:last-child {{
        border-bottom: none;
    }}
    .about-steps li::before {{
        content: counter(step);
        counter-increment: step;
        position: absolute;
        left: 0;
        top: 10px;
        width: 28px;
        height: 28px;
        border-radius: 9999px;
        background: {PRIMARY};
        color: #FFFFFF;
        font-family: 'Spline Sans Mono', monospace;
        font-size: 12px;
        font-weight: 600;
        display: flex;
        align-items: center;
        justify-content: center;
    }}
    .about-steps li strong {{
        color: {TEXT_PRIMARY};
        font-weight: 600;
    }}
    /* Tech chips */
    .about-chips {{
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 6px;
    }}
    .about-chip {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 12px;
        border-radius: 9999px;
        background: {BG_CARD_HOVER};
        border: 1px solid {BORDER};
        color: {TEXT_PRIMARY};
        font-family: 'Commissioner', sans-serif;
        font-size: 12px;
        font-weight: 500;
    }}
    .about-chip .about-chip-dot {{
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: {ACCENT};
        flex-shrink: 0;
    }}
    /* Limitation cards */
    .about-limit {{
        background: {WARNING_CONTAINER};
        border: 1px solid {WARNING};
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 10px;
    }}
    .about-limit-title {{
        font-family: 'Commissioner', sans-serif;
        font-size: 14px;
        font-weight: 600;
        color: {ON_WARNING_CONTAINER};
        margin: 0 0 3px 0;
    }}
    .about-limit-desc {{
        font-family: 'Commissioner', sans-serif;
        font-size: 13px;
        line-height: 1.6;
        color: {ON_WARNING_CONTAINER};
        margin: 0;
        opacity: 0.9;
    }}
    </style>
    """,
        unsafe_allow_html=True,
    )


def sidebar_nav(pages, current_page):
    """Render the persistent sidebar with logo, nav, and session counter."""
    import base64

    # Use the clean circular mark (not the full banner) for the sidebar.
    mark_path = os.path.join(os.path.dirname(__file__), "assets", "logo-mark.svg")
    logo_html = ""
    if os.path.exists(mark_path):
        data = base64.b64encode(open(mark_path, "rb").read()).decode()
        logo_html = f'<img src="data:image/svg+xml;base64,{data}" alt="TRUTHSCAN">'
    else:
        logo_html = f'<div style="width:44px;height:44px;border-radius:50%;background:{PRIMARY};display:flex;align-items:center;justify-content:center;color:white;font-weight:700;font-size:18px;">T</div>'

    st.sidebar.markdown(
        f"""
        <div class="sidebar-logo">
            {logo_html}
            <div class="sidebar-logo-text">
                <span class="sidebar-logo-name">TRUTHSCAN</span>
                <span class="sidebar-logo-tagline">See it. Scan it. Verify it.</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Navigation radio
    selected = st.sidebar.radio(
        "Navigation",
        pages,
        index=pages.index(current_page) if current_page in pages else 0,
        label_visibility="collapsed",
    )

    st.sidebar.divider()

    # Session results counter
    result_count = len(st.session_state.get("results", []))
    st.sidebar.markdown(
        f"""
        <div class="session-counter">
            <span class="session-counter-label">Session results</span>
            <span class="session-counter-badge">{result_count}</span>
        </div>
        <div style="margin-top:16px;font-size:11px;color:{TEXT_MUTED};line-height:1.5;">
            Educational deepfake screening demonstration.<br>
            MES College of Engineering, Kuttippuram<br>
            CLICK District Conclave, 11 Dec 2026
        </div>
        """,
        unsafe_allow_html=True,
    )

    return selected


def _logo_src():
    """Return a base64 data URI for the circular logo mark (logo-mark.svg)."""
    import base64

    logo_path = os.path.join(os.path.dirname(__file__), "assets", "logo-mark.svg")
    if not os.path.exists(logo_path):
        return None
    data = base64.b64encode(open(logo_path, "rb").read()).decode()
    return f"data:image/svg+xml;base64,{data}"


def hero_header(title, subtitle="", tagline=""):
    html = f'<div style="padding: 20px 0;"><div class="hero-title">{title}</div>'
    if subtitle:
        html += f'<div class="hero-subtitle">{subtitle}</div>'
    if tagline:
        html += f'<div style="margin-top: 8px; font-style: italic; color: {TEXT_MUTED};">{tagline}</div>'
    html += '<div class="hero-divider"></div></div>'
    st.markdown(html, unsafe_allow_html=True)


def hero_header_with_logo(title, subtitle="", tagline="", logo_align="right"):
    """Home hero: the big title with the logo mark sitting right beside it.

    The circular mark is rendered inline immediately to the right of the
    ``TRUTHSCAN`` heading. The subtitle, tagline and divider stay below.
    """
    logo_src = _logo_src()
    logo_html = (
        f'<img class="hero-logo" src="{logo_src}" alt="TRUTHSCAN logo">'
        if logo_src
        else ""
    )
    html = f"""
    <div class="hero-with-logo">
        <div class="hero-title-row">
            <span class="hero-title">{title}</span>
            {logo_html}
        </div>
        <div class="hero-subtitle">{subtitle}</div>
        <div class="hero-tagline">{tagline}</div>
        <div class="hero-divider"></div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def page_header(eyebrow, title, subtitle):
    st.markdown(
        f"""
        <div class="ts-eyebrow">{eyebrow}</div>
        <div class="ts-page-title">{title}</div>
        <div class="ts-page-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True,
    )


def module_card(col, icon, title, description, key, page_name=None):
    """Card with icon, title, description, and an open-module button."""
    import base64

    with col:
        icon_path = os.path.join(os.path.dirname(__file__), "assets", icon)
        icon_html = ""
        if os.path.exists(icon_path):
            data = base64.b64encode(open(icon_path, "rb").read()).decode()
            mime = "image/svg+xml" if icon_path.endswith(".svg") else "image/png"
            icon_html = f'<img src="data:{mime};base64,{data}" alt="{title}">'
        st.markdown(
            f'<div class="module-card">{icon_html}'
            f'<div class="module-card-title">{title}</div>'
            f'<div class="module-card-desc">{description}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
        if st.button("Open module", key=key, width="stretch", type="primary"):
            st.session_state.page_override = page_name or title
            st.rerun()


def home_logo(show_home_button=True):
    """Top bar: the TRUTHSCAN logo mark, right-aligned on module pages.

    No "Home" button is shown — the sidebar navigation handles returning home.
    ``show_home_button`` is kept for backward compatibility but is ignored.
    """
    # Use the correct circular logo mark (logo-mark.svg) everywhere.
    logo_src = _logo_src()

    st.markdown(
        f"""
        <div class="home-logo-banner home-logo-right" title="TRUTHSCAN">
            <img src="{logo_src}" alt="TRUTHSCAN">
        </div>
        """,
        unsafe_allow_html=True,
    )
