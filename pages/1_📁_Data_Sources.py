"""
Data Sources Page - File scanning and selection
Based on DatabaseChatApp.Web design
"""

import streamlit as st
import sys
import os
from pathlib import Path
from typing import List, Dict
import pandas as pd

# Add src to path for UI components
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.ui.components import load_css, render_header
from src.dbisam_detector import scan_for_dbisam, get_dbisam_driver_info, DBISamDetector
from src.dbisam_converter import convert_dbisam_to_sqlite, check_conversion_capability

st.set_page_config(
    page_title="Data Sources - Chat2Data",
    page_icon="📁",
    layout="wide"
)

# Load custom CSS
load_css()

# Initialize session state
if 'selected_files' not in st.session_state:
    st.session_state.selected_files = {}
if 'scans' not in st.session_state:
    st.session_state.scans = []
if 'recent_paths' not in st.session_state:
    st.session_state.recent_paths = []
if 'dbisam_scans' not in st.session_state:
    st.session_state.dbisam_scans = []
if 'dbisam_conversions' not in st.session_state:
    st.session_state.dbisam_conversions = {}

def scan_folder(folder_path: str, recursive: bool = False, file_types: List[str] = None) -> List[Dict]:
    """Scan folder for data files"""
    if file_types is None:
        file_types = ['.csv', '.xlsx', '.xls', '.db', '.sqlite', '.json', '.parquet']

    found_files = []
    path = Path(folder_path)

    if not path.exists():
        st.error(f"Path does not exist: {folder_path}")
        return []

    try:
        if recursive:
            files = path.rglob('*')
        else:
            files = path.glob('*')

        for file in files:
            if file.is_file() and file.suffix.lower() in file_types:
                file_info = {
                    'path': str(file),
                    'name': file.name,
                    'type': file.suffix[1:].upper(),
                    'size': file.stat().st_size,
                    'size_mb': round(file.stat().st_size / (1024 * 1024), 2),
                    'modified': file.stat().st_mtime
                }
                found_files.append(file_info)

        return found_files
    except Exception as e:
        st.error(f"Error scanning folder: {str(e)}")
        return []

