import os
from pathlib import Path
import shutil
from plyer import notification

# 1. Configurar la carpeta (puedes cambiar "Prueba" por "Downloads")
carpeta_objetivo = Path.home() / "Downloads" / "VISA JAPAN" 

# 2. Definir categorías de extensiones
categorias = {

    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"], 
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],

}

extension_a_categoria = {}

for categoria, exts in categorias.items():
    for ext in exts:
        extension_a_categoria[ext.lower()] = categoria

# 3. Listar archivos
archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]

for archivo in archivos:
    ext = archivo.suffix.lower()
    categoria = extension_a_categoria.get(ext, "Otros")
    destino_dir = carpeta_objetivo / categoria
    destino_dir.mkdir(exist_ok=True)
    archivo.rename(destino_dir / archivo.name)
    print(f"Movido {archivo.name} a {categoria}")

notification.notify(
    title="Organización completada",
    message="Los archivos han sido organizados.",
    timeout=10
)