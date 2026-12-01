"""Genera montaje-de-stands.pdf: una imagen nítida (≈190 ppp) por página A4.
Así el PDF pesa poco y se abre al instante en cualquier visor."""
import asyncio, io, pathlib
from playwright.async_api import async_playwright
from PIL import Image

AQUI = pathlib.Path(__file__).parent
SALIDA = AQUI.parent / 'montaje-de-stands.pdf'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 900, 'height': 1200}, device_scale_factor=2.4)
        await pg.goto((AQUI / 'muestra.html').resolve().as_uri())
        await pg.evaluate('document.fonts.ready')
        await pg.add_style_tag(content='html,body{background:#fff!important}.page{margin:0!important}')
        paginas = []
        for el in await pg.query_selector_all('.page'):
            png = await el.screenshot(type='png')
            paginas.append(Image.open(io.BytesIO(png)).convert('RGB'))
        await b.close()
    w = 595.28; h = 841.89  # A4 en puntos
    dpi = paginas[0].width / (w / 72)
    paginas[0].save(SALIDA, 'PDF', resolution=dpi, save_all=True, append_images=paginas[1:], quality=86, optimize=True)
    print(len(paginas), 'páginas ·', round(dpi), 'ppp ·', SALIDA.stat().st_size // 1024, 'KB')

asyncio.run(main())
