import os

import PyInstaller.__main__


BASE_DIR = os.path.dirname(__file__)
SCRIPT_PATH = os.path.join(BASE_DIR, "main.py")
ICON_PATH = os.path.join(BASE_DIR, "app.ico")


pyinstaller_args = [
    SCRIPT_PATH,
    "--onefile",
    "--windowed",
    "--name=PDF_Cutter",
    "-y",
]

if os.path.exists(ICON_PATH):
    pyinstaller_args.append(f"--icon={ICON_PATH}")

PyInstaller.__main__.run(pyinstaller_args)

print("Executable created successfully.")
print("Output: dist/PDF_Cutter.exe")
