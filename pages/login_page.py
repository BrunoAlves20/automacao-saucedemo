class LoginPage:
    def __init__(self, page):
        self.page = page
        # Mapeamento de elementos
        self.username_input = page.locator("[data-test='username']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error_message = page.locator("[data-test='error']")

    def acessar_pagina(self):
        self.page.goto("https://www.saucedemo.com/")

    def fazer_login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        
    def obter_mensagem_erro(self):
        return self.error_message.inner_text()