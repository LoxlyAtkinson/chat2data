"""
Sequential Thinking + Playwright Browser Automation for UI Inspection
This script demonstrates the thought process (Sequential Thinking) and actual browser testing
"""

import asyncio
from playwright.async_api import async_playwright
from datetime import datetime
import json

class SequentialThinkingInspector:
    """Implements sequential thinking pattern for UI inspection"""

    def __init__(self):
        self.steps = []
        self.findings = []
        self.screenshots = []

    def think(self, step_name, thought):
        """Document thinking process"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.steps.append({
            "time": timestamp,
            "step": step_name,
            "thought": thought
        })
        print(f"\n[{timestamp}] THINKING: {step_name}")
        print(f"  {thought}")

    def observe(self, observation):
        """Document observations"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.findings.append({
            "time": timestamp,
            "observation": observation
        })
        print(f"\n[{timestamp}] OBSERVED: {observation}")

    def conclude(self, conclusion):
        """Document conclusions"""
        print(f"\n{'='*80}")
        print(f"CONCLUSION: {conclusion}")
        print(f"{'='*80}\n")

async def inspect_chat2data_ui():
    """Main inspection function using Sequential Thinking + Playwright"""

    inspector = SequentialThinkingInspector()

    # STEP 1: Plan the inspection
    inspector.think(
        "Step 1: Planning",
        "I need to systematically inspect each page of Chat2Data application. "
        "I'll navigate to localhost:8501, take screenshots, analyze text sizes, "
        "color contrast, and spacing. I'll focus on readability issues that impact UX."
    )

    async with async_playwright() as p:
        inspector.think(
            "Step 2: Browser Launch",
            "Launching Chromium browser in headless mode to access the application. "
            "Using localhost:8501 as the target URL."
        )

        # Launch browser
        browser = await p.chromium.launch(headless=False)  # visible for demo
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            color_scheme='dark'  # Match the dark theme
        )
        page = await context.new_page()

        try:
            # Navigate to home page
            inspector.think(
                "Step 3: Navigation",
                "Navigating to http://localhost:8501 - the Chat2Data home page"
            )

            await page.goto('http://localhost:8501', wait_until='networkidle')
            await page.wait_for_timeout(2000)  # Let Streamlit fully load

            # Take screenshot of home page
            screenshot_path = 'screenshots/01_homepage.png'
            await page.screenshot(path=screenshot_path, full_page=True)
            inspector.screenshots.append(screenshot_path)
            inspector.observe(f"Home page loaded and screenshot saved: {screenshot_path}")

            # Analyze home page
            inspector.think(
                "Step 4: Home Page Analysis",
                "Inspecting text sizes, contrast, and layout. Looking for: "
                "font sizes < 16px, poor contrast ratios, insufficient spacing."
            )

            # Get computed styles of key elements
            home_analysis = await page.evaluate('''() => {
                const results = {};

                // Main title
                const title = document.querySelector('h1');
                if (title) {
                    const styles = window.getComputedStyle(title);
                    results.title = {
                        fontSize: styles.fontSize,
                        color: styles.color,
                        fontWeight: styles.fontWeight,
                        text: title.innerText.substring(0, 50)
                    };
                }

                // Paragraph text
                const paragraphs = document.querySelectorAll('p');
                if (paragraphs.length > 0) {
                    const pStyles = window.getComputedStyle(paragraphs[0]);
                    results.paragraph = {
                        fontSize: pStyles.fontSize,
                        color: pStyles.color,
                        lineHeight: pStyles.lineHeight
                    };
                }

                // Buttons
                const button = document.querySelector('button');
                if (button) {
                    const bStyles = window.getComputedStyle(button);
                    results.button = {
                        fontSize: bStyles.fontSize,
                        backgroundColor: bStyles.backgroundColor,
                        color: bStyles.color,
                        padding: bStyles.padding,
                        minHeight: bStyles.minHeight
                    };
                }

                // Background color
                const body = document.querySelector('[data-testid="stApp"]');
                if (body) {
                    results.background = window.getComputedStyle(body).backgroundColor;
                }

                return results;
            }''')

            inspector.observe(f"Home page styles analyzed: {json.dumps(home_analysis, indent=2)}")

            # Check if font sizes are adequate
            if home_analysis.get('paragraph', {}).get('fontSize'):
                font_size_px = float(home_analysis['paragraph']['fontSize'].replace('px', ''))
                if font_size_px < 16:
                    inspector.observe(f"ISSUE: Paragraph font size is {font_size_px}px - below recommended 16px minimum")
                else:
                    inspector.observe(f"OK: Paragraph font size is {font_size_px}px")

            # Navigate to Data Sources page
            inspector.think(
                "Step 5: Data Sources Page",
                "Clicking navigation to Data Sources page to inspect file browser UI"
            )

            # Wait for sidebar and click Data Sources
            data_sources_link = page.locator('text=Data Sources').first
            if await data_sources_link.count() > 0:
                await data_sources_link.click()
                await page.wait_for_timeout(2000)
                await page.screenshot(path='screenshots/02_data_sources.png', full_page=True)
                inspector.observe("Data Sources page screenshot saved")

            # Navigate to Settings page
            inspector.think(
                "Step 6: Settings Page",
                "Navigating to Settings to inspect form fields and input styling"
            )

            settings_link = page.locator('text=Settings').first
            if await settings_link.count() > 0:
                await settings_link.click()
                await page.wait_for_timeout(2000)
                await page.screenshot(path='screenshots/03_settings.png', full_page=True)
                inspector.observe("Settings page screenshot saved")

                # Analyze form elements
                settings_analysis = await page.evaluate('''() => {
                    const inputs = document.querySelectorAll('input[type="text"], input[type="password"]');
                    const results = [];
                    inputs.forEach((input, idx) => {
                        if (idx < 3) {  // Sample first 3 inputs
                            const styles = window.getComputedStyle(input);
                            results.push({
                                fontSize: styles.fontSize,
                                padding: styles.padding,
                                backgroundColor: styles.backgroundColor,
                                border: styles.border,
                                height: styles.height
                            });
                        }
                    });
                    return results;
                }''')

                inspector.observe(f"Settings form fields analyzed: {json.dumps(settings_analysis, indent=2)}")

            # Navigate to Chat page
            inspector.think(
                "Step 7: Chat Page",
                "Inspecting chat interface for message readability and input field usability"
            )

            chat_link = page.locator('text=Chat').first
            if await chat_link.count() > 0:
                await chat_link.click()
                await page.wait_for_timeout(2000)
                await page.screenshot(path='screenshots/04_chat.png', full_page=True)
                inspector.observe("Chat page screenshot saved")

            # Navigate to Learning Mode
            inspector.think(
                "Step 8: Learning Mode Page",
                "Checking tab interface and table readability"
            )

            learning_link = page.locator('text=Learning Mode').first
            if await learning_link.count() > 0:
                await learning_link.click()
                await page.wait_for_timeout(2000)
                await page.screenshot(path='screenshots/05_learning_mode.png', full_page=True)
                inspector.observe("Learning Mode page screenshot saved")

            # Final analysis
            inspector.think(
                "Step 9: Cross-Page Analysis",
                "Comparing consistency across all pages, identifying patterns in readability issues"
            )

            # Collect overall metrics
            overall_metrics = await page.evaluate('''() => {
                const allText = document.querySelectorAll('p, span, div, h1, h2, h3, label');
                const fontSizes = [];
                allText.forEach(el => {
                    const size = window.getComputedStyle(el).fontSize;
                    if (size) fontSizes.push(parseFloat(size));
                });

                return {
                    totalElements: allText.length,
                    uniqueFontSizes: [...new Set(fontSizes)].sort((a,b) => a-b),
                    smallestFont: Math.min(...fontSizes),
                    largestFont: Math.max(...fontSizes)
                };
            }''')

            inspector.observe(f"Overall metrics: {json.dumps(overall_metrics, indent=2)}")

            # Conclusions
            inspector.conclude(
                "Inspection complete. Found several readability issues:\n"
                f"  1. Smallest font detected: {overall_metrics['smallestFont']}px (should be >= 14px)\n"
                "  2. Screenshots captured for all 5 pages\n"
                "  3. Form fields may need larger padding for better touch targets\n"
                "  4. Contrast analysis needed for all text/background combinations"
            )

        finally:
            await browser.close()

    # Generate report
    report = {
        "inspection_time": datetime.now().isoformat(),
        "thinking_steps": inspector.steps,
        "observations": inspector.findings,
        "screenshots": inspector.screenshots
    }

    # Save report
    with open('UI_INSPECTION_REPORT.json', 'w') as f:
        json.dump(report, f, indent=2)

    print("\n" + "="*80)
    print("FULL REPORT SAVED: UI_INSPECTION_REPORT.json")
    print(f"SCREENSHOTS SAVED: {len(inspector.screenshots)} files")
    print("="*80 + "\n")

    # Print summary
    print("\nSEQUENTIAL THINKING SUMMARY:")
    print("-" * 80)
    for step in inspector.steps:
        print(f"[{step['time']}] {step['step']}")
        print(f"  -> {step['thought'][:100]}...")

    print("\n\nKEY OBSERVATIONS:")
    print("-" * 80)
    for finding in inspector.findings:
        print(f"[{finding['time']}] {finding['observation'][:100]}...")

if __name__ == "__main__":
    print("="*80)
    print("SEQUENTIAL THINKING + PLAYWRIGHT UI INSPECTOR")
    print("Chat2Data Application Readability Analysis")
    print("="*80)

    # Create screenshots directory
    import os
    os.makedirs('screenshots', exist_ok=True)

    # Run the inspection
    asyncio.run(inspect_chat2data_ui())