#!/usr/bin/env python3
"""Genera las ilustraciones (antes/después y consultorio) como SVG.

Uso, desde la raíz del proyecto:  python3 tools/generar-ilustraciones.py [carpeta_salida]
Los SVG del consultorio se guardan en tools/ilustraciones/ (la web usa su versión JPG).
"""
import os, random, sys

# ---------- bocas ----------
def diente(cx, y, w, h, arriba=True, giro=0, dx=0, dy=0, canino=False, relleno="url(#esm)"):
    a, b = w / 2, w * .40          # borde libre y cuello
    s = 1 if arriba else -1
    y0, y1 = y, y + s * h          # cuello, borde
    punta = s * h * .10 if canino else 0
    d = (f"M{cx-b} {y0} C{cx-b*.6} {y0-s*h*.14} {cx+b*.6} {y0-s*h*.14} {cx+b} {y0} "
         f"C{cx+a*1.04} {y0+s*h*.35} {cx+a*1.04} {y0+s*h*.65} {cx+a*.96} {y1-s*h*.14} "
         f"Q{cx+a*.92} {y1} {cx+a*.55} {y1} Q{cx} {y1+punta} {cx-a*.55} {y1} "
         f"Q{cx-a*.92} {y1} {cx-a*.96} {y1-s*h*.14} "
         f"C{cx-a*1.04} {y0+s*h*.65} {cx-a*1.04} {y0+s*h*.35} {cx-b} {y0}Z")
    brillo = (f'<path d="M{cx-a*.55} {y0+s*h*.22} Q{cx-a*.72} {y0+s*h*.55} {cx-a*.5} {y0+s*h*.78}" '
              'stroke="#fff" stroke-width="3" stroke-linecap="round" fill="none" opacity=".85"/>')
    return (f'<g transform="translate({dx} {dy}) rotate({giro} {cx} {y+s*h/2})">'
            f'<path d="{d}" fill="{relleno}" stroke="#B9A08F" stroke-width="1.3"/>{brillo}</g>')

LABIOS_EXT = ("M18 196 C62 150 130 92 174 102 Q200 116 226 102 C270 92 338 150 382 196 "
              "C340 278 282 330 200 332 C118 330 60 278 18 196Z")
ABERTURA = "M48 198 C100 142 150 138 200 146 C250 138 300 142 352 198 C312 272 262 292 200 292 C138 292 88 272 48 198Z"
ANCHOS = [20, 24, 27, 30, 40, 40, 30, 27, 24, 20]   # premolar, premolar, canino, lateral, central

def arcada(arriba, giros, falta, gastado):
    piezas, total = [], sum(ANCHOS) * (1 if arriba else .84)
    x = 200 - total / 2
    for i, w in enumerate(ANCHOS):
        w = w if arriba else w * .84
        cx = x + w / 2; x += w
        curva = ((cx - 200) / 150) ** 2
        if arriba:
            h = [44, 47, 62, 55, 66, 66, 55, 62, 47, 44][i]
            y = 162 - 8 * curva
        else:
            h = [32, 36, 42, 42, 42, 42, 42, 42, 36, 32][i]
            y = 274 - 34 * curva
        if arriba and i == falta:
            continue
        giro, dx, dy = giros.get((arriba, i), (0, 0, 0))
        rell = "url(#mancha)" if arriba and i == gastado else "url(#esm)"
        piezas.append((abs(cx - 200), diente(cx, y, w - 1, h, arriba, giro, dx, dy, i in (2, 7), rell)))
    return "".join(p for _, p in sorted(piezas, reverse=True))

