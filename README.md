# ⬡ ICO Converter

> Herramienta de escritorio para convertir imágenes a formato `.ico` con múltiples resoluciones, construida con Python y Tkinter.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Pillow](https://img.shields.io/badge/Pillow-10%2B-green?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?style=flat-square&logo=windows)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📸 Vista general

ICO Converter es una aplicación de escritorio liviana que permite convertir imágenes en distintos formatos a íconos `.ico` válidos compatibles con Windows Explorer, accesos directos, ejecutables y aplicaciones web (`favicon.ico`).

---

## ✨ Funcionalidades

| Característica | Detalle |
|---|---|
| **Formatos de entrada** | PNG, JPG/JPEG, GIF, BMP, WebP, TIFF, TGA |
| **Tamaños ICO** | 16, 24, 32, 48, 64, 128, 256 px (seleccionables) |
| **Multi-resolución** | Un solo `.ico` con todos los tamaños elegidos |
| **Vista previa** | Miniatura + metadata de la imagen cargada |
| **Manejo de errores** | Validación de entrada, permisos, archivos corruptos |
| **Progreso en tiempo real** | Barra de progreso durante la conversión |
| **Abrir carpeta** | Opción de abrir el directorio de salida al terminar |

---

## 🚀 Instalación

### Requisitos previos

- Python **3.10** o superior
- pip

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/ico-converter.git
cd ico-converter

# 2. (Opcional) Crear entorno virtual
python -m venv .venv
.venv\Scripts\activate      # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la aplicación
python ico_converter.py
```

> **Nota:** Tkinter viene incluido con la instalación estándar de Python en Windows. Si usas Linux, instala con `sudo apt-get install python3-tk`.

---

## 🖥️ Uso

1. **Arrastra** una imagen sobre la zona central *o* haz clic para abrir el explorador de archivos.
2. **Verifica** la ruta de salida (se rellena automáticamente con el mismo directorio de la imagen).
3. **Selecciona** los tamaños que deseas incluir en el `.ico`.
4. Haz clic en **✦ Convertir a ICO**.
5. Al terminar, confirma si deseas abrir la carpeta de destino.

---

## 🏗️ Arquitectura del proyecto

```
ico-converter/
├── ico_converter.py   # Aplicación principal (UI + lógica)
├── requirements.txt   # Dependencias
├── README.md          # Documentación
└── .gitignore         # Exclusiones de Git
```

El código sigue el principio de **separación de responsabilidades**:

- **`ICOEngine`** – Lógica pura de conversión y validación (sin dependencias de UI).
- **`App`** (tk.Tk) – Ventana principal y coordinación.
- **Widgets personalizados** (`StyledButton`, `DropZone`, `SizeCheckbox`) – Componentes reutilizables.

---

## 🛠️ Tecnologías

- **[Python](https://python.org)** – Lenguaje principal
- **[Tkinter](https://docs.python.org/3/library/tkinter.html)** – Interfaz gráfica (incluido en stdlib)
- **[Pillow](https://python-pillow.org/)** – Procesamiento y conversión de imágenes

---

## 📄 Licencia

Distribuido bajo la licencia **MIT**. Consulta [`LICENSE`](LICENSE) para más información.

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Pasos:

1. Haz un **fork** del repositorio.
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`.
3. Realiza tus cambios y haz commit: `git commit -m "feat: descripción del cambio"`.
4. Envía un pull request.

---

<p align="center">Hecho con ❤️ y Python</p>