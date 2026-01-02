import random

from faker import Faker
from selenium.webdriver.support.ui import WebDriverWait


def create_email():
    fake = Faker()
    return fake.email()


def create_password():
    fake = Faker()
    return fake.password(length=12)


def get_wait(driver):
    return WebDriverWait(driver, 15)


PRODUCT_NAMES = [
    "Телефон",
    "Ноутбук",
    "Рюкзак",
    "Наушники",
    "Клавиатура",
    "Монитор"
]


def generate_product_name():
    return f"{random.choice(PRODUCT_NAMES)} {random.randint(100, 999)}"
