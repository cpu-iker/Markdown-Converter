"""
main.py

"""

import webbrowser
from parser import parse_lines
from renderer import renderer

INPUT_FILE = "src/examples/ejemplo.md"
OUTPUT_FILE = "src/output.html"


def main():
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()

        elements = parse_lines(lines)
        html_body = renderer(elements)

        full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Markdown Converter</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            line-height: 1.6;
        }}
        h1, h2, h3, h4, h5, h6 {{
            color: #333;
        }}
        a {{
            color: blue;
        }}
    </style>
</head>
<body>
{html_body}
</body>
</html>
"""

        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write(full_html)

        print(f"✓ Archivo generado: {OUTPUT_FILE}")
        
        # Pregunta al usuario si desea abrir el archivo en el navegador
        response = input("¿Abrir archivo en el navegador? (s/n): ").strip().lower()
        if response == "s":
            webbrowser.open(OUTPUT_FILE)
            print("Abriendo en navegador...")
        
    except FileNotFoundError as e:
        print(f"Error: archivo no encontrado - {e}")
    except Exception as e:
        print(f"Error durante la conversión: {e}")


if __name__ == "__main__":
    main()
