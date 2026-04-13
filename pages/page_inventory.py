from utils import Config

class inventory:
    def __init__(self, page):

        # Locators
        
        self.page = page
        self.inventory_container = "#inventory_container"
        self.inventory_items = "data-test=inventory-item-name"
        self.shopping_cart_link = "data-test=shopping-cart-link"
        self.shopping_cart_badge = "data-test=shopping-cart-badge"
        self.inventory_list = "data-test=inventory-list"
        self.sauce_labs_backpack_text = "Sauce Labs Backpack"
        self.products_text = "Products"
        self.sauce_labs_backpack_item = "data-test=add-to-cart-sauce-labs-backpack"
        self.cart_button = "data-test=shopping-cart-badge"
        


    def goto(self):
        self.page.goto(Config.BASE_URL)

    def click_cart(self):
        self.page.click(self.cart_button)

    def add_item_to_cart(self, item_name):
        self.page.locator(f"[data-test='inventory-item']:has-text('{item_name}')").locator("button").click()

    def item_validation(self, item_name):
        return self.page.locator(f"[data-test='inventory-item']:has-text('{item_name}')").is_visible()

    def is_item_in_cart(self, item_name):
        self.page.click(".shopping_cart_link")
        return self.page.locator(f"text={item_name}").is_visible()
    
    def empty_cart_validation(self):
        self.page.click(".shopping_cart_link")
        return self.page.locator("text=Your cart is empty").is_visible()
    
    