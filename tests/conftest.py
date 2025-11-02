import pytest
from pathlib import Path

# Base URL for the Fake Store API
BASE_URL = "https://fakestoreapi.com"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def api_request_context(playwright, base_url):
    """Create a Playwright APIRequestContext with base_url for tests.

    Uses the `playwright` fixture provided by pytest-playwright.
    """
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


@pytest.fixture
def api(api_request_context, caplog):
    """Provide a wrapped API client with logging and helper methods.

    Returns an ApiWrapper instance (from utilities.api_wrapper).
    """
    from utilities.api_wrapper import ApiWrapper
    # configure caplog or simple logger
    logger = None
    wrapper = ApiWrapper(api_request_context, logger=logger)
    return wrapper


@pytest.fixture
def schemas_root():
    return Path(__file__).resolve().parents[1] / "utilities" / "schemas"
