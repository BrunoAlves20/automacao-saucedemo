from pages.login_page import LoginPage

def test_login_com_sucesso(page):
    login_page = LoginPage(page)
    login_page.acessar_pagina()
    login_page.fazer_login("standard_user", "secret_sauce")
    
    # Valida se a URL mudou para a página de inventário
    assert page.url == "https://www.saucedemo.com/inventory.html"

def test_login_com_falha(page):
    login_page = LoginPage(page)
    login_page.acessar_pagina()
    login_page.fazer_login("locked_out_user", "secret_sauce")
    
    # Valida a mensagem de erro
    assert login_page.error_message.is_visible()
    assert "Epic sadface: Sorry, this user has been locked out." in login_page.obter_mensagem_erro()