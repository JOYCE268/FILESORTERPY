import json
import shutil
from pathlib import Path

CONFIG_PATH = Path(__file__).parent / "config" / "folders.json"

def load_config():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⛔ No se encontró el archivo de configuración: {CONFIG_PATH}")
        return {}

def classify_file(file_path: Path, config: dict) -> str:
    ext = file_path.suffix.lower()
    for folder, extensions in config.items():
        if ext in extensions:
            return folder
    return "Otros"

def sort_files(source_folder: Path):
    config = load_config()
    if not source_folder.exists() or not source_folder.is_dir():
        print(f"⛔ La carpeta especificada no existe: {source_folder}")
        return

    moved = 0
    for item in source_folder.iterdir():
        if item.is_file():
            target_folder_name = classify_file(item, config)
            destination = source_folder / target_folder_name
            destination.mkdir(exist_ok=True)
            try:
                shutil.move(str(item), destination / item.name)
                print(f"✅ {item.name} → {target_folder_name}")
                moved += 1
            except Exception as e:
                print(f"❌ Error moviendo {item.name}: {e}")

    print(f"\n🎉 Organización completada. Archivos movidos: {moved}")
