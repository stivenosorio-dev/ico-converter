import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
from pathlib import Path
from config import *
from UI.widgets.StyledButton import StyledButton
from UI.widgets.SizeCheckbox import SizeCheckbox
from UI.widgets.DropZone import DropZone
from ICOEngine import ICOEngine

# ──────────────────────────────────────────────
#  Ventana principal
# ──────────────────────────────────────────────
class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title(f"{APP_TITLE}  v{APP_VERSION}")
        self.geometry(f"{WIN_W}x{WIN_H}")
        
        # 1. PERMITIR REDIMENSIÓN Y ESTABLECER UN LÍMITE MÍNIMO
        self.resizable(True, True) 
        self.minsize(500, 480) # Evita que el usuario encoja la ventana hasta romper la UI
        
        self.configure(bg=C["bg"])
        self._center_window()

        self._input_path:  str = ""
        self._output_path: str = ""
        self._converting:  bool = False

        self._build_ui()

    # ── layout ──────────────────────────────
    def _build_ui(self):
        # ── Header ──
        hdr = tk.Frame(self, bg=C["surface"], height=50)
        hdr.pack(fill="x")
        tk.Label(hdr, text="⬡  ICO Converter",
                 font=("Segoe UI", 16, "bold"),
                 bg=C["surface"], fg=C["accent"]).pack(side="left", padx=20, pady=14)
        tk.Label(hdr, text=f"v{APP_VERSION}",
                 font=("Segoe UI", 9),
                 bg=C["surface"], fg=C["subtext"]).pack(side="right", padx=20)

        sep = tk.Frame(self, bg=C["accent"], height=2)
        sep.pack(fill="x")

        # ── Body ──
        body = tk.Frame(self, bg=C["bg"])
        body.pack(fill="both", expand=True, padx=24, pady=20)

        # 2. ZONA DROP RESPONSIVA (Removido width/height estáticos, añadido fill="both" y expand=True)
        self._drop = DropZone(body, self._on_file_selected) 
        self._drop.pack(fill="both", expand=True, pady=(0, 16))

        # Fila: output path
        row_out = tk.Frame(body, bg=C["bg"])
        row_out.pack(fill="x", pady=(0, 14))

        tk.Label(row_out, text="Guardar en:",
                 font=("Segoe UI", 10, "bold"),
                 bg=C["bg"], fg=C["text"]).pack(side="left")

        self._out_var = tk.StringVar(value="Misma carpeta que la imagen de origen")
        self._out_entry = tk.Entry(
            row_out, textvariable=self._out_var,
            font=("Segoe UI", 9),
            bg=C["surface"], fg=C["subtext"],
            insertbackground=C["text"],
            relief="flat", bd=0,
            highlightthickness=1,
            highlightbackground=C["border"],
            highlightcolor=C["accent"],
        )
        self._out_entry.pack(side="left", fill="x", expand=True, padx=(10, 8), ipady=5)

        StyledButton(row_out, "Examinar", self._browse_output,
                     bg=C["border"], hover_bg=C["hover"],
                     width=90, height=32, font_size=9).pack(side="left")

        # Tamaños ICO
        size_frame = tk.LabelFrame(
            body, text="  Tamaños a incluir  ",
            bg=C["bg"], fg=C["subtext"],
            font=("Segoe UI", 9),
            bd=1, relief="flat",
            highlightthickness=1,
            highlightbackground=C["border"],
        )
        size_frame.pack(fill="x", pady=(0, 16))

        inner = tk.Frame(size_frame, bg=C["bg"])
        # 3. CENTRADO FLUIDO (expand=True centra los checkboxes internamente)
        inner.pack(expand=True, padx=12, pady=8) 

        self._size_cbs: list[SizeCheckbox] = []
        for s in ICO_SIZES:
            cb = SizeCheckbox(inner, s)
            cb.pack(side="left", padx=8)
            self._size_cbs.append(cb)

        # Botones acción
        btn_row = tk.Frame(body, bg=C["bg"])
        btn_row.pack(fill="x", pady=(0, 14))

        self._btn_convert = StyledButton(
            btn_row, "✦  Convertir a ICO",
            command=self._start_conversion,
            width=200, height=42, font_size=11,
        )
        self._btn_convert.pack(side="left", expand=True, fill="x") # 4. El botón principal se estira

        self._btn_reset = StyledButton(
            btn_row, "Limpiar",
            command=self._reset,
            bg=C["border"], hover_bg=C["hover"],
            width=100, height=42, font_size=10,
        )
        self._btn_reset.pack(side="right", padx=(12, 0)) # El botón secundario se queda a la derecha

        # 5. BARRA DE PROGRESO RESPONSIVA (Removido length=630)
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor=C["surface"],
            background=C["accent"],
            thickness=8,
        )
        self._progress = ttk.Progressbar(
            body, style="Custom.Horizontal.TProgressbar",
            mode="determinate",
        )
        self._progress.pack(fill="x", pady=(0, 10))

        # Barra de estado
        self._status_var = tk.StringVar(value="Selecciona una imagen para comenzar.")
        self._status = tk.Label(
            body, textvariable=self._status_var,
            font=("Segoe UI", 9),
            bg=C["bg"], fg=C["subtext"],
            anchor="w",
        )
        self._status.pack(fill="x")

    # ── helpers ─────────────────────────────
    def _center_window(self):
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x  = (sw - WIN_W) // 2
        y  = (sh - WIN_H) // 2
        self.geometry(f"{WIN_W}x{WIN_H}+{x}+{y}")

    def _set_status(self, msg: str, color: str = C["subtext"]):
        self._status_var.set(msg)
        self._status.config(fg=color)

    def _set_progress(self, val: int):
        self._progress["value"] = val
        self.update_idletasks()

    # ── eventos ─────────────────────────────
    def _on_file_selected(self, path: str):
        ok, msg = ICOEngine.validate_input(path)
        if not ok:
            self._set_status(f"⚠  {msg}", C["error"])
            messagebox.showerror("Imagen inválida", msg)
            return

        self._input_path = path
        self._drop.set_preview(path)
        self._btn_convert.set_enabled(True)
        self._set_status(f"✓  Imagen cargada: {Path(path).name}", C["accent2"])

        # Proponer ruta de salida
        default_out = str(Path(path).with_suffix(".ico"))
        self._out_var.set(default_out)
        self._output_path = default_out

    def _browse_output(self):
        initial = self._output_path or str(Path.home())
        path = filedialog.asksaveasfilename(
            initialfile=Path(initial).name if initial else "output.ico",
            defaultextension=".ico",
            filetypes=[("Archivo ICO", "*.ico")],
        )
        if path:
            self._output_path = path
            self._out_var.set(path)

    def _get_selected_sizes(self) -> list[int]:
        return [cb.size for cb in self._size_cbs if cb.checked]

    def _start_conversion(self):
        if self._converting:
            return

        sizes = self._get_selected_sizes()
        if not sizes:
            messagebox.showwarning("Sin tamaños", "Selecciona al menos un tamaño.")
            return

        output = self._out_var.get().strip()
        if not output or output == "Misma carpeta que la imagen de origen":
            output = str(Path(self._input_path).with_suffix(".ico"))
        if not output.lower().endswith(".ico"):
            output += ".ico"
        self._output_path = output

        self._converting = True
        self._btn_convert.set_enabled(False)
        self._set_status("⏳  Convirtiendo...", C["warning"])
        self._set_progress(0)

        thread = threading.Thread(target=self._run_conversion,
                                  args=(sizes,), daemon=True)
        thread.start()

    def _run_conversion(self, sizes: list[int]):
        ok, msg = ICOEngine.convert(
            self._input_path,
            self._output_path,
            sizes,
            progress_cb=lambda v: self.after(0, self._set_progress, v),
        )
        self.after(0, self._on_conversion_done, ok, msg)

    def _on_conversion_done(self, ok: bool, msg: str):
        self._converting = False
        self._btn_convert.set_enabled(True)

        if ok:
            self._set_progress(100)
            self._set_status(f"✅  {msg}  →  {Path(self._output_path).name}",
                             C["success"])
            result = messagebox.askyesno(
                "¡Conversión exitosa!",
                f"Archivo guardado en:\n{self._output_path}\n\n¿Abrir carpeta?",
            )
            if result:
                os.startfile(str(Path(self._output_path).parent))
        else:
            self._set_progress(0)
            self._set_status(f"❌  {msg}", C["error"])
            messagebox.showerror("Error en la conversión", msg)

    def _reset(self):
        self._input_path  = ""
        self._output_path = ""
        self._converting  = False
        self._drop.reset()
        self._out_var.set("Misma carpeta que la imagen de origen")
        self._btn_convert.set_enabled(False)
        self._set_progress(0)
        self._set_status("Selecciona una imagen para comenzar.")

