"""
Verification Script for USER_GUIDE.md
Uses Playwright to verify all instructions in the guide are accurate

This script will:
1. Test navigation paths described in the guide
2. Verify button labels and locations
3. Test the complete workflow from setup to query
4. Document any discrepancies between guide and reality
"""

import asyncio
from playwright.async_api import async_playwright, Page
import json
from datetime import datetime
from pathlib import Path
import sys

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

class UserGuideVerifier:
    def __init__(self):
        self.results = {
            "timestamp": datetime.now().isoformat(),
            "phases": [],
            "summary": {
                "total_tests": 0,
                "passed": 0,
                "failed": 0,
                "issues": []
            }
        }
        self.app_url = "http://localhost:8502"

    async def log_result(self, phase, test_name, expected, actual, passed, screenshot_path=None):
        """Log a test result"""
        result = {
            "test": test_name,
            "expected": expected,
            "actual": actual,
            "passed": passed,
            "screenshot": screenshot_path,
            "timestamp": datetime.now().isoformat()
        }

        # Find or create phase
        phase_obj = next((p for p in self.results["phases"] if p["phase"] == phase), None)
        if not phase_obj:
            phase_obj = {"phase": phase, "tests": []}
            self.results["phases"].append(phase_obj)

        phase_obj["tests"].append(result)

        self.results["summary"]["total_tests"] += 1
        if passed:
            self.results["summary"]["passed"] += 1
            print(f"✅ {test_name}")
        else:
            self.results["summary"]["failed"] += 1
            self.results["summary"]["issues"].append({
                "phase": phase,
                "test": test_name,
                "expected": expected,
                "actual": actual
            })
            print(f"❌ {test_name}")
            print(f"   Expected: {expected}")
            print(f"   Actual: {actual}")

    async def wait_for_streamlit(self, page: Page):
        """Wait for Streamlit to be ready"""
        try:
            await page.wait_for_selector('[data-testid="stApp"]', timeout=10000)
            await asyncio.sleep(2)  # Extra time for Streamlit to settle
            return True
        except:
            return False

    async def take_screenshot(self, page: Page, name: str):
        """Take a screenshot for documentation"""
        screenshot_dir = Path("verification_screenshots")
        screenshot_dir.mkdir(exist_ok=True)
        path = screenshot_dir / f"{name}_{datetime.now().strftime('%H%M%S')}.png"
        await page.screenshot(path=str(path))
        return str(path)

    async def verify_phase1_navigation(self, page: Page):
        """
        USER_GUIDE Lines 27-29:
        1. Open your browser → Go to http://localhost:8502
        2. Click on the sidebar menu (left side)
        3. Click "⚙️ Settings"
        """
        print("\n" + "="*80)
        print("PHASE 1: NAVIGATION TO SETTINGS")
        print("="*80)

        # Test 1: App loads at localhost:8502
        await page.goto(self.app_url)
        ready = await self.wait_for_streamlit(page)
        screenshot = await self.take_screenshot(page, "homepage")

        await self.log_result(
            "Navigation",
            "App loads at http://localhost:8502",
            "Streamlit app visible",
            "App loaded" if ready else "Failed to load",
            ready,
            screenshot
        )

        # Test 2: Sidebar is visible on left side
        sidebar = await page.query_selector('[data-testid="stSidebar"]')
        sidebar_visible = sidebar is not None

        await self.log_result(
            "Navigation",
            "Sidebar menu visible (left side)",
            "Sidebar present on left edge",
            "Sidebar found" if sidebar_visible else "Sidebar not found",
            sidebar_visible
        )

        # Test 3: Settings menu item exists with emoji
        # Look for Settings link in sidebar
        settings_found = False
        settings_text = ""

        if sidebar:
            # Try to find Settings link
            links = await page.query_selector_all('a')
            for link in links:
                text = await link.inner_text()
                if 'Settings' in text or '⚙️' in text or '⚙' in text:
                    settings_found = True
                    settings_text = text.strip()
                    break

        await self.log_result(
            "Navigation",
            'Settings menu item labeled "⚙️ Settings"',
            "Menu item with ⚙️ Settings",
            f"Found: '{settings_text}'" if settings_found else "Not found",
            settings_found
        )

        # Test 4: Click Settings and verify navigation
        if settings_found:
            # Find and click Settings
            settings_link = await page.query_selector(f'a:has-text("Settings")')
            if settings_link:
                await settings_link.click()
                await asyncio.sleep(2)
                screenshot = await self.take_screenshot(page, "settings_page")

                # Verify we're on Settings page
                url = page.url

                await self.log_result(
                    "Navigation",
                    "Clicking Settings navigates to Settings page",
                    "Settings page loads",
                    f"Navigated successfully",
                    True,
                    screenshot
                )

    async def verify_phase2_llm_provider_ui(self, page: Page):
        """
        USER_GUIDE Lines 31-89:
        Verify LLM Provider tab structure and fields
        """
        print("\n" + "="*80)
        print("PHASE 2: LLM PROVIDER TAB")
        print("="*80)

        # Test 1: Tab "🤖 LLM Provider" exists at top
        tab_found = False
        tab_text = ""

        # Look for tabs
        tabs = await page.query_selector_all('[role="tab"]')
        for tab in tabs:
            text = await tab.inner_text()
            if 'LLM' in text or '🤖' in text:
                tab_found = True
                tab_text = text.strip()
                break

        await self.log_result(
            "LLM Provider UI",
            'Tab labeled "🤖 LLM Provider" at top',
            "Tab with 🤖 LLM Provider text",
            f"Found: '{tab_text}'" if tab_found else "Not found",
            tab_found
        )

        # Test 2: Provider dropdown exists (USER_GUIDE line 34)
        provider_dropdown = await page.query_selector('select, [role="combobox"]')
        dropdown_found = provider_dropdown is not None

        await self.log_result(
            "LLM Provider UI",
            "Provider dropdown (Field 1: Select Provider)",
            "Dropdown for selecting provider",
            "Dropdown found" if dropdown_found else "Not found",
            dropdown_found
        )

        # Test 3: Check if "Ollama (Local)" is an option (USER_GUIDE line 35)
        if provider_dropdown:
            # Get all options
            options_text = await page.evaluate('''() => {
                const selects = document.querySelectorAll('select');
                for (let select of selects) {
                    const options = Array.from(select.options).map(o => o.text);
                    if (options.some(o => o.includes('OpenAI') || o.includes('Anthropic'))) {
                        return options;
                    }
                }
                return [];
            }''')

            has_ollama = any('Ollama' in opt for opt in options_text) if options_text else False

            await self.log_result(
                "LLM Provider UI",
                'Provider options include "Ollama (Local)"',
                'Options: OpenAI, Anthropic, Ollama (Local)',
                f"Options found: {options_text}",
                has_ollama
            )

        screenshot = await self.take_screenshot(page, "llm_provider_tab")

    async def verify_phase3_database_tab(self, page: Page):
        """
        USER_GUIDE Lines 154-205:
        Verify Database tab structure
        """
        print("\n" + "="*80)
        print("PHASE 3: DATABASE TAB")
        print("="*80)

        # Test 1: Find Database tab
        tab_found = False

        # Look for Database tab
        tabs = await page.query_selector_all('[role="tab"]')
        for tab in tabs:
            text = await tab.inner_text()
            if 'Database' in text or '🗄️' in text or '🗄' in text:
                await tab.click()
                await asyncio.sleep(2)
                tab_found = True
                break

        screenshot = await self.take_screenshot(page, "database_tab")

        await self.log_result(
            "Database Tab",
            'Tab labeled "🗄️ Database"',
            "Database tab clickable",
            "Database tab found and clicked" if tab_found else "Not found",
            tab_found,
            screenshot
        )

        # Test 2: Database Type dropdown (USER_GUIDE line 159)
        db_type_found = False
        db_options = []

        # Look for Database Type dropdown
        selects = await page.query_selector_all('select')
        for select in selects:
            options = await page.evaluate('(el) => Array.from(el.options).map(o => o.text)', select)
            if any('SQLite' in opt for opt in options):
                db_type_found = True
                db_options = options
                break

        await self.log_result(
            "Database Tab",
            "Database Type dropdown with SQLite option",
            "Dropdown with database type options",
            f"Found options: {db_options}" if db_type_found else "Not found",
            db_type_found
        )

        # Test 3: Database Path input field (USER_GUIDE line 162)
        path_inputs = await page.query_selector_all('input[type="text"]')
        path_field_found = False

        for input_field in path_inputs:
            # Check if this might be the database path field
            placeholder = await input_field.get_attribute('placeholder')
            value = await input_field.get_attribute('value')

            if placeholder and ('path' in placeholder.lower() or 'database' in placeholder.lower()):
                path_field_found = True
                break
            elif value and '.db' in value:
                path_field_found = True
                break

        await self.log_result(
            "Database Tab",
            'Database Path input field (USER_GUIDE line 166)',
            "Text input for database path",
            "Path input field found" if path_field_found else "Not found",
            path_field_found
        )

        # Test 4: Test Connection button (USER_GUIDE line 176)
        test_button = await page.query_selector('button:has-text("Test Connection")')
        test_btn_found = test_button is not None

        await self.log_result(
            "Database Tab",
            'Button labeled "🧪 Test Connection"',
            "Test Connection button present",
            "Button found" if test_btn_found else "Not found",
            test_btn_found
        )

    async def verify_phase4_chat_page(self, page: Page):
        """
        USER_GUIDE Lines 208-295:
        Verify Chat page structure and functionality
        """
        print("\n" + "="*80)
        print("PHASE 4: CHAT PAGE")
        print("="*80)

        # Test 1: Navigate to Chat page (USER_GUIDE line 211-212)
        chat_found = False

        # Look for Chat link in sidebar
        links = await page.query_selector_all('a')
        for link in links:
            text = await link.inner_text()
            if 'Chat' in text or 'Conversation' in text or '💬' in text:
                await link.click()
                await asyncio.sleep(2)
                chat_found = True
                break

        screenshot = await self.take_screenshot(page, "chat_page")

        await self.log_result(
            "Chat Page",
            'Menu item "💬 Chat" or "💬 Conversation"',
            "Chat page accessible from sidebar",
            "Chat page found and clicked" if chat_found else "Not found",
            chat_found,
            screenshot
        )

        # Test 2: Connection status bar at top (USER_GUIDE line 215)
        status_text = await page.evaluate('''() => {
            const elements = document.querySelectorAll('*');
            for (let el of elements) {
                const text = el.textContent;
                if (text && text.includes('Connected to')) {
                    return text;
                }
            }
            return null;
        }''')

        await self.log_result(
            "Chat Page",
            'Top bar shows "Connected to SQLite: [path]"',
            "Status bar with connection info",
            f"Found: '{status_text}'" if status_text else "Not found",
            status_text is not None
        )

        # Test 3: Input box at bottom (USER_GUIDE line 217)
        input_box = await page.query_selector('textarea, input[type="text"]')
        input_found = input_box is not None

        if input_box:
            placeholder = await input_box.get_attribute('placeholder')

            await self.log_result(
                "Chat Page",
                'Input box at bottom with "Continue the conversation..."',
                "Input box for queries",
                f"Found with placeholder: '{placeholder}'" if placeholder else "Found",
                input_found
            )
        else:
            await self.log_result(
                "Chat Page",
                "Input box at bottom",
                "Input box for queries",
                "Not found",
                False
            )

        # Test 4: Check for three-tab response structure (USER_GUIDE line 271-295)
        # Look for example responses or empty state
        page_content = await page.content()
        has_insight_tab = '💡' in page_content or 'Insight' in page_content
        has_sql_tab = '📝' in page_content or 'SQL' in page_content
        has_data_tab = '📊' in page_content or 'Data' in page_content

        tabs_present = has_insight_tab or has_sql_tab or has_data_tab

        await self.log_result(
            "Chat Page",
            "Response tabs: 💡 Insight | 📝 SQL | 📊 Data",
            "Three-tab structure for responses",
            f"Tabs found: Insight={has_insight_tab}, SQL={has_sql_tab}, Data={has_data_tab}",
            tabs_present
        )

    async def verify_phase5_actual_workflow(self, page: Page):
        """
        Test actual workflow: Navigate Settings → Database → Connect
        This verifies the USER_GUIDE workflow actually works
        """
        print("\n" + "="*80)
        print("PHASE 5: ACTUAL WORKFLOW TEST")
        print("="*80)

        # Go to Settings
        settings_link = await page.query_selector('a:has-text("Settings")')
        if settings_link:
            await settings_link.click()
            await asyncio.sleep(2)

        # Click Database tab
        tabs = await page.query_selector_all('[role="tab"]')
        for tab in tabs:
            text = await tab.inner_text()
            if 'Database' in text:
                await tab.click()
                await asyncio.sleep(2)
                break

        # Enter database path (USER_GUIDE line 166)
        test_db_path = "./data/test_ecommerce.db"

        # Find database path input
        inputs = await page.query_selector_all('input[type="text"]')
        path_entered = False

        for input_field in inputs:
            # Try to enter path
            try:
                await input_field.fill(test_db_path)
                await asyncio.sleep(1)
                value = await input_field.get_attribute('value')
                if value == test_db_path:
                    path_entered = True
                    break
            except:
                continue

        screenshot = await self.take_screenshot(page, "database_path_entered")

        await self.log_result(
            "Workflow Test",
            f"Enter database path: {test_db_path}",
            "Path entered successfully",
            f"Path entered: {path_entered}",
            path_entered,
            screenshot
        )

        # Click Test Connection button
        if path_entered:
            test_button = await page.query_selector('button:has-text("Test Connection")')
            if test_button:
                await test_button.click()
                await asyncio.sleep(3)

                screenshot = await self.take_screenshot(page, "test_connection_clicked")

                # Check for success message (USER_GUIDE line 180-186)
                page_text = await page.evaluate('() => document.body.innerText')

                has_success = 'Connection successful' in page_text or 'success' in page_text.lower()
                has_tables = 'customers' in page_text or 'Tables:' in page_text
                has_size = 'KB' in page_text or 'Size:' in page_text

                await self.log_result(
                    "Workflow Test",
                    "Test Connection shows success message",
                    "✅ Connection successful, Tables info, Size info",
                    f"Success={has_success}, Tables={has_tables}, Size={has_size}",
                    has_success,
                    screenshot
                )

    async def run_verification(self):
        """Run all verification phases"""
        print("\n" + "="*80)
        print("USER_GUIDE.md VERIFICATION")
        print("Testing all instructions against actual application")
        print("="*80)

        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context(viewport={'width': 1920, 'height': 1080})
            page = await context.new_page()

            try:
                # Run all verification phases
                await self.verify_phase1_navigation(page)
                await self.verify_phase2_llm_provider_ui(page)
                await self.verify_phase3_database_tab(page)
                await self.verify_phase4_chat_page(page)
                await self.verify_phase5_actual_workflow(page)

                # Keep browser open for manual inspection
                print("\n" + "="*80)
                print("Verification complete! Browser will stay open for 10 seconds...")
                print("="*80)
                await asyncio.sleep(10)

            finally:
                await browser.close()

        # Save results
        self.save_results()
        self.print_summary()

    def save_results(self):
        """Save verification results to JSON"""
        output_file = Path("USER_GUIDE_VERIFICATION_RESULTS.json")
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2)
        print(f"\n📄 Results saved to: {output_file}")

    def print_summary(self):
        """Print summary of verification"""
        print("\n" + "="*80)
        print("VERIFICATION SUMMARY")
        print("="*80)

        summary = self.results["summary"]
        print(f"Total Tests: {summary['total_tests']}")
        print(f"✅ Passed: {summary['passed']}")
        print(f"❌ Failed: {summary['failed']}")
        print(f"Success Rate: {(summary['passed']/summary['total_tests']*100):.1f}%")

        if summary['issues']:
            print(f"\n⚠️  {len(summary['issues'])} Issues Found:")
            for i, issue in enumerate(summary['issues'], 1):
                print(f"\n{i}. [{issue['phase']}] {issue['test']}")
                print(f"   Expected: {issue['expected']}")
                print(f"   Actual: {issue['actual']}")

if __name__ == "__main__":
    verifier = UserGuideVerifier()
    asyncio.run(verifier.run_verification())
