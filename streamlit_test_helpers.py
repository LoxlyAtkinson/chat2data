"""
Streamlit Test Helpers
Utilities for testing Streamlit applications with Playwright

These helpers handle Streamlit's custom React components that don't use
standard HTML elements (select, input, button, etc.)
"""

import asyncio
from playwright.async_api import Page, expect
from typing import List, Optional, Dict
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

class StreamlitTestHelpers:
    """Helper methods for testing Streamlit applications"""

    def __init__(self, page: Page):
        self.page = page

    async def wait_for_streamlit_ready(self, timeout: int = 10000):
        """Wait for Streamlit to be fully loaded and ready"""
        try:
            # Wait for the main Streamlit app container
            await self.page.wait_for_selector('[data-testid="stApp"]', timeout=timeout)
            # Give Streamlit time to render components
            await asyncio.sleep(2)
            return True
        except Exception as e:
            print(f"⚠️ Streamlit not ready: {e}")
            return False

    async def get_selectbox_options(self, label_text: str) -> List[str]:
        """
        Get all options from a Streamlit selectbox

        Args:
            label_text: The label of the selectbox to query

        Returns:
            List of option strings
        """
        try:
            # Find all selectboxes
            selectboxes = await self.page.query_selector_all('[data-testid="stSelectbox"]')

            target_selectbox = None
            for selectbox in selectboxes:
                # Check if this selectbox has the matching label
                label = await selectbox.query_selector('label')
                if label:
                    text = await label.inner_text()
                    if label_text.lower() in text.lower():
                        target_selectbox = selectbox
                        break

            if not target_selectbox:
                print(f"❌ Selectbox with label '{label_text}' not found")
                return []

            # Click the selectbox to open options
            button = await target_selectbox.query_selector('[role="button"]')
            if button:
                await button.click()
                await asyncio.sleep(0.5)  # Wait for dropdown to open

            # Find the options listbox (appears in a portal)
            listbox = await self.page.query_selector('[role="listbox"]')
            if not listbox:
                print(f"❌ Options listbox not found for '{label_text}'")
                return []

            # Get all options
            options = await listbox.query_selector_all('[role="option"]')
            option_texts = []
            for option in options:
                text = await option.inner_text()
                option_texts.append(text.strip())

            # Close the dropdown by pressing Escape
            await self.page.keyboard.press('Escape')
            await asyncio.sleep(0.3)

            return option_texts

        except Exception as e:
            print(f"❌ Error getting selectbox options: {e}")
            return []

    async def select_option(self, label_text: str, option_text: str) -> bool:
        """
        Select a specific option from a Streamlit selectbox

        Args:
            label_text: The label of the selectbox
            option_text: The option text to select

        Returns:
            True if successful, False otherwise
        """
        try:
            # Find selectbox
            selectboxes = await self.page.query_selector_all('[data-testid="stSelectbox"]')

            target_selectbox = None
            for selectbox in selectboxes:
                label = await selectbox.query_selector('label')
                if label:
                    text = await label.inner_text()
                    if label_text.lower() in text.lower():
                        target_selectbox = selectbox
                        break

            if not target_selectbox:
                print(f"❌ Selectbox '{label_text}' not found")
                return False

            # Click to open
            button = await target_selectbox.query_selector('[role="button"]')
            if button:
                await button.click()
                await asyncio.sleep(0.5)

            # Find and click the option
            listbox = await self.page.query_selector('[role="listbox"]')
            if listbox:
                options = await listbox.query_selector_all('[role="option"]')
                for option in options:
                    text = await option.inner_text()
                    if option_text in text:
                        await option.click()
                        await asyncio.sleep(0.5)
                        return True

            return False

        except Exception as e:
            print(f"❌ Error selecting option: {e}")
            return False

    async def get_text_input_value(self, label_text: str) -> Optional[str]:
        """
        Get the current value of a Streamlit text input

        Args:
            label_text: The label of the text input

        Returns:
            Current value or None if not found
        """
        try:
            # Find all text inputs
            text_inputs = await self.page.query_selector_all('[data-testid="stTextInput"]')

            for text_input in text_inputs:
                # Check label
                label = await text_input.query_selector('label')
                if label:
                    text = await label.inner_text()
                    if label_text.lower() in text.lower():
                        # Get the actual input element
                        input_elem = await text_input.query_selector('input')
                        if input_elem:
                            value = await input_elem.get_attribute('value')
                            return value

            return None

        except Exception as e:
            print(f"❌ Error getting text input value: {e}")
            return None

    async def fill_text_input(self, label_text: str, value: str) -> bool:
        """
        Fill a Streamlit text input with proper event handling

        Args:
            label_text: The label of the text input
            value: The value to enter

        Returns:
            True if successful, False otherwise
        """
        try:
            # Find all text inputs
            text_inputs = await self.page.query_selector_all('[data-testid="stTextInput"]')

            target_input = None
            for text_input in text_inputs:
                label = await text_input.query_selector('label')
                if label:
                    text = await label.inner_text()
                    if label_text.lower() in text.lower():
                        target_input = await text_input.query_selector('input')
                        break

            if not target_input:
                print(f"❌ Text input '{label_text}' not found")
                return False

            # Clear existing value
            await target_input.click()
            await asyncio.sleep(0.2)

            # Select all and delete (platform-specific)
            if sys.platform == 'win32':
                await self.page.keyboard.press('Control+A')
            else:
                await self.page.keyboard.press('Meta+A')
            await self.page.keyboard.press('Backspace')
            await asyncio.sleep(0.2)

            # Type the new value (triggers onChange events)
            await target_input.type(value, delay=50)  # 50ms between keystrokes
            await asyncio.sleep(0.5)  # Wait for Streamlit to process

            # Verify value was set
            actual_value = await target_input.get_attribute('value')
            success = actual_value == value

            if not success:
                print(f"⚠️ Value mismatch: expected '{value}', got '{actual_value}'")

            return success

        except Exception as e:
            print(f"❌ Error filling text input: {e}")
            return False

    async def click_button(self, button_text: str) -> bool:
        """
        Click a Streamlit button by its text content

        Args:
            button_text: The text on the button (can include emoji)

        Returns:
            True if clicked successfully, False otherwise
        """
        try:
            # Strategy 1: Use Playwright's get_by_role
            try:
                button = self.page.get_by_role("button", name=button_text)
                await button.click()
                await asyncio.sleep(0.5)
                return True
            except:
                pass

            # Strategy 2: Find by data-testid and search text
            buttons = await self.page.query_selector_all('[data-testid*="Button"]')
            for button in buttons:
                text = await button.inner_text()
                if button_text in text:
                    await button.click()
                    await asyncio.sleep(0.5)
                    return True

            # Strategy 3: Search all buttons
            all_buttons = await self.page.query_selector_all('button')
            for button in all_buttons:
                text = await button.inner_text()
                if button_text in text:
                    await button.click()
                    await asyncio.sleep(0.5)
                    return True

            print(f"❌ Button '{button_text}' not found")
            return False

        except Exception as e:
            print(f"❌ Error clicking button: {e}")
            return False

    async def get_button_state(self, button_text: str) -> Dict[str, any]:
        """
        Get the state of a button (exists, enabled, visible)

        Args:
            button_text: The text on the button

        Returns:
            Dict with 'exists', 'enabled', 'visible' keys
        """
        result = {
            'exists': False,
            'enabled': False,
            'visible': False
        }

        try:
            # Find button
            buttons = await self.page.query_selector_all('button')
            for button in buttons:
                text = await button.inner_text()
                if button_text in text:
                    result['exists'] = True
                    result['visible'] = await button.is_visible()
                    result['enabled'] = await button.is_enabled()
                    break

            return result

        except Exception as e:
            print(f"❌ Error checking button state: {e}")
            return result

    async def check_warning_message(self, message_text: str) -> bool:
        """
        Check if a specific warning message is displayed

        Args:
            message_text: The warning message to look for

        Returns:
            True if warning is displayed, False otherwise
        """
        try:
            # Streamlit warnings use st.warning() which renders as:
            # <div data-testid="stAlert" role="alert">
            alerts = await self.page.query_selector_all('[data-testid="stAlert"]')

            for alert in alerts:
                text = await alert.inner_text()
                if message_text.lower() in text.lower():
                    return True

            # Also check for custom warning divs
            page_text = await self.page.inner_text('body')
            return message_text.lower() in page_text.lower()

        except Exception as e:
            print(f"❌ Error checking warning: {e}")
            return False

    async def get_tab_names(self) -> List[str]:
        """
        Get all tab names from Streamlit tabs

        Returns:
            List of tab names
        """
        try:
            # Streamlit tabs use role="tab"
            tabs = await self.page.query_selector_all('[role="tab"]')
            tab_names = []

            for tab in tabs:
                text = await tab.inner_text()
                tab_names.append(text.strip())

            return tab_names

        except Exception as e:
            print(f"❌ Error getting tab names: {e}")
            return []

    async def click_tab(self, tab_name: str) -> bool:
        """
        Click a tab by its name

        Args:
            tab_name: The name/text of the tab to click

        Returns:
            True if clicked, False otherwise
        """
        try:
            tabs = await self.page.query_selector_all('[role="tab"]')

            for tab in tabs:
                text = await tab.inner_text()
                if tab_name.lower() in text.lower():
                    await tab.click()
                    await asyncio.sleep(1)  # Wait for tab content to load
                    return True

            print(f"❌ Tab '{tab_name}' not found")
            return False

        except Exception as e:
            print(f"❌ Error clicking tab: {e}")
            return False

    async def take_screenshot(self, name: str, directory: str = "screenshots_fixed") -> str:
        """
        Take a screenshot with consistent naming

        Args:
            name: Base name for the screenshot
            directory: Directory to save screenshots

        Returns:
            Path to the screenshot
        """
        from pathlib import Path
        from datetime import datetime

        screenshot_dir = Path(directory)
        screenshot_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime('%H%M%S')
        path = screenshot_dir / f"{name}_{timestamp}.png"

        await self.page.screenshot(path=str(path))
        return str(path)

    async def wait_for_element(self, selector: str, timeout: int = 5000) -> bool:
        """
        Wait for an element to appear

        Args:
            selector: CSS selector
            timeout: Maximum time to wait (ms)

        Returns:
            True if element appeared, False otherwise
        """
        try:
            await self.page.wait_for_selector(selector, timeout=timeout)
            return True
        except:
            return False

    async def element_exists(self, selector: str) -> bool:
        """
        Check if an element exists in the DOM

        Args:
            selector: CSS selector

        Returns:
            True if exists, False otherwise
        """
        element = await self.page.query_selector(selector)
        return element is not None

    async def get_page_text(self) -> str:
        """
        Get all text content from the page

        Returns:
            All visible text
        """
        return await self.page.inner_text('body')

    async def scroll_to_element(self, selector: str):
        """
        Scroll an element into view

        Args:
            selector: CSS selector of element to scroll to
        """
        element = await self.page.query_selector(selector)
        if element:
            await element.scroll_into_view_if_needed()
            await asyncio.sleep(0.3)
