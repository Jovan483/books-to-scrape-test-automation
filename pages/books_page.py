from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.webdriver import WebDriver

class BooksPage:

    product_pod=(By.CSS_SELECTOR,".product_pod")
    h3_title=(By.CSS_SELECTOR, "h3 a")
    price_color=(By.CSS_SELECTOR, ".price_color")
    next_button=(By.CSS_SELECTOR,"li.next a")

    def __init__(self,browser:WebDriver):
        self.browser=browser

    def open_homepage(self):
        self.browser.get("https://books.toscrape.com/")

    def get_all_books(self):
        return self.browser.find_elements(*self.product_pod)

    def get_books_price(self):
       
        prices=self.browser.find_elements(*self.price_color)

        all_prices = []
        for price in prices:
            book_price = price.text.replace("£", "")
            book_price = float(book_price)
            all_prices.append(book_price)

        return all_prices
     
    def get_all_titles(self):

        books=self.get_all_books()

        website_titles = []
        for book in books:
            title = book.find_element(*self.h3_title).get_attribute("title")

            website_titles.append(title)
        
        return website_titles

    def get_all_href(self):

        books=self.get_all_books()

        all_links=[]
        for book in books:

            href=book.find_element(*self.h3_title).get_attribute("href")

            all_links.append(href)

        return all_links


    def get_all_titles_and_prices(self):

        books=self.get_all_books()

        website_books={}
        for book in books:
            title = book.find_element(*self.h3_title).get_attribute("title")
        
            price = book.find_element(*self.price_color).text
        
            price = float(price.replace("£", ""))
            website_books[title] = price

        return website_books

    def get_new_page(self):
        self.browser.find_element(*self.next_button).click()
    
    