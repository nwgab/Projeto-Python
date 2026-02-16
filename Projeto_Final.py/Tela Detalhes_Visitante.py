import customtkinter as ctk
from PIL import Image, ImageTk
import json
import subprocess

Tela7= ctk.set_appearance_mode("Light")
Tela7=ctk.CTk()
Tela7.title ("Zen-AI")
Tela7.geometry("600x800")


#Frame onde vai ficar as informações
frame_informações=ctk.CTkFrame(master=Tela7, fg_color="Light Grey", width=350, height=300)
frame_informações.place(x=110, y=300)

#Label das informações
listar_informações=ctk.CTkLabel(frame_informações, text="", font=("Segoe UI", 18), justify="left")
listar_informações.place(x=5, y=50)

#Label erro
não_encontrado=ctk.CTkLabel(Tela7, text="", font=("Segoe UI", 16),text_color="Red")
não_encontrado.place(x=190, y=650)

def mostrar_nomes():
    usuario_pesquisado = barra_pesquisa.get()

    #Limpar as informações anteriores
    listar_informações.configure(text="")
    não_encontrado.configure(text="")

    with open("cadastro.json", "r", encoding="utf-8") as file:
        usuarios = json.load(file)

    usuario_encontrado = None
    for user in usuarios:
        if user ["usuario"] == usuario_pesquisado:
            usuario_encontrado=user
            break
    
    if usuario_encontrado:
        info = (
            f"Nome: {usuario_encontrado['usuario']}\n"
            f"Idade: {usuario_encontrado['idade']}\n"
            f"CPF: {usuario_encontrado['cpf']}\n"
            f"Setor: {usuario_encontrado['setor']}\n"
            f"Tipo de Conta: {usuario_encontrado['tipo_conta']}"
        )
        listar_informações.configure(text=info)
    else:
        não_encontrado.configure(text="Usuário não encontrado")


logo=ctk.CTkImage(Image.open(r"assets/Logo Zen-AI PNG.png"), size=(150,150))
label_logo=ctk.CTkLabel(Tela7, image=logo, text="")
label_logo.place(x=200, y=0)

frame_consulta= ctk.CTkFrame(master=Tela7, width=200, height=30, fg_color="Light Grey")
frame_consulta.place(x=170, y=150)

consulta=ctk.CTkLabel(frame_consulta, text="Consulta", font=("Segoe UI", 20))
consulta.place(x=60, y=0)

barra_pesquisa=ctk.CTkEntry(frame_informações, placeholder_text="Pesquise o Usuário")
barra_pesquisa.place(x=0, y=10)

botão_pesquisar=ctk.CTkButton(frame_informações, text="Pesquisar", corner_radius=50, fg_color="Dark Grey", hover_color="Dark Grey", text_color="Black", command=mostrar_nomes)
botão_pesquisar.place(x=150, y=10)

#Def voltar
def voltar():
    Tela7.destroy()
    subprocess.Popen(["python", "Tela ADMIN.py"])

#Botão Voltar
voltar_b=ctk.CTkButton(Tela7, text="Voltar", corner_radius=50, fg_color="Light Grey", hover_color="Dark Grey", text_color="Black", font=("Arial",16), command=voltar)
voltar_b.place(x=200, y=700)



Tela7.resizable(False, False)
Tela7.mainloop()