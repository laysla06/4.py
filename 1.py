import flet as lala
import csv


def main(page:lala.Page):
    page.title = "cadastro login"
    def clique(e):
        valor_longi = texto_login.value
        valor_senha = texto_senha.value
        # INSERIR NO CSV OS DADOS SALVOS
    
    
    texto_login = lala.TextField(label="login")
    texto_senha = lala.TextField(label = "senha" , password=True,can_reveal_password=True)

    botao = lala.ElevatedButton("cadastro" , on_click=clique)

    page.add(texto_login,texto_senha,botao)

lala.app(target=main)

