# Final Project Automation Testing

UI automation test untuk https://www.automationexercise.com/ menggunakan Pytest, Playwright, dan Allure Report dengan pola Page Object Model (POM) dan Pytest Fixtures.

## Fitur yang diuji
- Login (positive dan negative)
- Search (positive dan negative)
- Logout (positive dan negative)

## Struktur folder
- `data/` : data test
- `fixtures/` : fixture browser dan login
- `locators/` : selector elemen
- `pages/` : Page Object
- `tests/` : file test
- `utils/` : konfigurasi

## Cara menjalankan
```bash
pip install -r requirements.txt
playwright install chromium
pytest
allure serve allure-results
```

Isi `data/automation_data.py` dengan akun yang sudah didaftarkan di website.

## Laporan Allure

![Allure Overview](screenshots/allure-overview.png)

![Allure Behaviors](screenshots/allure-behaviors.png)