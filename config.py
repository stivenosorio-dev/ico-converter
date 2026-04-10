# ──────────────────────────────────────────────
#  Constantes y configuración
# ──────────────────────────────────────────────
APP_TITLE   = "ICO Converter"
APP_VERSION = "1.0.0"
WIN_W, WIN_H = 680, 520

SUPPORTED_FORMATS = [
    ("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp *.webp *.tiff *.tga"),
    ("PNG",  "*.png"),
    ("JPEG", "*.jpg *.jpeg"),
    ("GIF",  "*.gif"),
    ("BMP",  "*.bmp"),
    ("WebP", "*.webp"),
    ("TIFF", "*.tiff"),
    ("TGA",  "*.tga"),
    ("Todos los archivos", "*.*"),
]

ICO_SIZES = [16, 24, 32, 48, 64, 128, 256]

# Paleta de colores
C = {
    "bg":        "#0f0f13",
    "surface":   "#1a1a24",
    "border":    "#2a2a3a",
    "accent":    "#7c6af7",
    "accent2":   "#4ecdc4",
    "text":      "#e8e8f0",
    "subtext":   "#8888aa",
    "success":   "#4ade80",
    "error":     "#f87171",
    "warning":   "#fbbf24",
    "hover":     "#2d2d42",
    "btn_text":  "#ffffff",
}