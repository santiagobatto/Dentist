# Odontología Ocampo · Landing page

Sitio estático (HTML + CSS compilado de Tailwind 3 + JavaScript sin framework), publicado en Vercel: https://odontologiaocampo.com.ar/

`index.html` se puede abrir directamente en el navegador. Las fuentes y el mapa necesitan internet.

## Estructura

```text
index.html
assets/css/styles.css          CSS generado (no editar a mano)
assets/js/resenas-data.js      reseñas, promedio y total
assets/js/resenas.js           componente de reseñas
assets/img/                    fotos, ilustraciones y logos
src/tailwind.css               estilos fuente
tailwind.config.js             colores y tipografías
tools/generar-ilustraciones.py ilustraciones (antes/después y consultorio)
tools/importar-resenas.py      importa reseñas exportadas de Google
```

`.vercelignore` evita publicar notas internas, fuentes y herramientas.

## Compilar el CSS

Necesario después de agregar o cambiar clases en `index.html` o `assets/js/`:

```bash
npx -y tailwindcss@3.4.17 -i src/tailwind.css -o assets/css/styles.css --minify
```

## Imágenes

| Archivo | Contenido |
|---|---|
| `assets/img/consultorio/hero.jpg` | Foto real: la doctora en el consultorio |
| `assets/img/consultorio/profesional.jpg` | Foto real: atendiendo (Sobre mí) |
| `assets/img/tratamientos/jesi-ocampo.jpg` | Foto real: recibiendo a una paciente |
| `assets/img/consultorio/consultorio-1.jpg`, `-2.jpg` | Ilustraciones; se pueden reemplazar por fotos reales con el mismo nombre |
| `assets/img/antes-despues/*.svg` | Ilustraciones rotuladas; no son casos de pacientes |
| `assets/img/coberturas/` | Logos de obras sociales y prepagas |

Los archivos originales están en `originales/` (no se publican ni se suben a git).

## Reseñas

Se cargan a mano desde `assets/js/resenas-data.js`; no se actualizan solas. Hoy hay 5 de las 69 opiniones; el promedio (5,0) y el total corresponden al 25/12/2026.

Para cargar todas, quien administra la ficha puede exportarlas con Google Takeout (Perfil de Empresa) y ejecutar:

```bash
python3 tools/importar-resenas.py 5.0 69 originales/takeout.zip
```

El importador se probó con un archivo de ejemplo, no con una exportación real.

Para conectar una API, reemplazar `obtenerResenas()` en `assets/js/resenas.js`. Las credenciales nunca van en el frontend.

## Obras sociales

Sección `#coberturas` de `index.html`. Unimed, Jerárquicos Salud y Medifé figuran en texto porque falta el logo.

## Pendientes

- Logos de Unimed, Jerárquicos Salud y Medifé.
- Confirmar IOSFA (reemplazado en 2026 por OSFA / OSFFESEG).
- Matrícula profesional.
- Reseñas restantes.

## Ilustraciones de especialidades

Las seis cards usan dibujos propios en `assets/img/tratamientos/*.svg`. Se regeneran con `python3 tools/generar-especialidades.py`.
