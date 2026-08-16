import customtkinter as ctk





class LoginWindow:



    def __init__(self):



        # Configuración

        ctk.set_appearance_mode("light")

        ctk.set_default_color_theme("blue")



        # Ventana

        self.app = ctk.CTk()



        self.app.title("Sistema Contable - Login")

        self.app.geometry("900x550")

        self.app.resizable(False, False)





        # Título



        titulo = ctk.CTkLabel(

            self.app,

            text="SISTEMA CONTABLE",

            font=("Arial", 30, "bold")

        )



        titulo.pack(pady=(50, 10))





        subtitulo = ctk.CTkLabel(

            self.app,

            text="Inicio de Sesión",

            font=("Arial", 20)

        )



        subtitulo.pack(pady=(0, 30))





        # Usuario



        self.usuario = ctk.CTkEntry(

            self.app,

            width=300,

            height=40,

            placeholder_text="Usuario"

        )



        self.usuario.pack(pady=10)





        # Contraseña



        self.password = ctk.CTkEntry(

            self.app,

            width=300,

            height=40,

            placeholder_text="Contraseña",

            show="*"

        )



        self.password.pack(pady=10)





        # Botón ingresar



        boton = ctk.CTkButton(

            self.app,

            text="Iniciar Sesión",

            width=300,

            height=45,

            command=self.ingresar

        )



        boton.pack(pady=30)





        # Mensaje de error



        self.mensaje = ctk.CTkLabel(

            self.app,

            text="",

            font=("Arial", 14)

        )



        self.mensaje.pack()





        self.app.mainloop()







    def ingresar(self):



        usuario = self.usuario.get()

        contraseña = self.password.get()





        if usuario == "admin" and contraseña == "1234":



            # Cerrar login

            self.app.destroy()





            # Abrir menú principal

            from menu import MenuPrincipal

            MenuPrincipal()





        else:



            self.mensaje.configure(

                text="Usuario o contraseña incorrectos",

                text_color="red"

            ) 