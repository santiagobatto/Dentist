// Componente de reseñas. Para usar una API o un archivo externo en el futuro,
// reemplazar solamente obtenerResenas() respetando la forma de resenas-data.js.
(function () {
  const lista = document.getElementById('resenas-lista');
  if (!lista) return;
  const INICIALES = 3;
  const POR_PAGINA = 6;
  const boton = document.getElementById('resenas-mas');
  const estado = document.getElementById('resenas-estado');

  async function obtenerResenas() { return window.RESENAS_DATA; }

  function crear(tag, clases, texto) {
    const el = document.createElement(tag);
    if (clases) el.className = clases;
    if (texto) el.textContent = texto;
    return el;
  }

  function formatearFecha(iso) {
    const f = new Date(iso.slice(0, 10) + 'T12:00:00');
    return isNaN(f) ? '' : f.toLocaleDateString('es-AR', { day: 'numeric', month: 'long', year: 'numeric' });
  }

  function tarjeta(r) {
    const fig = crear('figure', 'min-w-0 rounded-xl border border-[#EAC4D0] bg-white p-6 shadow-sm');
    const fila = crear('div', 'flex flex-wrap items-center justify-between gap-3');
    const n = Math.max(0, Math.min(5, Math.round(r.estrellas)));
    const estrellas = crear('span', 'text-amber-500 text-lg tracking-wider', '★'.repeat(n) + '☆'.repeat(5 - n));
    estrellas.setAttribute('role', 'img');
    estrellas.setAttribute('aria-label', n + ' de 5 estrellas');
    fila.append(estrellas, crear('span', 'rounded-full bg-mint px-3 py-1 text-[11px] font-semibold', 'Reseña de Google'));
    const autor = crear('figcaption', 'mt-5 font-semibold', r.autor);
    const fecha = r.fecha ? crear('p', 'text-xs text-muted mt-1', formatearFecha(r.fecha)) : '';
    const cita = crear('blockquote', 'mt-4 text-sm text-muted leading-relaxed break-words whitespace-pre-line', r.texto ? '“' + r.texto + '”' : '');
    cita.classList.add('line-clamp-5');
    fig.append(fila, autor, fecha, cita);
    return fig;
  }

  // Muestra "Leer más" solo en los comentarios que no entran recortados.
  function agregarLeerMas(fig) {
    const cita = fig.querySelector('blockquote');
    if (cita.scrollHeight <= cita.clientHeight + 1) return;
    const ver = crear('button', 'mt-2 text-sm font-semibold text-[#965167]', 'Leer más');
    ver.type = 'button';
    ver.setAttribute('aria-expanded', 'false');
    ver.addEventListener('click', () => {
      const cerrado = cita.classList.toggle('line-clamp-5');
      ver.textContent = cerrado ? 'Leer más' : 'Leer menos';
      ver.setAttribute('aria-expanded', String(!cerrado));
    });
    fig.append(ver);
  }

  obtenerResenas().then(datos => {
    if (!datos || !datos.resenas) return;
    const promedio = datos.promedio.toLocaleString('es-AR', { minimumFractionDigits: 1 });
    document.getElementById('resenas-promedio').textContent = promedio;
    document.getElementById('resenas-total').textContent = datos.total;
    document.getElementById('resenas-fecha').textContent = formatearFecha(datos.actualizado);
    let visibles = 0;
    const cantidad = datos.resenas.length;
    function mostrar(hasta) {
      hasta = Math.min(hasta, cantidad);
      datos.resenas.slice(visibles, hasta).forEach(r => {
        const fig = tarjeta(r);
        lista.append(fig);
        agregarLeerMas(fig);
      });
      while (lista.children.length > hasta) lista.lastElementChild.remove();
      visibles = hasta;
      boton.hidden = cantidad <= INICIALES;
      boton.textContent = visibles < cantidad ? 'Ver más opiniones' : 'Ver menos';
      estado.textContent = 'Mostrando ' + visibles + ' de ' + datos.total + ' opiniones.';
    }
    boton.addEventListener('click', () => {
      if (visibles < cantidad) return mostrar(visibles + POR_PAGINA);
      mostrar(INICIALES);
      document.getElementById('opiniones').scrollIntoView();
    });
    mostrar(INICIALES);
  });
})();
