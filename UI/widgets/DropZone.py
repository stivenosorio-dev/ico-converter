from pathlib import Path
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from config import C, SUPPORTED_FORMATS
from ICOEngine import ICOEngine



class DropZone(tk.Frame):
    """Zona de arrastrar-y-soltar / clic para seleccionar."""

    def __init__(self, parent, on_file_selected, **kwargs):
        super().__init__(parent, bg=C["surface"],
                         highlightthickness=2,
                         highlightbackground=C["border"],
                         **kwargs)
        self._cb = on_file_selected
        self._build()
        self.bind("<Button-1>", lambda _: self._browse())
        self.bind("<Enter>",    self._hover_in)
        self.bind("<Leave>",    self._hover_out)

    def _build(self):
        self._icon_lbl = tk.Label(self, text="🖼️", font=("Segoe UI Emoji", 32),
                                  bg=C["surface"], fg=C["subtext"])
        self._icon_lbl.pack(pady=(28, 4))

        self._title_lbl = tk.Label(self,
                                   text="Arrastra una imagen aquí",
                                   font=("Segoe UI", 13, "bold"),
                                   bg=C["surface"], fg=C["text"])
        self._title_lbl.pack()

        self._sub_lbl = tk.Label(self,
                                 text="o haz clic para seleccionar\n"
                                      "PNG · JPG · GIF · BMP · WebP · TIFF",
                                 font=("Segoe UI", 9),
                                 bg=C["surface"], fg=C["subtext"],
                                 justify="center")
        self._sub_lbl.pack(pady=(4, 28))

        for w in (self._icon_lbl, self._title_lbl, self._sub_lbl):
            w.bind("<Button-1>", lambda _: self._browse())
            w.bind("<Enter>",    self._hover_in)
            w.bind("<Leave>",    self._hover_out)

    def _browse(self):
        path = filedialog.askopenfilename(filetypes=SUPPORTED_FORMATS)
        if path:
            self._cb(path)

    def _hover_in(self, _):
        self.config(highlightbackground=C["accent"])
        self._icon_lbl.config(fg=C["accent"])

    def _hover_out(self, _):
        self.config(highlightbackground=C["border"])
        self._icon_lbl.config(fg=C["subtext"])

    def set_preview(self, path: str):
        """Muestra miniatura de la imagen seleccionada."""
        try:
            img = Image.open(path).resize((80, 80), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self._icon_lbl.config(image=photo, text="")
            self._icon_lbl.image = photo
            name = Path(path).name
            self._title_lbl.config(text=name, fg=C["accent2"])
            info = ICOEngine.get_image_info(path)
            self._sub_lbl.config(
                text=f"{info.get('size','?')}  ·  {info.get('format','?')}  ·  {info.get('file','?')}",
                fg=C["subtext"]
            )
        except Exception:
            pass

    def reset(self):
        self._icon_lbl.config(image="", text="🖼️", fg=C["subtext"])
        self._title_lbl.config(text="Arrastra una imagen aquí", fg=C["text"])
        self._sub_lbl.config(
            text="o haz clic para seleccionar\n"
                 "PNG · JPG · GIF · BMP · WebP · TIFF",
            fg=C["subtext"]
        )
