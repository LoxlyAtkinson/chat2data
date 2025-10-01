"""
Test UI Component Loading
Verify that CSS files load correctly and components render
"""

import sys
from pathlib import Path

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.ui.components import load_css, render_header, render_stat_card

print("="*80)
print("UI COMPONENT LOADING TEST")
print("="*80)

# Test 1: Import successful
print("\n[TEST 1] Import components module")
print("  ✅ PASS: Components imported successfully")

# Test 2: Check CSS files exist
print("\n[TEST 2] Check CSS files exist")
assets_dir = Path(__file__).parent / "assets"
css_files = ["styles.css", "animations.css", "components.css"]

for css_file in css_files:
    css_path = assets_dir / css_file
    if css_path.exists():
        size = css_path.stat().st_size
        print(f"  ✅ {css_file} exists ({size} bytes)")
    else:
        print(f"  ❌ {css_file} NOT FOUND")
        sys.exit(1)

# Test 3: Try to render components (without Streamlit, just check for errors)
print("\n[TEST 3] Test component functions")
try:
    # render_header should work (returns None)
    header_result = render_header("Test Title", "Test Subtitle", "🚀")
    print("  ✅ render_header() executes without error")
except Exception as e:
    print(f"  ❌ render_header() failed: {e}")
    sys.exit(1)

try:
    # render_stat_card should return HTML string
    stat_html = render_stat_card("Test Metric", "123", "+5%", "📊")
    if stat_html and "<div class=\"stat-card\">" in stat_html:
        print("  ✅ render_stat_card() returns valid HTML")
    else:
        print(f"  ❌ render_stat_card() returned: {stat_html}")
        sys.exit(1)
except Exception as e:
    print(f"  ❌ render_stat_card() failed: {e}")
    sys.exit(1)

print("\n" + "="*80)
print("UI COMPONENT LOADING TEST: ALL TESTS PASSED ✅")
print("="*80)
print("\nConclusion: UI components are ready to use in Streamlit app.py")
print("Next step: Update app.py to use load_css() and new components")
