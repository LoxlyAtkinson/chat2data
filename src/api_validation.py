"""
API Key Validation
Validates API keys before initializing Vanna
"""

import requests
from typing import Tuple


def validate_openai_key(api_key: str) -> Tuple[bool, str]:
    """
    Validate OpenAI API key by calling the models endpoint

    Args:
        api_key: OpenAI API key to validate

    Returns:
        (success: bool, message: str)
    """
    if not api_key or len(api_key) < 20:
        return False, "API key too short or empty"

    if not api_key.startswith('sk-'):
        return False, "OpenAI API keys must start with 'sk-'"

    try:
        response = requests.get(
            "https://api.openai.com/v1/models",
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=10
        )

        if response.status_code == 200:
            return True, "API key is valid"
        elif response.status_code == 401:
            error_data = response.json().get('error', {})
            error_message = error_data.get('message', 'Invalid API key')
            return False, f"Invalid API key: {error_message}"
        elif response.status_code == 429:
            return False, "Rate limit exceeded. Try again later."
        else:
            return False, f"API error (HTTP {response.status_code})"

    except requests.exceptions.Timeout:
        return False, "Request timed out. Check your network connection."
    except requests.exceptions.ConnectionError:
        return False, "Network error. Check your internet connection."
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"


def validate_anthropic_key(api_key: str) -> Tuple[bool, str]:
    """
    Validate Anthropic API key by making a minimal request

    Args:
        api_key: Anthropic API key to validate

    Returns:
        (success: bool, message: str)
    """
    if not api_key or len(api_key) < 20:
        return False, "API key too short or empty"

    # Anthropic keys typically start with 'sk-ant-'
    if not (api_key.startswith('sk-ant-') or api_key.startswith('sk-')):
        return False, "Anthropic API keys typically start with 'sk-ant-'"

    try:
        # Make a minimal request to validate the key
        # Use the messages API with a very short message to minimize cost
        response = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json"
            },
            json={
                "model": "claude-3-haiku-20240307",  # Cheapest model
                "max_tokens": 1,  # Minimal tokens
                "messages": [{"role": "user", "content": "test"}]
            },
            timeout=10
        )

        if response.status_code == 200:
            return True, "API key is valid"
        elif response.status_code == 401:
            error_data = response.json().get('error', {})
            error_message = error_data.get('message', 'Invalid API key')
            return False, f"Invalid API key: {error_message}"
        elif response.status_code == 429:
            return False, "Rate limit exceeded. Try again later."
        else:
            # Other errors might still mean the key is valid
            # (e.g., 400 for bad request format, but auth passed)
            error_data = response.json().get('error', {})
            error_type = error_data.get('type', '')
            if error_type in ['invalid_request_error', 'overloaded_error']:
                # These errors mean auth worked but request had issues
                return True, "API key is valid (auth successful)"
            return False, f"API error (HTTP {response.status_code})"

    except requests.exceptions.Timeout:
        return False, "Request timed out. Check your network connection."
    except requests.exceptions.ConnectionError:
        return False, "Network error. Check your internet connection."
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"


def validate_api_key(provider: str, api_key: str) -> Tuple[bool, str]:
    """
    Validate API key for any provider

    Args:
        provider: Provider name ('openai' or 'anthropic')
        api_key: API key to validate

    Returns:
        (success: bool, message: str)
    """
    provider = provider.lower()

    if provider == "openai":
        return validate_openai_key(api_key)
    elif provider == "anthropic":
        return validate_anthropic_key(api_key)
    else:
        return False, f"Unknown provider: {provider}"
