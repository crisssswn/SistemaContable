import customtkinter as ctk
from login import LoginWindow


# =============================
# CONFIGURACIÓN CUSTOMTKINTER
# =============================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# =============================
# INICIO DEL SISTEMA
# =============================

if __name__ == "__main__":

    LoginWindow()