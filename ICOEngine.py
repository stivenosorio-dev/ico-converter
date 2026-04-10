
from pathlib import Path
from PIL import Image




# ──────────────────────────────────────────────
#  Lógica de conversión (sin UI)
# ──────────────────────────────────────────────
class ICOEngine:
    """Núcleo de conversión: independiente de la interfaz."""

    @staticmethod
    def validate_input(path: str) -> tuple[bool, str]:
        p = Path(path)
        if not p.exists():
            return False, "El archivo no existe."
        if not p.is_file():
            return False, "La ruta no corresponde a un archivo."
        if p.stat().st_size == 0:
            return False, "El archivo está vacío."
        try:
            with Image.open(path) as img:
                img.verify()
        except Exception as e:
            return False, f"Imagen inválida o corrupta: {e}"
        return True, "OK"

    @staticmethod
    def convert(
        input_path: str,
        output_path: str,
        sizes: list[int],
        progress_cb=None,
    ) -> tuple[bool, str]:
        """
        Convierte una imagen a .ico con múltiples tamaños.
        Retorna (éxito, mensaje).
        """
        try:
            with Image.open(input_path) as src:
                # Normalizar a RGBA para mejor compatibilidad
                if src.mode == "P":
                    src = src.convert("RGBA")
                elif src.mode not in ("RGBA", "RGB"):
                    src = src.convert("RGBA")

                frames: list[Image.Image] = []
                total = len(sizes)

                for i, size in enumerate(sizes):
                    resized = src.resize((size, size), Image.LANCZOS)
                    # ICO requiere modo RGBA o RGB
                    if resized.mode != "RGBA":
                        resized = resized.convert("RGBA")
                    frames.append(resized)

                    if progress_cb:
                        progress_cb(int((i + 1) / total * 100))

                # Guardar usando el primer frame como base
                frames[0].save(
                    output_path,
                    format="ICO",
                    sizes=[(s, s) for s in sizes],
                    append_images=frames[1:],
                )

            # Verificación post-conversión
            if not Path(output_path).exists():
                return False, "El archivo de salida no fue creado."
            if Path(output_path).stat().st_size < 50:
                return False, "El archivo generado parece estar vacío o corrupto."

            return True, "Conversión exitosa."

        except PermissionError:
            return False, "Sin permiso para escribir en la carpeta de destino."
        except OSError as e:
            return False, f"Error de sistema: {e}"
        except Exception as e:
            return False, f"Error inesperado: {e}"

    @staticmethod
    def get_image_info(path: str) -> dict:
        """Devuelve metadata básica de la imagen."""
        try:
            with Image.open(path) as img:
                return {
                    "size":   f"{img.width} × {img.height} px",
                    "mode":   img.mode,
                    "format": img.format or Path(path).suffix.upper().lstrip("."),
                    "file":   f"{Path(path).stat().st_size / 1024:.1f} KB",
                }
        except Exception:
            return {}

