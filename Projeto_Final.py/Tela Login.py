import customtkinter as ctk
from PIL import Image, ImageTk
from JsonUsuarios import verificar_login_LOGS
import subprocess
from JsonUsuarios import carregar_lista
app= ctk.set_appearance_mode("Light")

app = ctk.CTk()
app.title("Login")
app.geometry("600x800")


app.attributes("-alpha", 0.0)
def fade_in():
    alpha = app.attributes("-alpha")
    if alpha < 0.1:
        alpha += 0.1
        if alpha > 1.0:
            alpha = 1.0
        app.attributes("-alpha", alpha)
        app.after(1, fade_in)
fade_in()

app.attributes('-alpha', 1.0) 

imagem_fundo= ctk.CTkImage(Image.open(r"assets/Logo Zen-AI PNG.png"), size=(400,350))

label_imagem_fundo= ctk.CTkLabel(app, image=imagem_fundo, text='')
label_imagem_fundo.place(x=100, y=0)

# Elementos da interface

campo_usuario = ctk.CTkEntry(app, placeholder_text="Digite usuário",font=("Arial",20),width=400, height=40,corner_radius=50)
campo_usuario.place(x=100, y=430)

campo_cpf = ctk.CTkEntry(app, placeholder_text="Digite seu cpf",font=("Arial",20),show="*", width=400, height=40, corner_radius=50)
campo_cpf.place(x=100, y=480)


Login_Label= ctk.CTkLabel(app,text="Login",font=("Arial",17))
Login_Label.place(x=280, y=400)

erro_label= ctk.CTkLabel(app, text="", font=("Segoe UI", 16), text_color="Red")
erro_label.place(x=40, y=700)
                         

#json aplicado
def tentar_login():
    erro_label.configure(text="")
    usuario = campo_usuario.get()
    cpf = campo_cpf.get()

    usuario_logado= verificar_login_LOGS(usuario, cpf)
    if usuario_logado:
        tipo_conta = usuario_logado.get("tipo_conta")

        if tipo_conta == "administrador":
            app.destroy()
            subprocess.Popen(["python", "Tela ADMIN.py"])
            
        else:
            app.destroy()
            import customtkinter as ctk
            from PIL import Image, ImageTk
            #Criando tela com animação de fade in
            Tela6= ctk.set_appearance_mode("Light")

            Tela6=ctk.CTk()
            Tela6.title ("Zen-AI")
            Tela6.geometry("600x800")
            Tela6.attributes("-alpha", 0.0)

            def fade_in():
                alpha = Tela6.attributes("-alpha")
                if alpha < 1:
                    alpha += 1
                    if alpha > 1.0:
                        alpha = 1.0
                    Tela6.attributes("-alpha", alpha)
                    Tela6.after(1, fade_in)
            fade_in()


            logo= ctk.CTkImage(Image.open(r"assets/Logo Zen-AI PNG.png"), size= (150, 150))
            logo_label=ctk.CTkLabel(Tela6, image=logo, text="")
            logo_label.place(x=220, y=0)

            frame_bem_vindo= ctk.CTkFrame(master=Tela6, width=100, height=30, corner_radius=10, fg_color="Light Grey")
            frame_bem_vindo.place(x=240, y=180)

            label_bem_vindo= ctk.CTkLabel(frame_bem_vindo, text= "Bem Vindo!",font=("Segoe UI", 16), fg_color="Light Grey")
            label_bem_vindo.place(x=8, y=0)

            frame_informações= ctk.CTkFrame(master=Tela6, fg_color="Light Grey", width=300, height=300 )
            frame_informações.place(x=145, y=270)

            frame_nome= ctk.CTkFrame(frame_informações, fg_color="Dark Grey", width=130, height=35, corner_radius=50)
            frame_nome.place(x=15, y=40)

            label_nome= ctk.CTkLabel(frame_nome,text= usuario, font=("Segoe UI", 16), corner_radius=50)
            label_nome.place(x=5, y=3)

            frame_tipo_conta= ctk.CTkFrame(frame_informações, fg_color="Dark Grey", width=280, height=35, corner_radius=50)
            frame_tipo_conta.place(x=15, y=100)

            label_tipo_conta= ctk.CTkLabel(frame_tipo_conta,text=f"Acesso a locais de: {tipo_conta}",  font=("Segoe UI", 16), corner_radius=50, height=20)
            label_tipo_conta.place(x=4, y=4)

            frame_documento= ctk.CTkFrame(frame_informações, fg_color="Dark Grey", width=280, height=35, corner_radius=50)
            frame_documento.place(x=15, y=160)

            label_documento= ctk.CTkLabel(frame_documento,text=f"CPF: {cpf}",  font=("Segoe UI", 16), corner_radius=50, height=20)
            label_documento.place(x=4, y=4)
            
            #Def voltar
            def voltar():
                Tela6.destroy()
                subprocess.Popen(["python", "Tela Login.py"])

            #Botão Voltar
            voltar_b=ctk.CTkButton(Tela6, text="Sair", corner_radius=50, fg_color="Light Grey", hover_color="Dark Grey", text_color="Black", font=("Arial",16), command=voltar)
            voltar_b.place(x=200, y=700)


            Tela6.resizable(False, False)
            Tela6.mainloop()
    else:
     erro_label.configure(text="Usuário ou CPF inválido. Tente novamente.")
    
        
botao_entrar = ctk.CTkButton(app, width= 200, height= 50,fg_color="light grey", hover_color="Dark Grey", text="Entrar",font=("Arial",15), text_color="black", command=tentar_login, corner_radius=50 )
botao_entrar.place(x=190, y=600)


app.resizable(False, False)
app.mainloop()