def boca(giros=None, falta=None, gastado=None):
    giros = giros or {}
    papilas = lambda y, s: "".join(f"Q{x-14} {y} {x} {y+s} " for x in range(64, 380, 28))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
      '<defs><radialGradient id="piel" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#F6D5C6"/><stop offset="1" stop-color="#E8B9A6"/></radialGradient>'
      '<linearGradient id="labio" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9546C"/><stop offset=".55" stop-color="#D4738A"/><stop offset="1" stop-color="#E2929F"/></linearGradient>'
      '<linearGradient id="esm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#F8F3EA"/><stop offset="1" stop-color="#E4D8C8"/></linearGradient>'
      '<linearGradient id="mancha" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9DCC0"/><stop offset="1" stop-color="#B9A27E"/></linearGradient>'
      '<linearGradient id="encia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8606F"/><stop offset="1" stop-color="#E99AA2"/></linearGradient>'
      f'<clipPath id="ab"><path d="{ABERTURA}"/></clipPath></defs>'
      '<rect width="400" height="400" fill="url(#piel)"/>'
      f'<path d="{LABIOS_EXT}" fill="url(#labio)"/>'
      f'<g clip-path="url(#ab)"><rect width="400" height="400" fill="#4A1F2A"/>'
      '<ellipse cx="200" cy="290" rx="115" ry="55" fill="#B75466"/>'
      + arcada(False, giros, None, None) +
      f'<path d="M36 400 V246 C80 250 100 268 120 266 {papilas(268, 2)[:0]}Q200 292 280 266 C300 268 320 250 364 246 V400Z" fill="url(#encia)"/>'
      + arcada(True, giros, falta, gastado) +
      '<path d="M36 0 H364 V190 C330 172 312 158 290 160 Q276 146 262 164 Q246 148 230 162 Q216 144 200 162 Q184 144 170 162 Q154 148 138 164 Q124 146 110 160 C88 158 70 172 36 190Z" fill="url(#encia)"/>'
      '</g>'
      f'<path d="{ABERTURA}" fill="none" stroke="#9E4358" stroke-width="3"/>'
      '<path d="M112 312 Q200 338 288 312" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".22"/>'
      '</svg>\n')

TORCIDOS = {(True,2):(-9,1,-12), (True,3):(17,3,7), (True,4):(-11,5,4), (True,5):(9,-4,-3), (True,6):(-19,-3,9),
            (True,7):(8,-1,-10), (False,3):(12,2,-4), (False,4):(-14,3,3), (False,5):(11,-3,-3), (False,6):(-9,0,4)}

# ---------- consultorio ----------
def fondo_ciudad():
    random.seed(7)
    s = ['<rect width="1000" height="600" fill="#F4F1EC"/>',
         '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FC3E8"/><stop offset="1" stop-color="#DDEFF8"/></linearGradient>',
         '<clipPath id="v"><rect x="150" y="50" width="850" height="370"/></clipPath>',
         '<rect x="150" y="50" width="850" height="370" fill="url(#cielo)"/><g clip-path="url(#v)">']
    x = 150
    while x < 1000:
        w, h = random.randint(36, 74), random.randint(90, 215)
        col = random.choice(["#E9D9C6", "#D7B9A5", "#C9CFD6", "#F2EDE4", "#C98F76", "#B8C3CE"])
        s.append(f'<rect x="{x}" y="{390-h}" width="{w}" height="{h}" fill="{col}"/>')
        for yy in range(398 - h, 380, 18):
            for xx in range(x + 6, x + w - 8, 13):
                s.append(f'<rect x="{xx}" y="{yy}" width="6" height="9" fill="#6F8294" opacity=".55"/>')
        x += w + random.randint(0, 8)
    for x in range(140, 1040, 34):
        s.append(f'<circle cx="{x}" cy="{400+random.randint(-14,10)}" r="{random.randint(24,40)}" fill="{random.choice(["#7FA872","#93B983","#6E9766"])}"/>')
    s.append('</g>')
    for x in (150, 430, 715, 992):
        s.append(f'<rect x="{x}" y="50" width="8" height="375" fill="#F9F8F5"/>')
    s.append('<rect x="150" y="44" width="850" height="10" fill="#E5E1DA"/><rect x="150" y="300" width="850" height="7" fill="#F9F8F5"/>'
             '<rect x="150" y="416" width="850" height="34" fill="#FBFAF7"/><rect y="450" width="1000" height="150" fill="#D9CFC3"/>')
    for x in range(-600, 1700, 150):
        s.append(f'<path d="M{500+(x-500)*.55} 450 L{x} 600" stroke="#C7BBAD" stroke-width="2"/>')
    s.append('<path d="M0 500 H1000 M0 560 H1000" stroke="#C7BBAD" stroke-width="2"/>')
    return "".join(s)

SELLO = ('<g><rect x="856" y="552" width="128" height="32" rx="6" fill="#fff" opacity=".94"/>'
         '<text x="920" y="573" text-anchor="middle" font-family="Arial,sans-serif" font-size="15" letter-spacing="1" fill="#343C3C">ILUSTRACIÓN</text></g>')

