# Procesa inline elements como negrita, cursiva y links en el texto del .md

import re

def parse_inline(text):
    # Negrita 
    text = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", text)

    # Cursiva 
    text = re.sub(r"_(.*?)_", r"<em>\1</em>", text)

    # Links
    text = re.sub(r"\[(.*?)\]\((.*?)\)", r'<a href="\2">\1</a>', text) 
# Lo de \1 y \2 se trata de que regex captura por grupos, entonces esa es la manera de hacer referencia a ellos.    
    return text
