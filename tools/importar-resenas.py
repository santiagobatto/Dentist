#!/usr/bin/env python3
"""Convierte reviews*.json (Google Takeout o Business Profile API) en assets/js/resenas-data.js.

Uso, desde la raíz del proyecto:
    python3 tools/importar-resenas.py PROMEDIO TOTAL takeout.zip   (o reviews.json, o una carpeta)
Ejemplo:
    python3 tools/importar-resenas.py 5.0 69 originales/takeout.zip

PROMEDIO y TOTAL son los que muestra la ficha de Google Maps.
Reemplaza la lista completa de reseñas. Revisar el resultado antes de publicar.
"""
import datetime, json, os, sys, zipfile

ESTRELLAS = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5}

def es_resenas(nombre):
    base = os.path.basename(nombre).lower()
    return base.startswith("reviews") and base.endswith(".json")

def leer(ruta):
    """Devuelve los JSON de reseñas de un archivo .json, un .zip de Takeout o una carpeta."""
    if os.path.isdir(ruta):
        for carpeta, _, archivos in os.walk(ruta):
            for a in sorted(archivos):
                if es_resenas(a):
                    yield from leer(os.path.join(carpeta, a))
    elif ruta.lower().endswith(".zip"):
        with zipfile.ZipFile(ruta) as z:
            for n in sorted(z.namelist()):
                if es_resenas(n):
                    yield json.loads(z.read(n).decode("utf-8"))
    else:
        with open(ruta, encoding="utf-8") as f:
            yield json.load(f)

def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    promedio, total = float(sys.argv[1].replace(",", ".")), int(sys.argv[2])
    salida = []
    for ruta in sys.argv[3:]:
        for datos in leer(ruta):
            for r in datos.get("reviews", []):
                estrellas = ESTRELLAS.get(r.get("starRating"))
                if not estrellas:
                    print("Omitida (sin puntuación reconocida):", r.get("name", "?"))
                    continue
                salida.append({
                    "autor": r.get("reviewer", {}).get("displayName") or "Usuario de Google",
                    "estrellas": estrellas,
                    "texto": (r.get("comment") or "").strip(),
                    "fecha": (r.get("createTime") or "")[:10] or None,
                })
    if not salida:
        sys.exit("No se encontraron reseñas: no se modificó nada.")
    salida.sort(key=lambda r: r["fecha"] or "", reverse=True)
    data = {"fuente": "Google", "promedio": promedio, "total": total,
            "actualizado": datetime.date.today().isoformat(), "resenas": salida}
    with open("assets/js/resenas-data.js", "w", encoding="utf-8") as f:
        f.write("// Generado con tools/importar-resenas.py. No se actualiza solo desde Google.\n")
        f.write("window.RESENAS_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n")
    print(len(salida), "reseñas guardadas.")

if __name__ == "__main__":
    main()
