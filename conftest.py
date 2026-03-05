import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    # Добавляем параметр --language в командную строку
    parser.addoption('--language', action='store', default=None,
                     help="Choose language: ru, en, es, fr, etc.")


@pytest.fixture(scope="function")
def browser(request):
    user_language = request.config.getoption("language")

    if user_language is None:
        raise pytest.UsageError("--language parameter is required (e.g., --language=es)")

    # Настройка Chrome для использования выбранного языка
    options = Options()
    options.add_experimental_option('prefs', {'intl.accept_languages': user_language})

    print(f"\nstart chrome browser for test with language: {user_language}..")
    browser = webdriver.Chrome(options=options)

    yield browser

    print("\nquit browser..")
    browser.quit()