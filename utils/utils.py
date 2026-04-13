
class BasePage:
    def __init__(self, page):
        self.page = page
        self.page_title = "Swag Labs"

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, text):
        self.page.locator(locator).fill(text)

    def get_text(self, locator):
        return self.page.locator(locator).text_content()
    