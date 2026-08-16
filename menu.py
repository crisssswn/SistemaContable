import customtkinter as ctk

from modules.dashboard import Dashboard
from modules.clientes import Clientes
from modules.productos import Productos
from modules.facturacion import Facturacion
from modules.ingresos import Ingresos
from modules.gastos import Gastos
from modules.reportes import Reportes
from modules.rol_pagos import RolPagos


class MenuPrincipal:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.app = ctk.CTk()
        self.app.title("Sistema Contable")
        self.app.geometry("1200x700")

        self.app.protocol("WM_DELETE_WINDOW", self.cerrar)

        # ==========================
        # MENÚ LATERAL
        # ==========================

        self.menu = ctk.CTkFrame(
            self.app,
            width=220,
            corner_radius=0
        )
        self.menu.pack(side="left", fill="y")

        titulo = ctk.CTkLabel(
            self.menu,
            text="🏢\nSistema\nContable",
            font=("Arial", 22, "bold")
        )
        titulo.pack(pady=30)

        botones = [
            ("🏠 Dashboard", "dashboard"),
            ("👥 Clientes", "clientes"),
            ("📦 Productos", "productos"),
            ("🧾 Facturación", "facturacion"),
            ("💰 Ingresos", "ingresos"),
            ("💸 Gastos", "gastos"),
            ("📊 Reportes", "reportes"),
            ("👨‍💼 Rol de pagos", "rol")
        ]

        for texto, pagina in botones:

            boton = ctk.CTkButton(
                self.menu,
                text=texto,
                width=180,
                command=lambda p=pagina: self.cambiar_pagina(p)
            )

            boton.pack(pady=7)

        # ==========================
        # CONTENIDO
        # ==========================

        self.contenido = ctk.CTkFrame(self.app)
        self.contenido.pack(
            side="right",
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.cambiar_pagina("dashboard")

        self.app.mainloop()

    # ==========================
    # CAMBIAR PÁGINA
    # ==========================

    def cambiar_pagina(self, pagina):

        for widget in self.contenido.winfo_children():
            widget.destroy()

        if pagina == "dashboard":

            Dashboard(self.contenido)

        elif pagina == "clientes":

            Clientes(self.contenido)

        elif pagina == "productos":

            Productos(self.contenido)

        elif pagina == "facturacion":

            Facturacion(self.contenido)

        elif pagina == "ingresos":

            Ingresos(self.contenido)

        elif pagina == "gastos":

            Gastos(self.contenido)

        elif pagina == "reportes":

            Reportes(self.contenido)

        elif pagina == "rol":

            RolPagos(self.contenido)

        else:

            texto = ctk.CTkLabel(
                self.contenido,
                text="Módulo en construcción",
                font=("Arial", 30, "bold")
            )

            texto.pack(expand=True)

    # ==========================
    # CERRAR
    # ==========================

    def cerrar(self):

        self.app.destroy()