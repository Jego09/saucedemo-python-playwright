class customer_information:
    def __init__(self, page):
        self.page = page
        self.first_name_input = "data-test=firstName"
        self.last_name_input = "data-test=lastName"
        self.postal_code_input = "data-test=postalCode"
        self.continue_button = "data-test=continue"

    def fill_customer_information(self, first_name, last_name, postal_code):
        self.page.locator(self.first_name_input).fill(first_name)
        self.page.locator(self.last_name_input).fill(last_name)
        self.page.locator(self.postal_code_input).fill(postal_code)

    def click_continue_button(self):
        self.page.locator(self.continue_button).click()