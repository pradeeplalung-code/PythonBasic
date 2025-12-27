from bs4 import BeautifulSoup

from locators.all_books_page import AllBooksPageLocators

class AllBooksPage:
    def __init__(self, page_content):
        self.soup = BeautifulSoup(page_content, 'html.parser')

        @property
        def books(self):
            return self.soup.select(AllBooksPageLocators)

