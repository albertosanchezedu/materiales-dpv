import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':900,'height':1200}, device_scale_factor=2)
        await pg.goto(''+__import__('pathlib').Path(__file__).with_name('muestra.html').resolve().as_uri()+'')
        await pg.evaluate('document.fonts.ready')
        print(await pg.evaluate('[document.fonts.check("700 20px \\"Bricolage Grotesque\\""), document.fonts.check("400 12px Inter")]'))
        await pg.emulate_media(media='print')
        await pg.pdf(path=str(__import__('pathlib').Path(__file__).parent.parent/'montaje-de-stands.pdf'), width='210mm', height='297mm', print_background=True, margin={'top':'0','bottom':'0','left':'0','right':'0'})
        await b.close()
asyncio.run(main())
