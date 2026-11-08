# Odontología Ocampo · Landing page

Abrí `index.html` directamente en el navegador. No requiere instalación ni compilación. Necesita internet para Tailwind CDN, Google Fonts, fotos externas y Google Maps.

## Información incorporada

- Dra. Jesi Ocampo · Especialista en Ortodoncia y Estética.
- Santa Rosa 922, Piso 9, X5000 Córdoba.
- Teléfono: 0351 225-0862.
- Lunes: 09:00–20:30; martes a jueves: 09:00–18:00; viernes: 08:30–18:00.
- Los siete enlaces de WhatsApp usan directamente la URL proporcionada en `actualizacion.md`, incluso sin JavaScript.
- Identidad rosa y blanco con detalles verde menta.
- Las cinco fotografías proporcionadas están enlazadas desde Googleusercontent. No se encontraron imágenes locales para mover. Se verificó respuesta HTTP 200 y tipo image/jpeg para las cinco URLs al realizar la actualización.

## Imágenes y carpetas

Los comentarios de `index.html` indican las rutas locales futuras:

```text
assets/img/consultorio/hero.jpg
assets/img/consultorio/profesional.jpg
assets/img/consultorio/consultorio-1.jpg
assets/img/consultorio/consultorio-2.jpg
assets/img/tratamientos/jesi-ocampo.jpg
assets/img/antes-despues/alineacion-antes.jpg
assets/img/antes-despues/alineacion-despues.jpg
assets/img/antes-despues/blanqueamiento-antes.jpg
assets/img/antes-despues/blanqueamiento-despues.jpg
assets/img/antes-despues/protesis-antes.jpg
assets/img/antes-despues/protesis-despues.jpg
```

Si se descargan las imágenes, actualizar `src` con sus rutas relativas. Las URLs de terceros pueden cambiar o dejar de estar disponibles.

## Pendientes antes de publicar

- Incorporar matrícula profesional y perfiles oficiales de redes sociales; no fueron proporcionados.
- Incorporar material autorizado de antes/después. Esta galería conserva imágenes ilustrativas de Unsplash y etiquetas de demostración: no representa resultados reales.
- Incorporar tres reseñas verificadas de cinco estrellas con texto, autor y fuente. El archivo de actualización no incluye esos datos y la consulta al HTML público de Google Maps no permitió verificarlos. Se quitaron los testimonios ficticios y se agregó un botón a la ficha proporcionada, donde pueden consultarse las reseñas. No se inventaron citas ni calificaciones.
- Revisar información clínica, privacidad y textos legales con la profesional.

Se verificaron estáticamente los enlaces internos, los siete CTA, las cinco URLs de imágenes reales y los textos alternativos. No se realizó una prueba visual automatizada en navegador.

Para producción conviene compilar Tailwind en lugar de usar el CDN de desarrollo. Esta entrega conserva el CDN solicitado.
