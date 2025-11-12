from pathlib import Path
from sorter import sort_files

def main():
    carpeta = input("📂 Ingresa la ruta de la carpeta a organizar: ").strip().strip('"')
    if not carpeta:
        print("⛔ Ruta vacía. Saliendo.")
        return
    sort_files(Path(carpeta))

if __name__ == "__main__":
    main()

