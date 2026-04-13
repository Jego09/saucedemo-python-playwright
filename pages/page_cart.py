from utils import Config

class cart:

    def __init__(self, page):

        self.page = page
        self.button_continue_shopping = "data-test=continue-shopping" 
        self.button_checkout_button = "data-test=checkout"

    def goto(self):
        self.page.goto(Config.BASE_URL)


    def click_remove_cart(self, item_name):
        formatted_name = item_name.lower().replace(" ", "-")
        self.page.locator(f"[data-test='remove-{formatted_name}']").click()

    def empty_cart_validation(self):
        return self.page.locator("text=Remove").is_visible()
    
    def click_continue_shopping(self):
        self.page.locator(self.button_continue_shopping).click()

    def click_checkout_button(self):
        self.page.locator(self.button_checkout_button).click()