"""
Diagnostic script to inspect actual Streamlit HTML structure
This will help us find the correct selectors
"""

import asyncio
from playwright.async_api import async_playwright
import json

async def diagnose():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        await page.goto("http://localhost:8502")
        await asyncio.sleep(3)

        # Click Settings
        settings = page.get_by_role("link", name="Settings")
        await settings.click()
        await asyncio.sleep(2)

        print("="*80)
        print("DIAGNOSTIC: Inspecting Streamlit Structure")
        print("="*80)

        # Check for selectboxes
        print("\n1. Looking for selectboxes...")
        selectboxes = await page.query_selector_all('[data-testid="stSelectbox"]')
        print(f"   Found {len(selectboxes)} selectboxes with [data-testid='stSelectbox']")

        for i, sb in enumerate(selectboxes):
            html = await sb.inner_html()
            print(f"\n   Selectbox {i+1} HTML (first 200 chars):")
            print(f"   {html[:200]}...")

        # Check what happens when we click one
        if len(selectboxes) > 0:
            print("\n2. Clicking first selectbox...")
            button = await selectboxes[0].query_selector('[role="button"]')
            if button:
                await button.click()
                await asyncio.sleep(1)

                # Look for listbox
                listbox = await page.query_selector('[role="listbox"]')
                if listbox:
                    print("   ✅ Listbox appeared!")
                    options = await listbox.query_selector_all('[role="option"]')
                    print(f"   Found {len(options)} options")
                    for opt in options:
                        text = await opt.inner_text()
                        print(f"      - {text}")
                else:
                    print("   ❌ No listbox found")

                    # Check what DID appear
                    print("\n   Checking what appeared after click...")
                    all_divs = await page.query_selector_all('div')
                    print(f"   Total divs on page: {len(all_divs)}")

                    # Look for recently added elements
                    page_html = await page.content()
                    if 'OpenAI' in page_html:
                        print("   ✅ 'OpenAI' text found in page HTML")
                    if 'listbox' in page_html.lower():
                        print("   ✅ 'listbox' found in HTML")

                # Press Escape to close
                await page.keyboard.press('Escape')
                await asyncio.sleep(0.5)

        # Check for text inputs
        print("\n3. Looking for text inputs...")
        text_inputs = await page.query_selector_all('[data-testid="stTextInput"]')
        print(f"   Found {len(text_inputs)} text inputs with [data-testid='stTextInput']")

        for i, ti in enumerate(text_inputs):
            label = await ti.query_selector('label')
            if label:
                label_text = await label.inner_text()
                print(f"   Text Input {i+1}: {label_text}")

        # Check for buttons
        print("\n4. Looking for buttons...")
        all_buttons = await page.query_selector_all('button')
        print(f"   Found {len(all_buttons)} total buttons")

        for i, btn in enumerate(all_buttons[:10]):  # First 10 only
            text = await btn.inner_text()
            if text.strip():
                print(f"   Button {i+1}: '{text.strip()[:50]}'")

        # Click Database tab
        print("\n5. Switching to Database tab...")
        tabs = await page.query_selector_all('[role="tab"]')
        for tab in tabs:
            text = await tab.inner_text()
            if 'Database' in text:
                await tab.click()
                await asyncio.sleep(2)
                print(f"   Clicked tab: {text}")
                break

        # Check Database tab elements
        print("\n6. Checking Database tab elements...")
        selectboxes_db = await page.query_selector_all('[data-testid="stSelectbox"]')
        print(f"   Selectboxes in Database tab: {len(selectboxes_db)}")

        text_inputs_db = await page.query_selector_all('[data-testid="stTextInput"]')
        print(f"   Text inputs in Database tab: {len(text_inputs_db)}")

        for i, ti in enumerate(text_inputs_db):
            label = await ti.query_selector('label')
            if label:
                label_text = await label.inner_text()
                print(f"      Input {i+1}: {label_text}")

        buttons_db = await page.query_selector_all('button')
        print(f"   Buttons in Database tab: {len(buttons_db)}")

        print("\n7. Taking screenshot for manual inspection...")
        await page.screenshot(path="diagnostic_database_tab.png")
        print("   Saved: diagnostic_database_tab.png")

        print("\n8. Waiting 15 seconds for manual inspection...")
        await asyncio.sleep(15)

        await browser.close()

        print("\n" + "="*80)
        print("DIAGNOSTIC COMPLETE")
        print("="*80)

if __name__ == "__main__":
    asyncio.run(diagnose())
