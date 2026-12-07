import pytest
from db.db_client import DbClient
from api.post_client import PostApiClient
from core.settings import Settings
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_step_one_page import CheckoutStepOnePage
from pages.checkout_step_two_page import CheckoutStepTwoPage
from pages.checkout_complete_page import CheckoutCompletePage
import re
from playwright.sync_api import expect
from pathlib import Path
from api.user_client import UserApiClient
from pages.dynamic_controls_page import DynamicControlsPage

ROOT_DIR = Path(__file__).parent.parent


def pytest_addoption(parser):
    parser.addoption(
        '--env',
        action='store',
        default='dev',
        help='Указывает окружение для запуска тестов (dev или stage)'
    )

@pytest.fixture
def settings(request):
    flag_name = request.config.getoption('--env')
    return Settings(_env_file=ROOT_DIR / f'.env.{flag_name}')

@pytest.fixture
def post_api_client(settings):
    return PostApiClient(settings.base_url)

@pytest.fixture
def db_client():
    db = DbClient()
    try:
        db.create_posts_table()

        yield db

        db.clear_created_posts()
    finally:
        db.close()

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def products_page(page):
    return ProductsPage(page)

@pytest.fixture
def cart_page(page):
    return CartPage(page)

@pytest.fixture
def checkout_step_one_page(page):
    return CheckoutStepOnePage(page)

@pytest.fixture
def checkout_step_two_page(page):
    return CheckoutStepTwoPage(page)

@pytest.fixture
def checkout_complete_page(page):
    return CheckoutCompletePage(page)

@pytest.fixture
def opened_checkout_step_one_page(page, login_page, products_page, cart_page, checkout_step_one_page):
    login_page.open()
    login_page.login('standard_user', 'secret_sauce')

    products_page.add_to_cart('sauce-labs-backpack')
    products_page.open_cart()

    expect(page).to_have_url(re.compile('cart'))

    cart_page.checkout()

    expect(page).to_have_url(re.compile('checkout-step-one'))

    return checkout_step_one_page

@pytest.fixture
def user_api_client(settings):
    return UserApiClient(settings.base_url)

@pytest.fixture
def dynamic_controls_page(page):
    return DynamicControlsPage(page)
