#Importando as coisas nescessária

import customtkinter as ctk
from PIL import Image, ImageTk
import subprocess
import json

#Criando tela com animação de fade in
Tela3= ctk.set_appearance_mode("Light")

Tela3=ctk.CTk()
Tela3.title("Tela3")
Tela3.title ("Zen-AI")
Tela3.geometry("600x800")

Tela3.attributes("-alpha", 0.0)
def fade_in(step=0):
    alpha=Tela3.attributes("-alpha")
    if alpha < 1.0:
        alpha += 0.05
        Tela3.attributes("-alpha", alpha)
        Tela3.after(30, lambda: fade_in(step + 1))
fade_in()
#Colocando a Logo do Zen-Ai
logo= ctk.CTkImage(Image.open(r"assets/Logo Zen-AI PNG.png"), size=(150,150))

label_logo= ctk.CTkLabel(Tela3, image=logo, text='')
label_logo.place(x=220, y=0)

#Criando o frame e a label para escrever bem vindo
frame_bem_vindo= ctk.CTkFrame(master=Tela3, width=100, height=30, corner_radius=10, fg_color="Light Grey")
frame_bem_vindo.place(x=240, y=180)

label_bem_vindo= ctk.CTkLabel(Tela3, text= "Bem Vindo!",font=("Segoe UI", 16), fg_color="Light Grey")
label_bem_vindo.place(x=250, y=180)



#Função para clicar no botão e mostrar os nomes cadastrados no sistema
def mostrar_nomes():
    with open("cadastro.json", "r") as file:
        usuarios = json.load(file)
        nomes = [user["usuario"] for user in usuarios]
        texto = " , ".join(nomes) 
    listar_visitantes_texto.configure(text=texto)

    for nome in nomes:
        label = ctk.CTkLabel(scroll_frame, text=nome, font=("Arial Bold", 16))
        label.pack(pady=2, padx=5)
    botão_listar_visitantes.configure(state="disabled")

scrollable_container = ctk.CTkScrollableFrame(Tela3, width=300, height=150)
scrollable_container.place(x=130, y=300)

scroll_frame = scrollable_container



listar_visitantes_texto= ctk.CTkLabel(Tela3,text="", text_color="light grey")
listar_visitantes_texto.place(x=240, y=3000)

    


botão_listar_visitantes= ctk.CTkButton(Tela3, text="Listar/Consultar Usuarios", corner_radius=50, fg_color="light grey", hover_color="Dark grey",font=("Arial",15), text_color="black",command=mostrar_nomes)
botão_listar_visitantes.place(x=190, y=250)




def botão_configuração_clique():
    Tela3.destroy()
    subprocess.Popen(["python", "Tela Configurações.py"])

def botão_cadastro():
    Tela3.destroy()
    subprocess.Popen(["python", "Tela Cadastro.py"])
def consulta():
    Tela3.destroy()
    subprocess.Popen(["python", "Tela Detalhes_Visitante.py"])


botão_novo_cadastro=ctk.CTkButton(Tela3,text="Cadastre um novo usuario/administrador", font=("Arial", 16), corner_radius=50, fg_color="Light grey", hover_color="Dark grey", text_color="black",command=botão_cadastro)
botão_novo_cadastro.place(x=135, y=600)


botão_mais_funções=ctk.CTkButton(Tela3, text="Consultar Usuários", font=("Arial",16,),corner_radius=50, fg_color="Light grey", hover_color="Dark grey", text_color="black", command=consulta)
botão_mais_funções.place(x=215, y=650)


#Def voltar
def voltar():
    Tela3.destroy()
    subprocess.Popen(["python", "Tela Login.py"])

#Botão Voltar
voltar_b=ctk.CTkButton(Tela3, text="Sair", corner_radius=50, fg_color="Light Grey", hover_color="Dark Grey", text_color="Black", font=("Arial",16), command=voltar)
voltar_b.place(x=220, y=700)

#Função mudar para Tela Logs.py
def consultar_logs_tela():
    subprocess.Popen(["python", "Tela Logs.py"])
    Tela3.destroy()

#Botão logs
consultar_logs=ctk.CTkButton(Tela3, text="Consultar Logs de Acesso",corner_radius=50, fg_color="Light Grey", hover_color="Dark Grey", text_color="Black", font=("Arial",16), command=consultar_logs_tela)
consultar_logs.place(x=190, y=550)
Tela3.resizable(False, False)
Tela3.mainloop()