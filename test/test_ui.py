
import requests
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pages.books_page import BooksPage


def test_status_code():
    response=requests.get("https://books.toscrape.com/")
    assert response.status_code==200


def test_homepage_displays_20_books(browser):
    books_page = BooksPage(browser)
    books_page.open_homepage()
    books=books_page.get_all_books()
    assert len(books)==20


def test_book_prices_match_database(browser, database_connection):
    books_page = BooksPage(browser)
    books_page.open_homepage()

    website_prices = books_page.get_books_price()

    cursor = database_connection.cursor()
    cursor.execute("SELECT book_price FROM books")

    database_prices = cursor.fetchall()
    prices_from_db = []

    for price in database_prices:
        prices_from_db.append(float(price[0]))

    cursor.close()

    assert sorted(prices_from_db) == sorted(website_prices)


def test_book_titles_match_database(browser, database_connection):
    books_page=BooksPage(browser)
    books_page.open_homepage()
    web_titles=books_page.get_all_titles()

    cursor = database_connection.cursor()
    cursor.execute("SELECT book_title FROM books")

    database_titles = cursor.fetchall()
    titles_from_db = []

    for title in database_titles:
        titles_from_db.append(title[0])

    cursor.close()

    assert sorted(titles_from_db) == sorted(web_titles)


def test_book_titles_and_prices_match_database(browser, database_connection):

    books_page=BooksPage(browser)

    books_page.open_homepage()

    website_books=books_page.get_all_titles_and_prices()



    cursor = database_connection.cursor()
    cursor.execute("SELECT book_title, book_price FROM books")

    database_data = cursor.fetchall()
    database_books = {}

    for book in database_data:
        title = book[0]
        price = float(book[1])
        database_books[title] = price

    cursor.close()

    assert website_books == database_books



def test_all_books_are_visible(browser):

    books_page=BooksPage(browser)
    books_page.open_homepage()

    books=books_page.get_all_books()

    for book in books:
        assert book.is_displayed()

        title = book.find_element(By.CSS_SELECTOR, "h3 a")
        price = book.find_element(By.CSS_SELECTOR, ".price_color")

        assert title.is_displayed()
        assert price.is_displayed()
        assert price.text.startswith("£")
        assert title.get_attribute("title").strip()!=""
        
        link=title.get_attribute("href")
        assert link !=""
        assert link.startswith("https://")



def test_book_details_match_homepage(browser):

    books_page=BooksPage(browser)
    books_page.open_homepage()


    all_titles= books_page.get_all_titles()
    all_prices = books_page.get_books_price()
    all_links = books_page.get_all_href()

    

    for i,link in enumerate(all_links):

        browser.get(link)

        
        title_on_page = browser.find_element(By.CSS_SELECTOR, "h1").text

        assert all_titles[i] == title_on_page

        
        real_price = browser.find_element(By.CSS_SELECTOR, ".price_color").text.replace("£","")
        
        assert all_prices[i] == float(real_price)


def test_open_new_page(browser):
    books_page=BooksPage(browser)
    books_page.open_homepage()
    

    titles_page1 = books_page.get_all_titles()
    books_page.get_new_page()

    assert "catalogue/page-2.html" in browser.current_url

    all_books_page2=books_page.get_all_books()

    assert len(all_books_page2)==20

    for book in all_books_page2:
        assert book.is_displayed()

    titles_page2= books_page.get_all_titles()
    
    assert titles_page1!=titles_page2