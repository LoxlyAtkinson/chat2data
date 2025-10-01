"""
UI Components for Chat2Data
Reusable component functions that wrap Streamlit widgets with custom styling
"""

import streamlit as st
from pathlib import Path


def load_css():
    """
    Load all CSS files from the assets directory.
    Should be called once at the top of each page.
    """
    # Get the project root directory
    project_root = Path(__file__).parent.parent.parent
    assets_dir = project_root / "assets"

    # List of CSS files to load in order
    css_files = [
        "styles.css",
        "animations.css",
        "components.css"
    ]

    # Load and inject each CSS file
    for css_file in css_files:
        css_path = assets_dir / css_file
        if css_path.exists():
            with open(css_path, 'r', encoding='utf-8') as f:
                css_content = f.read()
                st.markdown(f'<style>{css_content}</style>', unsafe_allow_html=True)
        else:
            st.warning(f"CSS file not found: {css_path}")


def render_header(title, subtitle=None, icon=None):
    """
    Render a consistent page header with title, subtitle, and optional icon.

    Args:
        title: Main page title
        subtitle: Optional subtitle/description
        icon: Optional emoji icon

    Returns:
        None (renders directly to Streamlit)
    """
    icon_html = f'<span style="margin-right: 0.5rem;">{icon}</span>' if icon else ''
    subtitle_html = f'<p class="page-subtitle">{subtitle}</p>' if subtitle else ''

    header_html = f'''
    <div class="page-header">
        <h1 class="page-title">{icon_html}{title}</h1>
        {subtitle_html}
    </div>
    '''

    st.markdown(header_html, unsafe_allow_html=True)


def render_stat_card(label, value, trend=None, icon=None):
    """
    Render a statistic card with label, value, and optional trend.

    Args:
        label: Stat label (e.g., "Total Queries")
        value: Stat value (e.g., "1,234")
        trend: Optional trend indicator ("+12%" or "-5%")
        icon: Optional emoji icon

    Returns:
        HTML string for the stat card
    """
    trend_class = ""
    trend_html = ""

    if trend:
        if trend.startswith("+"):
            trend_class = "up"
            trend_symbol = "↑"
        elif trend.startswith("-"):
            trend_class = "down"
            trend_symbol = "↓"
        else:
            trend_symbol = ""

        trend_html = f'<div class="stat-card-trend {trend_class}">{trend_symbol} {trend}</div>'

    icon_html = f'<span style="font-size: 1.5rem; margin-right: 0.5rem;">{icon}</span>' if icon else ''

    card_html = f'''
    <div class="stat-card">
        <div class="stat-card-label">{icon_html}{label}</div>
        <div class="stat-card-value">{value}</div>
        {trend_html}
    </div>
    '''

    return card_html