def consultorio_sillon():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 600">' + fondo_ciudad() +
      '<ellipse cx="460" cy="535" rx="290" ry="26" fill="#000" opacity=".10"/>'
      # base y columna
      '<path d="M340 530 Q350 480 420 470 L560 470 Q610 485 620 530 Z" fill="#E6E8E8"/><rect x="420" y="420" width="120" height="62" rx="18" fill="#F4F5F5"/>'
      # asiento, apoyapiernas y respaldo rojos
      '<path d="M300 388 Q300 368 330 368 L560 385 Q640 392 720 372 Q752 366 756 388 Q756 406 725 414 Q640 440 545 434 L335 430 Q300 424 300 388Z" fill="#A83A46"/>'
      '<path d="M330 372 L560 389 Q640 396 720 376" stroke="#C65661" stroke-width="10" fill="none" stroke-linecap="round"/>'
      '<path d="M352 416 L262 214 Q250 184 282 172 Q312 164 326 192 L408 376 Q418 420 384 426 Q362 430 352 416Z" fill="#A83A46"/>'
      '<path d="M283 190 L382 405" stroke="#C65661" stroke-width="12" stroke-linecap="round"/>'
      '<rect x="222" y="126" width="72" height="46" rx="20" fill="#8E2F3A" transform="rotate(-24 258 149)"/>'
      # lámpara
      '<path d="M205 505 V100 Q205 72 240 74 L430 104" stroke="#D5D9DB" stroke-width="16" fill="none" stroke-linecap="round"/>'
      '<path d="M400 92 L476 98 Q500 120 484 146 L408 140 Q388 118 400 92Z" fill="#EEF0F0" stroke="#C3C8CB" stroke-width="3"/>'
      '<circle cx="428" cy="128" r="8" fill="#FFF6C8"/><circle cx="458" cy="131" r="8" fill="#FFF6C8"/>'
      # brazo con bandeja
      '<path d="M540 440 L610 330 L690 318" stroke="#D5D9DB" stroke-width="13" fill="none" stroke-linecap="round"/>'
      '<rect x="640" y="298" width="150" height="24" rx="8" fill="#EEF0F0" stroke="#C3C8CB" stroke-width="2"/>'
      + "".join(f'<path d="M{662+i*28} 298 q4 -34 22 -44" stroke="#8D969C" stroke-width="5" fill="none" stroke-linecap="round"/>' for i in range(4))
      + SELLO + '</svg>\n')

def consultorio_mesa():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 600">' + fondo_ciudad() +
      '<ellipse cx="520" cy="552" rx="330" ry="20" fill="#000" opacity=".09"/>'
      '<path d="M250 390 H790 L830 428 H210Z" fill="#A9C2B8"/><rect x="210" y="426" width="620" height="24" fill="#8EAA9F"/>'
      + "".join(f'<rect x="{x}" y="450" width="24" height="{h}" fill="#7F9C91"/>' for x, h in ((236, 102), (780, 102), (300, 62), (716, 62)))
      # planta
      + '<path d="M300 400 L312 340 H372 L384 400Z" fill="#8A5A4A"/>'
      + "".join(f'<path d="M342 342 Q{342+dx*.3} {260} {342+dx} {250+abs(dx)*.5}" stroke="#4F7F5A" stroke-width="11" fill="none" stroke-linecap="round"/>' for dx in (-70, -42, -12, 20, 50, 74))
      # paño, modelo dental y frascos
      + '<path d="M430 398 H700 L720 420 H412Z" fill="#D8F3DC"/>'
      '<path d="M455 404 Q455 372 505 372 Q555 372 555 404Z" fill="#E2849D"/>'
      + "".join(f'<rect x="{464+i*15}" y="392" width="12" height="17" rx="4" fill="#FFFDF8" stroke="#CBB9AC"/>' for i in range(6))
      + "".join(f'<path d="M{590+i*26} 412 L{612+i*26} 384" stroke="#7C878D" stroke-width="5" stroke-linecap="round"/>' for i in range(4))
      + '<rect x="722" y="330" width="34" height="70" rx="9" fill="#fff" opacity=".9"/><rect x="730" y="316" width="18" height="18" fill="#E2849D"/>'
      '<rect x="764" y="352" width="30" height="50" rx="8" fill="#A3E4D7"/>'
      # monitor
      '<path d="M880 44 V100" stroke="#8D969C" stroke-width="12"/><rect x="796" y="94" width="168" height="100" rx="8" fill="#2F3638"/><rect x="806" y="104" width="148" height="80" fill="#5E7F8E"/>'
      + SELLO + '</svg>\n')

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    a, c = f"{base}/assets/img/antes-despues", f"{base}/tools/ilustraciones"
    os.makedirs(a, exist_ok=True); os.makedirs(c, exist_ok=True)
    for ruta, svg in ((f"{a}/alineacion-antes.svg", boca(TORCIDOS)), (f"{a}/alineacion-despues.svg", boca()),
                      (f"{a}/protesis-antes.svg", boca(falta=3, gastado=4)), (f"{a}/protesis-despues.svg", boca()),
                      (f"{c}/consultorio-1.svg", consultorio_sillon()), (f"{c}/consultorio-2.svg", consultorio_mesa())):
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(svg)
