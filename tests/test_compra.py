from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_adicionar_produto_e_finalizar_compra(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    # 1. Login
    login_page.acessar_pagina()
    login_page.fazer_login("standard_user", "secret_sauce")

    # 2. Adicionar produto e ir para o carrinho
    inventory_page.adicionar_mochila_ao_carrinho()
    inventory_page.ir_para_carrinho()

    # 3. Processo de Checkout
    cart_page.iniciar_checkout()
    cart_page.preencher_dados_pessoais("Bruno", "Ferreira", "71000000")
    cart_page.finalizar_compra()

    # 4. Validação final
    assert cart_page.mensagem_sucesso.is_visible()
    assert "Thank you for your order!" in cart_page.mensagem_sucesso.inner_text()