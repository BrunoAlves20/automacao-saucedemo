class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.titulo_pagina = page.locator(".title")
        self.botao_add_carrinho = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.icone_carrinho = page.locator(".shopping_cart_link")

    def adicionar_mochila_ao_carrinho(self):
        self.botao_add_carrinho.click()

    def ir_para_carrinho(self):
        self.icone_carrinho.click()