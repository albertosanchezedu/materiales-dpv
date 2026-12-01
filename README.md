# Materiales · Dinamización del Punto de Venta

Materiales extra del módulo, uno por carpeta dentro de `materiales-extra/`.

## Montaje de stands · ¿Cómo monto mi stand?

- **Visor:** https://albertoideando.com/dpv/montaje-de-stands/ (puerta desde la web; los archivos los sirve GitHub Pages)
- **PDF:** `materiales-extra/montaje-de-stands/montaje-de-stands.pdf`
- **Banner para Moodle:** `materiales-extra/montaje-de-stands/banner-moodle.html` (pegar en el editor HTML). Inserta con un iframe la página `banner/`, que tiene la animación de las hojas.
  Carga el PDF y la vista previa desde aquí: si se actualizan, el banner se actualiza solo.

### Cómo modificarlo
Todo el documento está en `materiales-extra/montaje-de-stands/fuente/`:
- `muestra.html` → portada y páginas 2–4.
- `gen_bloques.py` → bloques 03 a 08 y checklist (textos, fotos y referencias). Se ejecuta con `python3 gen_bloques.py`.
- `render.py` → genera de nuevo `montaje-de-stands.pdf`, con una imagen nítida por página para que se abra al instante (necesita Playwright con Chromium y Pillow).
- `img/` → fotos, personajes y referencias. `fonts/` → Bricolage Grotesque e Inter.

Alberto Sánchez Cabanillas · CC BY-NC-ND 4.0 · Imágenes de personajes generadas con IA
