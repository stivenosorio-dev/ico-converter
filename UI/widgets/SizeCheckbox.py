import tkinter as tk
from config import C

class SizeCheckbox(tk.Frame):
    """Checkbox estilizado para selección de tamaños ICO."""

    def __init__(self, parent, size: int, **kwargs):
        super().__init__(parent, bg=C["surface"], **kwargs)
        self.size = size
        self.var  = tk.BooleanVar(value=size in (32, 48, 64, 256))

        self._cb = tk.Checkbutton(
            self,
            text=f"{size}×{size}",
            variable=self.var,
            bg=C["surface"],
            fg=C["text"],
            selectcolor=C["accent"],
            activebackground=C["surface"],
            activeforeground=C["text"],
            font=("Segoe UI", 9),
            bd=0,
            highlightthickness=0,
            cursor="hand2",
        )
        self._cb.pack()

    @property
    def checked(self) -> bool:
        return self.var.get()
