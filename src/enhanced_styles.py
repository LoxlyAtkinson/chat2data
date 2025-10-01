"""
Enhanced CSS Styles for Chat2Data
Based on Sequential Thinking + Playwright browser testing
Fixes: 12px text, 28px buttons, insufficient padding, poor contrast
"""

ENHANCED_CSS = """
<style>
    /* ========================================
       GLOBAL IMPROVEMENTS
       Based on Playwright testing 2025-09-30
       ======================================== */

    /* Dark theme base */
    .stApp {
        background-color: #020617;
        font-size: 16px;
    }

    /* Sidebar improvements */
    [data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
        font-size: 16px;
    }

    [data-testid="stSidebar"] a {
        padding: 8px 16px;
        border-radius: 6px;
        font-size: 16px;
        transition: background-color 0.2s;
    }

    [data-testid="stSidebar"] a:hover {
        background-color: rgba(6, 182, 212, 0.1);
    }

    /* ========================================
       TYPOGRAPHY IMPROVEMENTS
       Fix: 12px text → 14px minimum
       ======================================== */

    h1 {
        color: #ffffff;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 1rem;
        line-height: 1.2;
    }

    h2 {
        color: #ffffff;
        font-weight: 600;
        font-size: 2rem;
        margin-bottom: 0.75rem;
        line-height: 1.3;
    }

    h3 {
        color: #f8fafc;
        font-weight: 600;
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
        line-height: 1.4;
    }

    /* Body text - increased from 16px, line-height 1.7 */
    p, li, span, div {
        color: #cbd5e1;
        line-height: 1.7;
        font-size: 1rem;
    }

    /* Ensure no text below 14px */
    small, .small-text {
        font-size: 14px !important;
    }

    /* Links - better visibility */
    a {
        color: #22d3ee;
        text-decoration: none;
        transition: color 0.2s;
    }

    a:hover {
        color: #67e8f9;
        text-decoration: underline;
    }

    /* ========================================
       BUTTON IMPROVEMENTS
       Fix: 28px height → 44px (accessibility)
       Fix: 0px padding → 12px 24px
       Fix: 14px text → 16px
       ======================================== */

    .stButton > button {
        background-color: #06b6d4;
        color: #ffffff !important;
        border-radius: 0.5rem;
        font-weight: 600;
        border: none;
        min-height: 44px !important;
        padding: 12px 24px !important;
        font-size: 16px !important;
        transition: all 0.2s;
        cursor: pointer;
    }

    .stButton > button:hover {
        background-color: #0891b2;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.3);
    }

    .stButton > button:active {
        transform: translateY(0);
    }

    /* Secondary buttons */
    .stButton > button[kind="secondary"] {
        background-color: transparent;
        border: 1px solid #334155;
        color: #cbd5e1 !important;
    }

    .stButton > button[kind="secondary"]:hover {
        background-color: rgba(51, 65, 85, 0.3);
        border-color: #475569;
    }

    /* ========================================
       INPUT FIELD IMPROVEMENTS
       Fix: 38px height → 44px
       Fix: Invisible borders → visible
       Fix: Poor contrast → better background
       ======================================== */

    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select,
    .stNumberInput > div > div > input {
        background-color: rgba(15, 23, 42, 0.5) !important;
        border: 1px solid #334155 !important;
        border-radius: 6px !important;
        color: #f1f5f9 !important;
        font-size: 16px !important;
        min-height: 44px !important;
        padding: 12px !important;
        transition: all 0.2s;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stSelectbox > div > div > select:focus,
    .stNumberInput > div > div > input:focus {
        border-color: #06b6d4 !important;
        outline: 2px solid rgba(6, 182, 212, 0.2) !important;
        background-color: rgba(15, 23, 42, 0.7) !important;
    }

    /* Input labels */
    .stTextInput > label,
    .stTextArea > label,
    .stSelectbox > label,
    .stNumberInput > label {
        color: #f1f5f9 !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        margin-bottom: 8px !important;
    }

    /* ========================================
       TAB IMPROVEMENTS
       Better visibility and spacing
       ======================================== */

    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        border-bottom: 2px solid #1e293b;
    }

    .stTabs [data-baseweb="tab"] {
        font-size: 16px !important;
        font-weight: 500 !important;
        padding: 12px 16px !important;
        color: #94a3b8;
        transition: color 0.2s;
    }

    .stTabs [data-baseweb="tab"]:hover {
        color: #cbd5e1;
    }

    .stTabs [aria-selected="true"] {
        color: #06b6d4 !important;
        border-bottom: 2px solid #06b6d4;
    }

    /* ========================================
       ALERT/MESSAGE IMPROVEMENTS
       Better padding and visibility
       ======================================== */

    .stAlert {
        padding: 16px !important;
        border-radius: 8px !important;
        font-size: 16px !important;
        line-height: 1.6 !important;
    }

    .stSuccess {
        background-color: rgba(16, 185, 129, 0.1);
        border-left: 4px solid #10b981;
    }

    .stWarning {
        background-color: rgba(245, 158, 11, 0.1);
        border-left: 4px solid #f59e0b;
    }

    .stError {
        background-color: rgba(239, 68, 68, 0.1);
        border-left: 4px solid #ef4444;
    }

    .stInfo {
        background-color: rgba(59, 130, 246, 0.1);
        border-left: 4px solid #3b82f6;
    }

    /* ========================================
       TABLE IMPROVEMENTS
       Better spacing and readability
       ======================================== */

    table {
        font-size: 15px;
    }

    thead {
        background-color: #1e293b;
        font-weight: 600;
    }

    thead th {
        padding: 12px !important;
        color: #f1f5f9 !important;
    }

    tbody td {
        padding: 10px !important;
        border-bottom: 1px solid #1e293b;
    }

    tbody tr:hover {
        background-color: rgba(30, 41, 59, 0.3);
    }

    /* ========================================
       METRIC IMPROVEMENTS
       Better visibility
       ======================================== */

    .stMetric {
        font-size: 18px;
        padding: 12px;
    }

    .stMetric label {
        font-size: 14px !important;
        font-weight: 500 !important;
        color: #94a3b8 !important;
    }

    .stMetric [data-testid="stMetricValue"] {
        font-size: 24px !important;
        font-weight: 600 !important;
        color: #f1f5f9 !important;
    }

    /* ========================================
       CARD STYLES
       More spacing and hover effects
       ======================================== */

    .feature-card {
        background-color: #0f172a;
        border: 1px solid #1e293b;
        border-radius: 1rem;
        padding: 2rem;
        margin: 1.5rem 0;
        transition: all 0.2s;
    }

    .feature-card:hover {
        border-color: #334155;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }

    .feature-card h3 {
        margin-bottom: 1rem;
        color: #ffffff;
    }

    .feature-card p {
        font-size: 1rem;
        line-height: 1.7;
        color: #cbd5e1;
    }

    /* ========================================
       CHECKBOX AND RADIO IMPROVEMENTS
       Better sizing for touch targets
       ======================================== */

    .stCheckbox, .stRadio {
        font-size: 16px;
    }

    .stCheckbox > label,
    .stRadio > label {
        min-height: 44px;
        display: flex;
        align-items: center;
        padding: 8px 0;
    }

    /* ========================================
       CODE BLOCK IMPROVEMENTS
       Better visibility
       ======================================== */

    code {
        background-color: #1e293b;
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 14px;
        color: #22d3ee;
    }

    pre {
        background-color: #1e293b;
        padding: 16px;
        border-radius: 8px;
        overflow-x: auto;
    }

    pre code {
        background: transparent;
        padding: 0;
    }

    /* ========================================
       ACCESSIBILITY IMPROVEMENTS
       Focus indicators and touch targets
       ======================================== */

    *:focus-visible {
        outline: 2px solid #06b6d4;
        outline-offset: 2px;
    }

    /* Minimum touch target size */
    button, a, input, select, textarea {
        min-height: 44px;
        min-width: 44px;
    }

    /* ========================================
       UTILITY CLASSES
       ======================================== */

    .accent-cyan { color: #06b6d4; }
    .accent-emerald { color: #10b981; }
    .accent-amber { color: #f59e0b; }
    .accent-red { color: #ef4444; }
    .accent-blue { color: #3b82f6; }

    /* Text utilities */
    .text-white { color: #ffffff; }
    .text-muted { color: #94a3b8; }
    .text-dim { color: #64748b; }

    /* Spacing utilities */
    .mt-1 { margin-top: 0.5rem; }
    .mt-2 { margin-top: 1rem; }
    .mt-3 { margin-top: 1.5rem; }
    .mb-1 { margin-bottom: 0.5rem; }
    .mb-2 { margin-bottom: 1rem; }
    .mb-3 { margin-bottom: 1.5rem; }
</style>
"""

def apply_enhanced_styles():
    """Apply enhanced CSS styles to Streamlit app"""
    import streamlit as st
    st.markdown(ENHANCED_CSS, unsafe_allow_html=True)