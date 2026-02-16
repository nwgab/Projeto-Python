import customtkinter as ctk
from PIL import Image, ImageTk
from JsonInformaçõesVisitantes import mandar_lista
import json
from tkinter import filedialog
import subprocess
#Criando tela com animação de fade in
Tela5= ctk.set_appearance_mode("Light")

Tela5=ctk.CTk()
Tela5.title("Tela5")
Tela5.title ("Zen-AI")
Tela5.geometry("600x800")

Tela5.attributes("-alpha", 0.0)
def fade_in(step=0):
    alpha=Tela5.attributes("-alpha")
    if alpha < 1.0:
        alpha += 0.05
        Tela5.attributes("-alpha", alpha)
        Tela5.after(30, lambda: fade_in(step + 1))
fade_in()

#APLICANDO O JSON PARA PEGAR AS INFORMAÇÕES DE CADASTRO E MANDAR PARA CADASTRO.JSON
def salvar_cadastro():
    usuario= nome_entrada.get()
    idade=idade_entrada.get()
    cpf=cpf_entrada.get()
    setor=setor_escolha.get()
    tipo_conta=escolha_tipo_conta.get()
    
    if not all([usuario, idade, cpf, setor!= "Selecione o Setor", tipo_conta != "Selecione o Tipo de Conta"]):
        label_erro=ctk.CTkLabel(Tela5, text="Erro!, Preencha todas as Informações", text_color="Red")
        label_erro.place(x=40, y=750)
        return
    
    novo_visitante={
        "usuario": usuario,
        "idade": idade,
        "cpf": cpf, 
        "setor": setor,
        "tipo_conta":setor
    }

    lista_visitantes = mandar_lista()
    lista_visitantes.append(novo_visitante)

    caminhoDoarquivo= "cadastro.json"
    with open(caminhoDoarquivo, "w", encoding="utf-8") as arquivo:
        json.dump(lista_visitantes, arquivo, indent=4, ensure_ascii= False)


#Colocando a Logo no topo do app
logo=ctk.CTkImage(Image.open(r"assets/Logo Zen-AI PNG.png"), size=(150,150))
label_logo=ctk.CTkLabel(Tela5,text="",image=logo)
label_logo.place(x=220,y=0)

#Frame e label para escrever Nome:
frame_nome=ctk.CTkFrame(master=Tela5, width=220, height=35, corner_radius=50)
frame_nome.place(x=40, y=200)

nome_label=ctk.CTkLabel(frame_nome,text="Nome:", font=("Arial",16))
nome_label.place(x=10, y=3)

#Criar entrada do nome
nome_entrada=ctk.CTkEntry(frame_nome, font=("Arial",16))
nome_entrada.place(x=70, y=3)

#Criando frame e label para escrever idade:
frame_idade=ctk.CTkFrame(master=Tela5, width=220, height=35, corner_radius=50)
frame_idade.place(x=40, y=300)

idade_label=ctk.CTkLabel(frame_idade,text="Idade:", font=("Arial",16))
idade_label.place(x=10, y=3)

#Criando entrada idade
idade_entrada=ctk.CTkEntry(frame_idade, font=("Arial",16))
idade_entrada.place(x=70, y=3)

#Criando frame e label para escrever o CPF:
frame_cpf=ctk.CTkFrame(master=Tela5, width=220, height=35, corner_radius=50)
frame_cpf.place(x=40, y=400)

cpf_label=ctk.CTkLabel(frame_cpf,text="CPF:", font=("Arial",16))
cpf_label.place(x=10, y=3)

#Criando entrada cpf
cpf_entrada=ctk.CTkEntry(frame_cpf, font=("Arial",16))
cpf_entrada.place(x=70, y=3)

#Criando frame e label para Selecionar o Setor:
frame_setor=ctk.CTkFrame(master=Tela5, width=270, height=35, corner_radius=50, fg_color="Light Grey")
frame_setor.place(x=40, y=500)

setor_label=ctk.CTkLabel(frame_setor,text="Setor:", font=("Arial",16), fg_color="Light Grey")
setor_label.place(x=10, y=3)


#Criando a parte para o admin escolher o setor que o visitante pertence ou se é externo
#definindo a função chamada após a opção ser escolhida
def seleção(opção_escolhida):
    None

#Classificando quais serão as opções
opções = ["RH", "Producao", "TI", "Gerenciamento", "Visitante Externo"]

#Colocando onde realmente o admin fará a escolha
setor_escolha=ctk.CTkOptionMenu(frame_setor, values=opções, command=seleção, width=200, fg_color="Light Grey", text_color="Black", button_color="Light Grey", button_hover_color="Dark Grey")
setor_escolha.place(x=60, y=4)

setor_escolha.set("Selecione o Setor")


#Criando frame e label para Selecionar o Setor:
frame_tipo_conta=ctk.CTkFrame(master=Tela5, width=330 , height=35, corner_radius=50, fg_color="Light Grey")
frame_tipo_conta.place(x=40, y=600)

tipo_de_conta_label=ctk.CTkLabel(frame_tipo_conta,text="Tipo de Conta:", font=("Arial",16), fg_color="Light Grey")
tipo_de_conta_label.place(x=10, y=4)

#Aplicando onde o admin selecionara o Tipo da pessoa
def seleção_tipo_conta(opção_tipo_conta):
    None

#Tipos de Conta
tipos_de_conta= ["Visitante Interno", "Visitante Externo"]

#Classificando Tipo de conta
escolha_tipo_conta=ctk.CTkOptionMenu(frame_tipo_conta, values=tipos_de_conta, command=seleção_tipo_conta, width=200, fg_color="Light Grey", text_color="Black", button_color="Light Grey", button_hover_color="Dark Grey")
escolha_tipo_conta.place(x=120, y=5)

escolha_tipo_conta.set("Selecione o Tipo de Conta")

#Botão Concluir Cadastro
concluir_label=ctk.CTkButton(Tela5, text="Concluir Cadastro", font=("Arial",16), fg_color="Light Grey",hover_color="Dark Grey", text_color="Black", corner_radius=50, command=salvar_cadastro)
concluir_label.place(x=40, y=700)

#Def voltar
def voltar():
    Tela5.destroy()
    subprocess.Popen(["python", "Tela ADMIN.py"])

#Botão Voltar
voltar_b=ctk.CTkButton(Tela5, text="Voltar", corner_radius=50, fg_color="Light Grey", hover_color="Dark Grey", text_color="Black", font=("Arial",16), command=voltar)
voltar_b.place(x=200, y=700)

Tela5.resizable(False, False)
Tela5.mainloop()