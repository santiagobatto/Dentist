#!/usr/bin/env python3
"""Genera las ilustraciones de las cards de especialidades.

Uso (desde la raíz del proyecto): python3 tools/generar-especialidades.py [carpeta_salida]
"""
import os, sys

ROSA, ENCIA, BLUSH, MENTA, MENTA2 = "#E2849D", "#F2B3C3", "#FAF0F2", "#D8F3DC", "#A3E4D7"
TINTA, VINO, BORDE = "#343C3C", "#965167", "#C9B8BD"

# Muela vista de frente, centrada en (0,0).
MUELA = ("M-90,-80 C-90,-130 -40,-135 0,-112 C40,-135 90,-130 90,-80 C90,-35 72,-10 66,25 "
         "C60,70 55,135 32,135 C12,135 18,55 0,55 C-18,55 -12,135 -32,135 C-55,135 -60,70 -66,25 "
         "C-72,-10 -90,-35 -90,-80 Z")

def forma(d, relleno="#fff", borde=BORDE, grosor=5, extra=""):
    return f'<path d="{d}" fill="{relleno}" stroke="{borde}" stroke-width="{grosor}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

def destello(x, y, r, color="#fff"):
    k = r * 0.18
    return (f'<path d="M{x},{y-r} Q{x+k},{y-k} {x+r},{y} Q{x+k},{y+k} {x},{y+r} '
            f'Q{x-k},{y+k} {x-r},{y} Q{x-k},{y-k} {x},{y-r}Z" fill="{color}"/>')

def svg(ancho, fondo, cuerpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} 600" width="{ancho}" height="600">'
            f'<rect width="{ancho}" height="600" fill="{fondo}"/>{cuerpo}</svg>\n')

