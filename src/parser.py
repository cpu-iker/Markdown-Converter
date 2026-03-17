# Un parser es un programa que toma texto y lo convierte en una estructura de datos más facil de manipular.

def parse_lines(lines):
    elements = []
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if not line:
            i += 1
            continue #

        # Headers
        if line.startswith("###### "):
            elements.append(("h6", line[7:]))
            i += 1
            continue
        elif line.startswith("##### "):
            elements.append(("h5", line[6:]))
            i += 1
            continue
        elif line.startswith("#### "):
            elements.append(("h4", line[5:]))
            i += 1
            continue
        elif line.startswith("### "):
            elements.append(("h3", line[4:]))
            i += 1
            continue
        elif line.startswith("## "):
            elements.append(("h2", line[3:]))
            i += 1
            continue
        elif line.startswith("# "):
            elements.append(("h1", line[2:]))
            i += 1
            continue

        # Listas
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            elements.append(("ul", items))
            continue 

        # Párrafos
        else:
            elements.append(("p", line))
            i += 1

    return elements