def format_file_size(size_bytes: int) -> str:
    """Format file size"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"

# Header with new UI system
render_header(
    title="Data Sources",
    subtitle="Scan folders and select data files to analyze",
    icon="📁"
)

# Tab navigation
tab1, tab2, tab3 = st.tabs([
    f"📊 Data Scans ({len(st.session_state.scans)})",
    f"🗄️ DBISam Databases ({len(st.session_state.dbisam_scans)})",
    f"✅ Selected Data ({len(st.session_state.selected_files)})"
])

with tab1:
    # Scan Form with glass effect
    st.markdown('<div class="card-glass fade-in" style="padding: 2rem; margin-bottom: 2rem;">', unsafe_allow_html=True)
    st.markdown("### 🔍 Scan for Data Files")

    col1, col2 = st.columns([3, 1])

    with col1:
        folder_path = st.text_input(
            "Folder Path",
            placeholder="Enter folder path to scan...",
            help="Enter the full path to the folder you want to scan",
            key="folder_path_input"
        )

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Spacing
        recursive = st.checkbox("Recursive scan", value=False, help="Include subfolders")

    # File type filters with badges
    st.markdown("**File Types to Include:**")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        csv_filter = st.checkbox("📄 CSV", value=True)
        excel_filter = st.checkbox("📊 Excel", value=True)
    with col2:
        sqlite_filter = st.checkbox("🗄️ SQLite", value=True)
        json_filter = st.checkbox("📋 JSON", value=True)
    with col3:
        parquet_filter = st.checkbox("📦 Parquet", value=False)
    with col4:
        pass  # Reserved

    file_types = []
    if csv_filter: file_types.append('.csv')
    if excel_filter: file_types.extend(['.xlsx', '.xls'])
    if sqlite_filter: file_types.extend(['.db', '.sqlite'])
    if json_filter: file_types.append('.json')
    if parquet_filter: file_types.append('.parquet')

    # Recent paths
    if st.session_state.recent_paths:
        st.markdown("**Recent Paths:**")
        recent_col1, recent_col2, recent_col3 = st.columns([2, 2, 2])
        for idx, path in enumerate(st.session_state.recent_paths[:3]):
            with [recent_col1, recent_col2, recent_col3][idx]:
                if st.button(f"📂 {Path(path).name}", key=f"recent_{idx}"):
                    st.session_state.folder_path_input = path
                    st.rerun()

    # Scan button
    if st.button("🔍 Scan Now", type="primary", use_container_width=True):
        if not folder_path:
            st.error("Please enter a folder path")
        else:
            with st.spinner("Scanning folder..."):
                found_files = scan_folder(folder_path, recursive, file_types)

                if found_files:
                    # Add to scans
                    scan_result = {
                        'path': folder_path,
                        'files': found_files,
                        'timestamp': pd.Timestamp.now()
                    }
                    st.session_state.scans.insert(0, scan_result)

                    # Add to recent paths
                    if folder_path not in st.session_state.recent_paths:
                        st.session_state.recent_paths.insert(0, folder_path)
                        if len(st.session_state.recent_paths) > 5:
                            st.session_state.recent_paths = st.session_state.recent_paths[:5]

                    st.success(f"✅ Found {len(found_files)} files!")
                    st.rerun()
                else:
                    st.warning("No matching files found")

    st.markdown('</div>', unsafe_allow_html=True)  # Close glass card
    st.markdown("---")

    # Scan Results
    if st.session_state.scans:
        st.markdown("### 📊 Scan Results")

        for scan_idx, scan in enumerate(st.session_state.scans):
            with st.expander(
                f"📂 {scan['path']} - {len(scan['files'])} files - {scan['timestamp'].strftime('%Y-%m-%d %H:%M')}",
                expanded=(scan_idx == 0)
            ):
                # Display files with enhanced cards
                for file_idx, file in enumerate(scan['files']):
                    st.markdown(f'''
                    <div class="card-glass slide-in-up stagger-{min(file_idx % 3, 2)}" style="padding: 1rem; margin-bottom: 0.75rem;">
                    ''', unsafe_allow_html=True)

                    col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

                    with col1:
                        file_key = file['path']
                        is_selected = file_key in st.session_state.selected_files

                        checkbox = st.checkbox(
                            f"**{file['name']}**",
                            value=is_selected,
                            key=f"file_{scan_idx}_{file['name']}"
                        )

                        if checkbox and not is_selected:
                            st.session_state.selected_files[file_key] = file
                        elif not checkbox and is_selected:
                            del st.session_state.selected_files[file_key]

                    with col2:
                        st.markdown(f"<span class='badge badge-info'>{file['type']}</span>", unsafe_allow_html=True)

                    with col3:
                        st.markdown(f"<span style='color: #94a3b8;'>{format_file_size(file['size'])}</span>", unsafe_allow_html=True)

                    with col4:
                        if st.button("👁️", key=f"preview_{scan_idx}_{file['name']}", help="Preview"):
                            st.info(f"Preview: {file['path']}")

                    st.markdown('</div>', unsafe_allow_html=True)

                # Bulk actions for this scan
                if scan['files']:
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("✅ Select All", key=f"select_all_{scan_idx}"):
                            for file in scan['files']:
                                st.session_state.selected_files[file['path']] = file
                            st.rerun()
                    with col2:
                        if st.button("❌ Deselect All", key=f"deselect_all_{scan_idx}"):
                            for file in scan['files']:
                                if file['path'] in st.session_state.selected_files:
                                    del st.session_state.selected_files[file['path']]
                            st.rerun()
    else:
        # Enhanced empty state
        st.markdown('''
        <div class="card-glass fade-in" style="padding: 3rem; text-align: center;">
            <div style="font-size: 4rem; margin-bottom: 1rem;">📂</div>
            <h3 style="color: white; margin-bottom: 0.5rem;">No Scans Yet</h3>
            <p style="color: #94a3b8; font-size: 1.1rem;">
                Enter a folder path above and click 'Scan Now' to find data files
            </p>
        </div>
        ''', unsafe_allow_html=True)

with tab2:
    # Selected Data View
    st.markdown("### 🗂️ Selected Data Sources")

    if not st.session_state.selected_files:
        # Enhanced empty state for selected files
        st.markdown('''
        <div class="card-glass fade-in" style="padding: 3rem; text-align: center;">
            <div style="font-size: 4rem; margin-bottom: 1rem;">📁</div>
            <h3 style="color: white; margin-bottom: 0.5rem;">No Files Selected</h3>
            <p style="color: #94a3b8; font-size: 1.1rem; margin-bottom: 1.5rem;">
                Go to 'Data Scans' tab to select files for analysis
            </p>
        </div>
        ''', unsafe_allow_html=True)

        if st.button("← Back to Scans"):
            st.rerun()
    else:
        # Summary
        st.markdown(f"**{len(st.session_state.selected_files)} files selected**")

        # Bulk actions
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🚀 Train on All", type="primary", use_container_width=True):
                st.success("Training initiated! (Feature coming soon)")
        with col2:
            if st.button("📤 Export Metadata", use_container_width=True):
                st.info("Export functionality coming soon")
        with col3:
            if st.button("🗑️ Clear All", use_container_width=True):
                st.session_state.selected_files = {}
                st.rerun()

        st.markdown("---")

        # Display selected files with glass effect
        for idx, (file_path, file_info) in enumerate(st.session_state.selected_files.items()):
            st.markdown(f'''
            <div class="card-glass slide-in-up stagger-{min(idx % 3, 2)}" style="padding: 1.5rem; margin-bottom: 1rem;">
            ''', unsafe_allow_html=True)

            col1, col2, col3 = st.columns([3, 1, 1])

            with col1:
                st.markdown(f"**{file_info['name']}**")
                st.caption(file_path)

            with col2:
                st.markdown(f"<span class='badge badge-success'>{file_info['type']}</span>", unsafe_allow_html=True)
                st.caption(format_file_size(file_info['size']))

            with col3:
                if st.button("🗑️", key=f"remove_{file_path}", help="Remove"):
                    del st.session_state.selected_files[file_path]
                    st.rerun()

            # Description
            description = st.text_input(
                "Description (optional)",
                key=f"desc_{file_path}",
                placeholder="Add a description for this file..."
            )

            st.markdown('</div>', unsafe_allow_html=True)

# Sidebar with enhanced stat cards
with st.sidebar:
    st.markdown("### 📊 Statistics")

    # Use stat card component
    from src.ui.components import render_stat_card

    st.markdown(render_stat_card("Total Scans", str(len(st.session_state.scans)), icon="🔍"), unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(render_stat_card("Selected Files", str(len(st.session_state.selected_files)), icon="📁"), unsafe_allow_html=True)

    if st.session_state.selected_files:
        total_size = sum(f['size'] for f in st.session_state.selected_files.values())
        st.metric("Total Size", format_file_size(total_size))