def ortodoncia():
    anchos = [92, 100, 112, 130, 130, 112, 100, 92]
    partes = []
    def fila(y, alto, arriba):
        x = 600 - (sum(anchos) + 4 * (len(anchos) - 1)) / 2
        centros = []
        for i, a in enumerate(anchos):
            h = alto - abs(i - 3.5) * 9
            top = y if arriba else y - h
            partes.append(f'<rect x="{x}" y="{top}" width="{a}" height="{h}" rx="{a*0.3}" fill="#fff" stroke="{BORDE}" stroke-width="4"/>')
            centros.append((x + a / 2, top + h / 2))
            x += a + 4
        d = "M" + " L".join(f"{cx},{cy}" for cx, cy in centros)
        partes.append(f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
        for cx, cy in centros:
            partes.append(f'<rect x="{cx-21}" y="{cy-19}" width="42" height="38" rx="9" fill="{MENTA2}" stroke="{TINTA}" stroke-width="5"/>'
                          f'<line x1="{cx-21}" y1="{cy}" x2="{cx+21}" y2="{cy}" stroke="{TINTA}" stroke-width="5"/>')
    partes.append(f'<path d="M140,95 Q600,35 1060,95 L1045,185 Q600,135 155,185Z" fill="{ENCIA}"/>')
    fila(140, 170, True)
    partes.append(f'<path d="M155,425 Q600,475 1045,425 L1060,505 Q600,570 140,505Z" fill="{ENCIA}"/>')
    fila(464, 148, False)
    return svg(1200, "#fff", "".join(partes))

def protesis():
    import math
    partes = [f'<path d="M145,490 C130,230 240,90 400,90 C560,90 670,230 655,490 C650,535 560,535 550,490 '
              f'C545,330 500,235 400,235 C300,235 255,330 250,490 C240,535 150,535 145,490Z" fill="{ENCIA}" stroke="{ROSA}" stroke-width="6"/>']
    # Piezas sobre el arco (media elipse).
    for i in range(12):
        t = math.radians(180 + 180 * (i + 0.5) / 12)
        frente = 1 - abs(i - 5.5) / 5.5
        if i in (0, 1, 10, 11):
            x = 198 if i < 6 else 602
            y = {0: 470, 1: 400, 10: 400, 11: 470}[i]
            partes.append(f'<rect x="{x-35}" y="{y-31}" width="70" height="62" rx="20" fill="#fff" stroke="{BORDE}" stroke-width="5"/>'
                          f'<path d="M{x-15},{y} Q{x},{y-10} {x+15},{y}" fill="none" stroke="{BORDE}" stroke-width="5" stroke-linecap="round"/>')
        else:
            x, y = 400 + 202 * math.cos(t), 345 + 180 * math.sin(t)
            ang = math.degrees(math.atan2(180 * math.cos(t), -202 * math.sin(t)))
            w = 64 - 12 * frente
            partes.append(f'<rect x="{-w/2}" y="-30" width="{w}" height="60" rx="19" fill="#fff" stroke="{BORDE}" stroke-width="5" '
                          f'transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"/>')
    for x, giro in ((211, 14), (589, -14)):
        partes.append(f'<rect x="-27" y="-30" width="54" height="60" rx="19" fill="#fff" stroke="{BORDE}" stroke-width="5" '
                      f'transform="translate({x},325) rotate({giro})"/>')
    partes.append(destello(400, 330, 34, ROSA) + destello(452, 388, 17, ROSA))
    return svg(800, BLUSH, "".join(partes))

def endodoncia():
    g = forma(MUELA)
    g += forma("M-64,-78 C-60,-105 -30,-100 0,-85 C30,-100 60,-105 64,-78 C66,-45 46,-20 44,20 "
               "C42,60 40,118 32,118 C25,118 28,30 0,30 C-28,30 -25,118 -32,118 C-40,118 -42,60 -44,20 "
               "C-46,-20 -66,-45 -64,-78Z", ENCIA, ROSA, 3)
    cuerpo = f'<path d="M40,430 Q400,385 760,430 L760,600 L40,600Z" fill="{ENCIA}" opacity=".55"/>'
    cuerpo += f'<g transform="translate(360,310) scale(1.65)">{g}</g>'
    # Lima de conducto
    cuerpo += (f'<g transform="translate(468,170) rotate(34)">'
               f'<path d="M0,-4 L0,150" stroke="{TINTA}" stroke-width="7" stroke-linecap="round"/>'
               f'<rect x="-25" y="-85" width="50" height="86" rx="14" fill="{MENTA2}" stroke="{TINTA}" stroke-width="5"/>'
               f'<path d="M-25,-62 H25 M-25,-40 H25" stroke="{TINTA}" stroke-width="4"/></g>')
    return svg(800, BLUSH, cuerpo)

def extracciones():
    cuerpo = (f'<path d="M80,420 C200,385 270,400 300,420 C340,520 460,520 500,420 C530,400 600,385 720,420 L720,600 L80,600Z" fill="{ENCIA}"/>'
              f'<path d="M300,420 C340,520 460,520 500,420" fill="none" stroke="{ROSA}" stroke-width="8" stroke-linecap="round"/>')
    cuerpo += f'<g transform="translate(400,235) scale(1.3)">{forma(MUELA)}</g>'
    for x in (215, 585):
        cuerpo += (f'<path d="M{x},330 V170 M{x-32},205 L{x},170 L{x+32},205" fill="none" stroke="{VINO}" '
                   f'stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(800, BLUSH, cuerpo)

def incrustaciones():
    # Muela con la cavidad preparada y la pieza a punto de encajar.
    diente = ("M-90,-80 C-90,-118 -68,-126 -46,-122 L-36,-72 Q0,-52 36,-72 L46,-122 C68,-126 90,-118 90,-80 "
              "C90,-35 72,-10 66,25 C60,70 55,135 32,135 C12,135 18,55 0,55 C-18,55 -12,135 -32,135 "
              "C-55,135 -60,70 -66,25 C-72,-10 -90,-35 -90,-80 Z")
    pieza = "M-46,-122 Q0,-105 46,-122 L36,-72 Q0,-52 -36,-72Z"
    cuerpo = f'<g transform="translate(400,370) scale(1.45)">{forma(diente)}</g>'
    cuerpo += f'<g transform="translate(400,285) scale(1.45)">{forma(pieza, MENTA2, TINTA, 4)}</g>'
    cuerpo += (f'<path d="M400,148 V170 M387,160 L400,173 L413,160" fill="none" stroke="{VINO}" stroke-width="9" '
               f'stroke-linecap="round" stroke-linejoin="round"/>')
    cuerpo += destello(512, 105, 30, ROSA) + destello(285, 135, 18, ROSA)
    return svg(800, BLUSH, cuerpo)

def estetica():
    cuerpo = f'<g transform="translate(400,255) scale(1.45)">{forma(MUELA)}'
    cuerpo += '<path d="M-62,-88 Q-55,-108 -30,-104" fill="none" stroke="#DCEFF0" stroke-width="12" stroke-linecap="round"/></g>'
    for x, y, r in ((230, 150, 45), (585, 120, 34), (600, 310, 24), (195, 330, 20)):
        cuerpo += destello(x, y, r, ROSA)
    # Escala de tonos
    for i, c in enumerate(("#E4CB94", "#EBD9AE", "#F2E7C9", "#F8F2E2", "#FFFFFF")):
        cuerpo += f'<rect x="{214+i*78}" y="496" width="60" height="62" rx="18" fill="{c}" stroke="{BORDE}" stroke-width="4"/>'
    return svg(800, BLUSH, cuerpo)

if __name__ == "__main__":
    destino = sys.argv[1] if len(sys.argv) > 1 else "assets/img/tratamientos"
    os.makedirs(destino, exist_ok=True)
    for nombre, f in (("ortodoncia", ortodoncia), ("protesis", protesis), ("endodoncia", endodoncia),
                      ("extracciones", extracciones), ("incrustaciones", incrustaciones), ("estetica", estetica)):
        with open(os.path.join(destino, nombre + ".svg"), "w", encoding="utf-8") as out:
            out.write(f())
