# renderer.py se encarga de tomar la estructura de datos generada por el parser y convertirla en HTML.

from utils import parse_inline

def renderer(elements):
    html = []

    for tipo, contenido in elements:

        if tipo == "h1":
            html.append(f"<h1>{parse_inline(contenido)}</h1>")

        elif tipo == "h2":
            html.append(f"<h2>{parse_inline(contenido)}</h2>")
        
        elif tipo == "h3":
            html.append(f"<h3>{parse_inline(contenido)}</h3>")

        elif tipo == "h4":
            html.append(f"<h4>{parse_inline(contenido)}</h4>")

        elif tipo == "h5":
            html.append(f"<h5>{parse_inline(contenido)}</h5>")

        elif tipo == "h6":
            html.append(f"<h6>{parse_inline(contenido)}</h6>")

        elif tipo == "p":
            html.append(f"<p>{parse_inline(contenido)}</p>")

        elif tipo == "ul":
            html.append("<ul>")
            for item in contenido:
                html.append(f"<li>{parse_inline(item)}</li>")
            html.append("</ul>")

    return "\n".join(html) 

