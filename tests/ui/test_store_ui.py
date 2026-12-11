import logging

import allure
import pytest

from pages.store import StorePage

logger = logging.getLogger(__name__)


@pytest.mark.ui
@allure.step('Execute add to cart UI test')
def test_add_to_cart(browser, base_url):
    logger.info(f"Starting UI test test_add_to_cart with base_url: {base_url}")
    logger.debug(f"Opening browser to {base_url}")
    browser.get(base_url)
    page = StorePage(browser)
    logger.debug("Adding product to cart via StorePage")
    page.add()
    logger.debug("Verifying cart count is 1")
    assert page.count_is_one()
    logger.info("UI test test_add_to_cart passed successfully")
