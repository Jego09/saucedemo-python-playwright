class checkout_overview:
    def __init__(self, page):
        self.page = page
        self.finish_button = "data-test=finish"
        self.message_thank_you = "Thank you for your order!"


    def click_finish_button(self):
        self.page.locator(self.finish_button).click()

