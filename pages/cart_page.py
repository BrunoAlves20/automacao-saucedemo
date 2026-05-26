class CartPage:
    def __init__(self, page):
        self.page = page
        self.botao_checkout = page.locator("[data-test='checkout']")
        self.input_nome = page.locator("[data-test='firstName']")
        self.input_sobrenome = page.locator("[data-test='lastName']")
        self.input_cep = page.locator("[data-test='postalCode']")
        self.botao_continuar = page.locator("[data-test='continue']")
        self.botao_finalizar = page.locator("[data-test='finish']")
        self.mensagem_sucesso = page.locator(".complete-header")

    def iniciar_checkout(self):
        self.botao_checkout.click()

    def preencher_dados_pessoais(self, nome, sobrenome, cep):
        self.input_nome.fill(nome)
        self.input_sobrenome.fill(sobrenome)
        self.input_cep.fill(cep)
        self.botao_continuar.click()

    def finalizar_compra(self):
        self.botao_finalizar.click()