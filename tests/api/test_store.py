import logging

import allure
import pytest
import requests

logger = logging.getLogger(__name__)


@allure.step('Request product catalog')
def test_catalog(base_url):
    logger.info("Starting test_catalog for endpoint /products")
    response = requests.get(base_url + '/products', timeout=5)
    logger.debug(f"Catalog response status: {response.status_code}, body: {response.text}")
    assert response.status_code == 200
    assert response.json()[0]['price'] == 500
    logger.info("test_catalog completed successfully")


@pytest.mark.parametrize(
    'quantity, expected_status',
    [
        (0, 400),        # Boundary: Just below minimum
        (1, 201),        # Boundary: Minimum
        (5, 201),        # Equivalence Class: Valid range
        (10, 201),       # Boundary: Maximum
        (11, 400),       # Boundary: Just above maximum
        ('5', 400),      # Type: String (non-integer)
        (5.5, 400),      # Type: Float (non-integer)
        (None, 400),     # Type: None
        ([], 400),       # Type: List
    ],
    ids=[
        'below_min', 'min', 'mid_valid', 'max', 'above_max',
        'string_type', 'float_type', 'none_type', 'list_type'
    ]
)
@allure.step('Validate cart quantity parameterized')
def test_cart_quantity_parameterized(base_url, quantity, expected_status):
    """
    Test POST /cart with various quantities to verify boundary values and type handling.
    """
    logger.info(f"Starting test_cart_quantity_parameterized with quantity={quantity!r}, expected_status={expected_status}")
    payload = {'quantity': quantity}
    logger.debug(f"Sending POST /cart with payload: {payload}")
    response = requests.post(f"{base_url}/cart", json=payload, timeout=5)
    logger.debug(f"Cart response status: {response.status_code}, body: {response.text}")
    
    assert response.status_code == expected_status, f"Expected {expected_status} for quantity {quantity}"
    
    if expected_status == 201:
        assert response.json()['quantity'] == quantity
    else:
        assert 'error' in response.json()
        assert response.json()['error'] == 'Quantity must be 1..10'
    logger.info(f"test_cart_quantity_parameterized passed for quantity={quantity!r}")


@allure.step('Request invalid endpoint')
def test_invalid_endpoint_returns_404(base_url):
    """
    Test that requesting an invalid API endpoint returns HTTP 404 Not Found.
    """
    logger.info("Starting test_invalid_endpoint_returns_404")
    endpoint = f"{base_url}/invalid-endpoint"
    logger.debug(f"Sending GET request to invalid endpoint: {endpoint}")
    response = requests.get(endpoint, timeout=5)
    logger.debug(f"Invalid endpoint response status: {response.status_code}, body: {response.text}")
    assert response.status_code == 404
    assert 'error' in response.json()
    logger.info("test_invalid_endpoint_returns_404 passed successfully")
