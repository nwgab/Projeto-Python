import customtkinter as ctk
from PIL import Image, ImageTk
import os 
import subprocess
Tela7=ctk.CTk()
Tela7._set_appearance_mode=("Light")
Tela7.geometry("600x800")
Tela7.title("Zen-AI")

Tela7.attributes("-alpha", 0.0)
def fade_in():
    alpha = Tela7.attributes("-alpha")
    if alpha < 1:
        alpha += 2
        if alpha > 1.0:
            alpha = 1.0
            Tela7.attributes("-alpha", alpha)
            Tela7.after(1, fade_in)
fade_in()

frame_logs=ctk.CTkTextbox(master=Tela7, width=400, height=300)
frame_logs.place(x=90, y=220)

logo=ctk.CTkImage(Image.open(r"assets/Logo Zen-AI PNG.png"), size=(150,150))
label_logo=ctk.CTkLabel(Tela7,text="",image=logo)
label_logo.place(x=220,y=0)

frame_titulo=ctk.CTkLabel(master=Tela7, width=130, height=30, text="",fg_color="Light Grey", corner_radius=50)
frame_titulo.place(x=230,y=150)

titulo_logs=ctk.CTkLabel(frame_titulo, text="Logs do sistema", font=("Segoe UI", 16))
titulo_logs.place(x=10, y=0)

def carregar_logs_recentes():
    if os .path.exists("Log"):
        with open("Log", "r") as arquivo:
            return arquivo.read()
        return "Nenhum log encontrado",
        
def atualizar_logs():
    logs= carregar_logs_recentes()
    frame_logs.delete("1.0", "end")
    frame_logs.insert("1.0", logs)


#Def voltar
def voltar():
    Tela7.destroy()
    subprocess.Popen(["python", "Tela ADMIN.py"])

#Botão Voltar
voltar_b=ctk.CTkButton(Tela7, text="Voltar", corner_radius=50, fg_color="Light Grey", hover_color="Dark Grey", text_color="Black", font=("Arial",16), command=voltar)
voltar_b.place(x=220, y=700)

botao_atualizar=ctk.CTkButton(Tela7, text="Atualizar Logs", command=atualizar_logs, corner_radius=50, fg_color="Light Grey",hover_color="Dark Grey", text_color="Black")
botao_atualizar.place(x=220, y=600)

atualizar_logs()
Tela7.mainloop()