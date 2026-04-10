"""
ICO Converter - Herramienta para convertir imágenes a formato .ico
Autor: Jorge Stiven Osorio - Ing
Versión: 1.0.0
"""

from tkinter import messagebox
import sys
from config import *
from app import App

try:
    from PIL import Image, ImageTk
except ImportError:
    messagebox.showerror(
        "Dependencia faltante",
        "Pillow no está instalado.\nEjecuta: pip install Pillow"
    )
    sys.exit(1)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()