import pytest
from app import app  # Імпортуємо наш додаток Flask з файлу app.py


@pytest.fixture
def client():
    """Створює та налаштовує тестовий клієнт для кожної тестової функції."""
    # Встановлюємо, що додаток знаходиться в режимі тестування
    app.config['TESTING'] = True

    # Створюємо тестовий клієнт, який дозволяє нам робити запити до сторінок
    with app.test_client() as client:
        # 'yield' передає клієнт у тестову функцію
        yield client


# --- Тести для кожної сторінки ---

def test_home_page(client):
    """Тест для головної сторінки."""
    # Робимо GET-запит до головної сторінки ('/')
    response = client.get('/')

    # Перевіряємо, що сторінка відкривається успішно (код відповіді 200)
    assert response.status_code == 200

    # Перевіряємо, чи є на сторінці очікуваний текст
    assert b'Вітаємо в "Котику та Песику"!' in response.data


def test_about_page(client):
    """Тест для сторінки 'Про нас'."""
    # Робимо GET-запит до сторінки '/about'
    response = client.get('/about')

    # Перевіряємо, що сторінка відкривається успішно
    assert response.status_code == 200

    # Перевіряємо наявність заголовка на сторінці
    assert b'Про наш магазин' in response.data


def test_products_page(client):
    """Тест для сторінки з товарами."""
    # Робимо GET-запит до сторінки '/products'
    response = client.get('/products')

    # Перевіряємо, що сторінка відкривається успішно
    assert response.status_code == 200

    # Перевіряємо, що на сторінці є заголовок
    assert b'Наш асортимент' in response.data

    # Перевіряємо, що на сторінці відображається один з товарів (наприклад, корм)
    assert b'Корм для котів' in response.data


def test_non_existent_page(client):
    """Тест для неіснуючої сторінки."""
    # Робимо запит до сторінки, якої точно не існує
    response = client.get('/some-random-page')

    # Перевіряємо, що сервер повертає помилку 404 (Not Found)
    assert response.status_code == 404