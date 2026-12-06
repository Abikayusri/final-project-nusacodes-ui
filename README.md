# Final Project UI Automation - Automation Exercise

UI test automation untuk [automationexercise.com](https://www.automationexercise.com/) menggunakan **Pytest**, **Playwright** dan **Allure Report** dengan pola **Page Object Model (POM)** dan **fixtures**.

## Fitur yang Diuji

| Fitur | Skenario | Tipe |
|---|---|---|
| Login | Login dengan data valid | Positif |
| Login | Email terdaftar, password salah | Negatif |
| Login | Email tidak terdaftar | Negatif |
| Login | Email dan password salah | Negatif |
| Login | Field email dan password kosong | Negatif |
| Search | Cari produk yang tersedia ("Blue Top") | Positif |
| Search | Cari produk yang tidak tersedia | Negatif |
| Logout | Logout setelah login | Positif |
| Logout | Link Logout tidak muncul sebelum login | Negatif |
| Logout | Kembali ke halaman sebelumnya setelah logout tetap tidak login | Negatif |

## Struktur Project

```
final_project_ui/
├── conftest.py              # registrasi fixtures + screenshot saat test gagal
├── data/                    # test data (login, search)
├── fixtures/
│   ├── browser.py           # setup browser Playwright + blokir iklan
│   ├── components.py        # fixture component
│   └── actions.py           # fixture action + logged_in
├── locators/                # semua locator di satu tempat
├── pages/
│   ├── components/          # elemen halaman (header, form login, daftar produk)
│   └── actions/             # langkah user (login, logout, search)
├── tests/                   # test case
└── utils/config.py          # URL dan konfigurasi dari .env
```

Alur lapisan: `locators` → `components` → `actions` → `tests`.

## Prasyarat

- Python 3.13
- Allure CLI (`brew install allure`)
- Akun terdaftar di automationexercise.com

## Instalasi

```bash
git clone https://github.com/Abikayusri/final_project_ui.git
cd final_project_ui
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Konfigurasi

Salin `.env.example` menjadi `.env`, lalu isi dengan akun automationexercise:

```bash
cp .env.example .env
```

| Variabel | Keterangan |
|---|---|
| `AE_NAME` | Nama akun (tampil di "Logged in as") |
| `AE_EMAIL` | Email akun |
| `AE_PASSWORD` | Password akun |
| `SLOW_MO` | Jeda tiap aksi browser dalam ms (default 500) |

## Menjalankan Test

```bash
# semua test
pytest --alluredir=allure-results

# per fitur
pytest tests/test_login.py --alluredir=allure-results
pytest tests/test_search.py --alluredir=allure-results
pytest tests/test_logout.py --alluredir=allure-results
```

## Allure Report

```bash
allure serve allure-results
```

Screenshot otomatis dilampirkan ke report saat test gagal. Password di parameter report ditampilkan tersamar.
