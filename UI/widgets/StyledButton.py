import tkinter as tk
from config import C

class StyledButton(tk.Canvas):
    """Botón con esquinas redondeadas y efecto hover."""

    def __init__(self, parent, text, command=None,
                 fg=C["btn_text"], bg=C["accent"],
                 hover_bg=None, width=160, height=40,
                 radius=8, font_size=11, **kwargs):
        kwargs.pop("width", None)
        kwargs.pop("height", None)


        super().__init__(parent, width=width, height=height,
                         bg=C["bg"], highlightthickness=0, **kwargs)
        self._bg       = bg
        self._hover_bg = hover_bg or self._darken(bg)
        self._fg       = fg
        self._text     = text
        self._cmd      = command
        self._r        = radius
        self._width  = width
        self._height = height
        self._font     = ("Segoe UI", font_size, "bold")
        self._enabled  = True

        self._draw(self._bg)
        self.bind("<Enter>",    self._on_enter)
        self.bind("<Leave>",    self._on_leave)
        self.bind("<Button-1>", self._on_click)

    @staticmethod
    def _darken(hex_color: str) -> str:
        r = max(0, int(hex_color[1:3], 16) - 30)
        g = max(0, int(hex_color[3:5], 16) - 30)
        b = max(0, int(hex_color[5:7], 16) - 30)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _draw(self, bg):
        self.delete("all")
        r, w, h = self._r, self._width, self._height
        self.create_polygon(
            r, 0, w-r, 0, w, r, w, h-r, w-r, h, r, h, 0, h-r, 0, r,
            smooth=True, fill=bg, outline=""
        )
        color = self._fg if self._enabled else C["subtext"]
        self.create_text(w//2, h//2, text=self._text,
                         fill=color, font=self._font)

    def _on_enter(self, _):
        if self._enabled:
            self._draw(self._hover_bg)

    def _on_leave(self, _):
        self._draw(self._bg)

    def _on_click(self, _):
        if self._enabled and self._cmd:
            self._cmd()

    def set_enabled(self, val: bool):
        self._enabled = val
        self._draw(self._bg)
        self.config(cursor="arrow" if not val else "hand2")