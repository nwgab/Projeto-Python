#Importando a biblioteca
import customtkinter as ctk
#Importando Pillow para usar imagens
from PIL import Image, ImageTk
#Puxar tela 2 import
import subprocess
import time


#Configurando a aparencia da TELA1
Tela1= ctk.set_appearance_mode('Light')

#Criar Janela Principal
Tela1=ctk.CTk()
Tela1.title ("Zen-AI")
Tela1.geometry("600x800")
Tela1.attributes('-alpha', 1.0) 


#Carregar a imagem
imagem_pill= Image.open(r"assets/Logo Zen-AI PNG.png")
logo= ctk.CTkImage(dark_image=imagem_pill, size= (100,100))

def clicar_botão():
    def fade_out(Tela1):
        alpha = Tela1.attributes('-alpha')
        while alpha > 0:
            alpha -= 0.05
            if alpha < 0: alpha = 0
            Tela1.attributes('-alpha', alpha)
            Tela1.update()
            time.sleep(0.03)
    fade_out(Tela1)
    Tela1.destroy()
    subprocess.Popen(["python", "Tela Login.py"])

   





#Criando Botão Principal
Botão_Inicial= ctk.CTkButton (Tela1,fg_color="White",text="", image=logo, hover_color="White", width= 5000, height=5000, command=clicar_botão)
Botão_Inicial.pack(pady=10)

Tela1.resizable(False, False)
Tela1.mainloop()