import logging

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


class StorePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        logger.debug("Initialized StorePage with driver")

    @allure.step('Add product to cart')
    def add(self):
        logger.info("Clicking 'Add' button on store page")
        element = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#add')))
        logger.debug("Add button found and clickable, clicking now")
        element.click()

    def count_is_one(self):
        logger.info("Verifying cart count element indicates '1'")
        result = self.wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '#count'), '1'))
        logger.debug(f"Cart count verification result: {result}")
        return result
