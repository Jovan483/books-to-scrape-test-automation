# Books to Scrape – QA Automation Project

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest&logoColor=white" />
  <img src="https://img.shields.io/badge/Selenium-Automation-43B02A?logo=selenium&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-59666C" />
</p>

## About the Project

This project demonstrates an end-to-end QA automation workflow using data collected from the [Books to Scrape](https://books.toscrape.com/) website.

The project combines web scraping, database operations, backend testing, UI automation, and negative testing.

**Main objective:** Verify data accuracy and consistency across different application layers.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Requests | HTTP requests |
| BeautifulSoup | Web scraping |
| MySQL | Database storage |
| MySQL Connector | Database connection |
| Pytest | Test framework |
| pytest-html | HTML test reporting |
| Selenium WebDriver | UI automation |
| Page Object Model | Test architecture |
| python-dotenv | Environment variables |

## Project Structure

```text
books-to-scrape-test-automation/
│
├── pages/
│   ├── __init__.py
│   └── books_page.py
│
├── test/
│   ├── conftest.py
│   ├── test_database.py
│   ├── test_negative.py
│   └── test_ui.py
│
├── .gitignore
├── README.md
├── requirements.txt
├── scrape_books.py
├── load_books_to_database.py
└── products_and_prices.json
```

## Project Workflow

### 1. Web Scraping

- Sends HTTP requests to the Books to Scrape website.
- Extracts book titles and prices using BeautifulSoup.
- Saves collected data into a JSON file.

### 2. Database Storage

- Imports JSON data into MySQL.
- Stores book titles and prices in the `books` table.

### 3. Backend Testing

Pytest tests verify:

- Number of records in the database.
- Book titles are not empty.
- Book prices are valid.
- Duplicate book titles are detected.
- JSON data matches database records.

### 4. UI Automation

Selenium WebDriver tests verify:

- Website response status.
- Number of books displayed.
- Book titles and prices.
- UI data consistency with database records.
- Book detail pages.
- Navigation between pages.
- Visibility of book elements.

The UI tests use the **Page Object Model (POM)** design pattern. The `BooksPage` class contains page locators and reusable methods, separating page interactions from test assertions.

### 5. Negative Testing

Tests database behavior when invalid data is provided:

- Negative book prices.
- NULL book titles.
- Duplicate book titles.

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Jovan483/books-to-scrape-test-automation.git
cd books-to-scrape-test-automation
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure MySQL**

Create a MySQL database named `knjizara` and a table named `books` with the following columns:

- `book_title`
- `book_price`

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
DB_PASSWORD=your_mysql_password
```

Replace the example value with your local MySQL password.

The `.env` file is excluded from Git tracking and must never be committed.

## Running the Project

**Run the scraper**

```bash
python scrape_books.py
```

**Import data into MySQL**

```bash
python load_books_to_database.py
```

**Run all tests**

```bash
python -m pytest test -v
```

**Run individual test modules**

```bash
python -m pytest test/test_database.py -v
python -m pytest test/test_negative.py -v
python -m pytest test/test_ui.py -v
```

## Test Results

| Test Category | Tests |
|---|---:|
| Backend Tests | 5 |
| Negative Tests | 3 |
| UI Tests | 8 |
| **Total** | **16** |

### Latest Test Execution

| Result | Count |
|---|---:|
| Passed | 16 |
| Failed | 0 |
| Skipped | 0 |

**Execution Time:** 42 seconds

### HTML Test Report

The project uses **pytest-html** to generate detailed HTML test reports.

[View HTML Test Report](report.html)

To generate a new report, run:

```bash
python -m pytest --html=report.html --self-contained-html
```

### Latest Test Execution

```text
16 passed in 88.08s
```
### Test Report Preview

![Books Test Report](screenshots/html-report.png)

<details>
<summary>Additional project notes</summary>

- MySQL must be running before executing database tests.
- Chrome browser is required for Selenium UI tests.
- The `.env` file must be configured locally before running database tests.
- Generated cache files and folders are excluded through `.gitignore`.

</details>

## Author

QA Automation Portfolio Project
Jovan Grbic