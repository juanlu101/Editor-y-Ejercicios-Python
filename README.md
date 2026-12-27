# Cuaderno de Python

Editor de código tipo Google Colab para aprender Python, pensado para estudiantes que empiezan.
Realizado por **Juan Luis Torralbo Muñoz**.

Funciona **completamente sin conexión**.

## Qué hay en el paquete

```
cuaderno-python/
├── index.html             ← el cuaderno entero
└── pyodide/               ← el motor de Python (22 MB)
    ├── pyodide.mjs
    ├── pyodide.asm.mjs
    ├── pyodide.asm.wasm
    ├── python_stdlib.zip
    ├── pyodide-lock.json
    ├── local.js           ← los archivos anteriores, comprimidos en uno solo
    └── crear_local.py     ← vuelve a generar local.js si cambias de versión de Pyodide
```

## Cómo abrirlo

- **Con doble clic** en `index.html`, sin instalar nada y sin conexión. Hay que copiar la carpeta entera y, si viene en un `.zip`, descomprimirla antes.
- **Desde una web**, por ejemplo GitHub Pages: basta con subir la carpeta.

Con doble clic el navegador no deja leer los archivos sueltos de `pyodide/`, y por eso existe `local.js`.

## Cada celda es un programa independiente

A diferencia de Google Colab, aquí **las variables no se comparten entre celdas**. Al ejecutar una celda, Python arranca de cero: lo que definas en una no existe en las demás. Tampoco se conservan los módulos modificados ni los archivos creados.

Es deliberado. Evita el problema clásico de que el programa de un estudiante "funciona" solo porque ejecutó otra celda hace media hora, y obliga a que cada ejercicio esté completo en una sola celda. Lo que se ve en la celda es exactamente lo que se ejecuta, y lo que entregan es lo que corrige.

## Qué incluye

- **Formato cuaderno**: celdas de código y de texto, que se pueden añadir, mover y borrar.
- **Python de verdad**: funcionan `math`, `random`, `input()` y toda la biblioteca estándar.
- **Coloreado de sintaxis**: palabras clave, funciones incorporadas, cadenas, números y comentarios.
- **Sin f-strings**: todo el material enseña a mezclar texto y variables con `print("Tengo", edad, "años")`, y los decimales con `round()`.
- **Sin sangría automática**, a propósito. `Tab` escribe 4 espacios y nada más. En *Ajustes* se puede activar la vista de la sangría con puntitos (`····`), muy útil para cazar errores de espacios.
- **54 ejercicios** en 8 bloques progresivos, de `print()` a funciones, cada uno con su ejemplo de salida y, en la mayoría, una pista opcional. El bloque de condicionales termina con cuatro problemas largos de reglas encadenadas (envío, factura de la luz, parking y nota final).
- **Apuntes** de consulta en la pestaña de al lado, en el mismo orden que los ejercicios.
- **Modo claro y oscuro**: al abrir sigue el del ordenador y se cambia con el botón de la luna o el sol. No se guarda; al imprimir siempre sale en claro.
- **Tamaño del código** ajustable en *Ajustes*, con una opción para proyectar en clase. Vuelve a *Normal* al recargar.
- **Descargar / Abrir** en formato `.ipynb`, compatible con Jupyter y Google Colab.
- **Comprobar**: ejecuta el ejercicio con los datos del ejemplo y compara la salida. Los superados se marcan con ✓ en el índice, y la marca se guarda en el `.ipynb`. Es una ayuda para el alumno, no una corrección: solo prueba un caso, y la marca se conserva aunque el código cambie después.
- **`input()` en la propia salida**: el programa se para y el alumno escribe la respuesta debajo de lo que ya se ha mostrado.
- **Detener**: cualquier programa se puede parar con un botón, y si pasa de 20 segundos se corta solo con un mensaje explicativo.
- **Nada se guarda en el navegador**, a propósito, para que en un ordenador compartido no quede trabajo de otro alumno. Entre un alumno y otro hay que recargar la página.
- **Errores en castellano**: además del mensaje de Python, una pista traducida para los fallos más habituales de principiante.

## Atajos de teclado

| Atajo | Qué hace |
|---|---|
| `Ctrl` + `Enter` | Ejecuta la celda |
| `Shift` + `Enter` | Ejecuta y pasa a la siguiente |
| `Ctrl` + `S` | Descarga el cuaderno |
| `Tab` | Escribe 4 espacios, o sangra las líneas seleccionadas |
| `Shift` + `Tab` | Quita 4 espacios de cada línea seleccionada |

## Navegadores

Chrome, Edge, Firefox y Safari actualizados, en ordenador y en tablet. En los que no tienen JSPI (Chrome y Edge anteriores a la versión 137, Firefox anterior a la 153 y Safari anterior a la 27) también funciona, pero sin botón *Detener*: la página se queda parada mientras corre el programa y `input()` pregunta en una ventanita. En móvil el índice se abre con el botón *Índice* de la cabecera.
