"""Genera pyodide/local.js, el paquete que permite abrir index.html con doble clic.

Solo hace falta ejecutarlo si se cambia la version de Pyodide:
    python crear_local.py
"""
import base64
import gzip
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ARCHIVOS = ["pyodide.mjs", "pyodide.asm.mjs", "pyodide.asm.wasm",
            "python_stdlib.zip", "pyodide-lock.json"]

with open(AQUI / "local.js", "w", encoding="ascii", newline="\n") as salida:
    salida.write("window.PYODIDE_LOCAL={\n")
    for nombre in ARCHIVOS:
        datos = gzip.compress((AQUI / nombre).read_bytes(), 9, mtime=0)
        salida.write('"%s":"%s",\n' % (nombre, base64.b64encode(datos).decode()))
    salida.write("};\n")
print("Creado local.js")
