import re

HDR = '<div class="hdr"><b>Dinamización del Punto de Venta</b><span>Capítulo especial · Montaje de stands</span></div>'
def pie(n):
    return f'<div class="pie"><img src="img/pie_av.png" alt=""><b>Alberto Sánchez Cabanillas</b><span>Docente de Comercio y Marketing</span><span class="r"><span>CC BY-NC-ND 4.0</span><span class="n">{n}</span></span></div>'

def band(num, parte, titulo, key_b, key_s):
    return f'''  <div class="band">
    <span class="num">{num}</span>
    <div><p class="lbl">{parte}</p><h2>{titulo}</h2></div>
    <div class="key"><b>{key_b}</b><span>{key_s}</span></div>
  </div>'''

def tip(n, titulo, texto, vis):
    return f'''    <article class="tip">
      <div class="tip-h"><span class="n">{n}</span><h3>{titulo}</h3></div>
      <p>{texto}</p>
      {vis}
    </article>'''

def foto(src, alt, pin, pos='50% 50%'):
    return f'<div class="vis"><img src="img/{src}" style="object-position:{pos}" alt="{alt}"><span class="pin" style="left:2.5mm;bottom:2.5mm"><i></i>{pin}</span></div>'

def closer(ph, ph_alt, ph_pos, cols, marca, texto, ref, quien, frase, fig, shift=''):
    return f'''  <div class="closer" style="grid-template-columns:{cols}">
    <div class="ph"><img src="img/{ph}" style="object-position:{ph_pos}" alt="{ph_alt}"></div>
    <div class="txt"><p class="lbl">Aprendemos de</p><h4>{marca}</h4><p>{texto}</p><p class="src">Referencia: {ref}</p></div>
    <div class="bub"><p class="q">{quien}</p><p>{frase}</p></div>
    <div class="fig"{shift}><img src="img/{fig}" alt=""{' class="wide"' if fig in WIDE else ''}></div>
  </div>'''

def page(n, color, inner):
    return f'''
<!-- ============ {n} ============ -->
<section class="page inner" style="--c:{color}">
  {HDR}
{inner}
  {pie(n)}
</section>
'''

def block(n, color, num, parte, titulo, key_b, key_s, lead, tips, clo):
    inner = band(num, parte, titulo, key_b, key_s) + f'\n  <p class="lead">{lead}</p>\n  <div class="grid2">\n' + '\n'.join(tips) + '\n  </div>\n' + clo
    return page(n, color, inner)

WIDE = {'c_ALB_06.png', 'c_AIT_04.png'}
SAGE = 'var(--sage-deep)'; ORANGE = 'var(--orange-deep)'; LILAC = '#7b5fc7'
P1 = 'Parte 1 · Tips de montaje'; P2 = 'Parte 2 · Tips de venta'
C_V = '35mm minmax(0,1fr) 40mm 32mm'   # foto vertical
C_H = '46mm minmax(0,1fr) 40mm 32mm'   # foto horizontal

# ---------- visuales hechos con código ----------
alturas = '''<div class="vis"><div class="diag"><svg viewBox="0 0 300 150" width="100%" height="100%" aria-hidden="true">
<rect x="0" y="0" width="300" height="150" fill="#f3f6f2"/>
<rect x="0" y="0" width="300" height="46" fill="#e7efe5"/><rect x="0" y="46" width="300" height="52" fill="#f8efe4"/><rect x="0" y="98" width="300" height="52" fill="#f1ebfb"/>
<rect x="84" y="8" width="94" height="18" rx="3" fill="#9DB59A"/><text x="131" y="21" font-size="9" font-weight="800" text-anchor="middle" fill="#fff" font-family="Inter">DISTRITO CERO ★</text>
<rect x="114" y="58" width="36" height="26" rx="3" fill="#fff" stroke="#F07E2B" stroke-width="2"/><path d="M120 76 q12-14 24 0" stroke="#D9C2EC" stroke-width="5" fill="none" stroke-linecap="round"/>
<rect x="70" y="112" width="30" height="22" rx="3" fill="#9DB59A"/><rect x="106" y="116" width="26" height="18" rx="3" fill="#D9C2EC"/><rect x="138" y="114" width="30" height="20" rx="3" fill="#9DB59A"/><rect x="174" y="118" width="22" height="16" rx="3" fill="#F07E2B" opacity=".8"/>
<text x="12" y="27" font-size="11" font-weight="800" fill="#4f7350" font-family="Bricolage Grotesque">Arriba</text><text x="288" y="27" font-size="9" font-weight="600" text-anchor="end" fill="#4f7350" font-family="Inter">marca y ambiente</text>
<text x="12" y="76" font-size="11" font-weight="800" fill="#c9581a" font-family="Bricolage Grotesque">Ojos</text><text x="288" y="76" font-size="9" font-weight="600" text-anchor="end" fill="#c9581a" font-family="Inter">la pieza estrella</text>
<text x="12" y="128" font-size="11" font-weight="800" fill="#7b5fc7" font-family="Bricolage Grotesque">Mano</text><text x="288" y="128" font-size="9" font-weight="600" text-anchor="end" fill="#7b5fc7" font-family="Inter">lo que se coge</text>
</svg></div></div>'''

secciones = '''<div class="vis"><div class="diag"><svg viewBox="0 0 300 150" width="100%" height="100%" aria-hidden="true">
<rect x="0" y="0" width="300" height="150" fill="#f3f6f2"/>
<text x="150" y="20" font-size="9" font-weight="700" text-anchor="middle" fill="#5d5d66" font-family="Inter" letter-spacing="1">TU MESA VISTA DESDE ARRIBA</text>
<rect x="20" y="32" width="260" height="92" rx="6" fill="#fff" stroke="#1c1c1f1f"/>
<rect x="28" y="40" width="74" height="76" rx="4" fill="#9DB59A"/><rect x="108" y="40" width="58" height="76" rx="4" fill="#D9C2EC"/><rect x="172" y="40" width="50" height="76" rx="4" fill="#F07E2B" opacity=".85"/><rect x="228" y="40" width="44" height="76" rx="4" fill="#e8e2d6"/>
<text x="65" y="82" font-size="10" font-weight="800" text-anchor="middle" fill="#fff" font-family="Inter">Sudaderas</text>
<text x="137" y="82" font-size="10" font-weight="800" text-anchor="middle" fill="#5d4a7a" font-family="Inter">Zapatillas</text>
<text x="197" y="82" font-size="10" font-weight="800" text-anchor="middle" fill="#fff" font-family="Inter">Gorras</text>
<text x="250" y="82" font-size="10" font-weight="800" text-anchor="middle" fill="#6b5a3e" font-family="Inter">Parches</text>
<text x="150" y="141" font-size="9" font-weight="600" text-anchor="middle" fill="#5d5d66" font-family="Inter">El cliente busca por familias</text>
</svg></div></div>'''

def mesa_svg(llena):
    if llena:
        items = ''.join(f'<rect x="{12+ (i%9)*11}" y="{24+(i//9)*10}" width="10" height="8" rx="1.5" fill="{c}"/>' for i, c in enumerate(['#9DB59A','#D9C2EC','#F07E2B','#bdbdc4','#9DB59A','#F07E2B','#D9C2EC','#bdbdc4','#9DB59A']*3))
        return f'<svg viewBox="0 0 120 70" width="100%" height="72%" aria-hidden="true"><rect x="6" y="18" width="108" height="40" rx="4" fill="#cfcfd4"/>{items}</svg>'
    return '<svg viewBox="0 0 120 70" width="100%" height="72%" aria-hidden="true"><rect x="6" y="18" width="108" height="40" rx="4" fill="#fff"/><rect x="16" y="28" width="22" height="20" rx="2" fill="#9DB59A"/><rect x="49" y="24" width="22" height="24" rx="2" fill="#D9C2EC"/><rect x="82" y="30" width="22" height="18" rx="2" fill="#F07E2B"/></svg>'
respira = f'''<div class="vis"><div class="signs">
        <div class="sgn no"><span class="mk">✕</span>{mesa_svg(True)}<span class="cap">Todo junto: no se ve nada</span></div>
        <div class="sgn yes"><span class="mk">✓</span>{mesa_svg(False)}<span class="cap">Pocos y con aire: se ve todo</span></div>
      </div></div>'''

pack = '''<div class="vis"><div class="math">
  <div class="mrow"><span class="it">Sudadera</span><b>90 €</b><em>+</em><span class="it">Gorra</span><b>25 €</b><em>=</em><s>115 €</s></div>
  <div class="mrow hi"><span class="it">Pack Distrito Cero</span><em></em><span></span><span></span><em></em><strong>105 €</strong></div>
  <p class="msave">Te ahorras 10 €. Y no tienen que calcular nada.</p>
</div></div>'''

psico = '''<div class="vis"><div class="chips3">
  <div class="c3"><span class="t">Gancho</span><p>Algo barato a la vista: <b>parches desde 3 €</b>. Se acercan y miran el resto.</p></div>
  <div class="c3"><span class="t">Tachado</span><p><s>25 €</s> <b>20 €</b><br>Se ve el ahorro.</p></div>
  <div class="c3"><span class="t">Redondo</span><p><b>90 €</b> suena a calidad.<br><b>8,95 €</b>, a oferta.</p></div>
</div></div>'''

def cartel(cuerpo, cap):
    return f'''<div class="vis"><div class="poster">{cuerpo}</div><span class="pin" style="left:2.5mm;bottom:2.5mm"><i></i>{cap}</span></div>'''

sorteo = cartel('<div class="pst"><span class="logo">DISTRITO CERO <em>★</em></span><p class="big">¡Síguenos y entra en el sorteo de unas zapatillas pintadas a mano!</p><img class="qr" src="img/qr.png" alt=""></div>', 'Algo a cambio de su dato')
pagos = cartel('<div class="pst"><p class="small">Aquí puedes pagar con</p><div class="pays"><span>Tarjeta</span><span>Bizum</span><span>Efectivo</span></div></div>', 'Que nadie se vaya por no poder pagar')
hoja = '''<div class="vis"><div class="sheet"><p class="sh-t">Clientes del mercadillo</p>
<div class="sh-r sh-h"><span>Nombre</span><span>Instagram</span><span>¿Qué le gustó?</span></div>
<div class="sh-r"><span>Lucía</span><span>@lu.draws</span><span>Gorra lila</span></div>
<div class="sh-r"><span></span><span></span><span></span></div><div class="sh-r"><span></span><span></span><span></span></div>
</div><span class="pin" style="left:2.5mm;bottom:2.5mm"><i></i>Papel y boli también vale</span></div>'''

def persona(x, y, c):
    return f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/><rect x="{x-8}" y="{y+9}" width="16" height="20" rx="7" fill="{c}"/>'
actitud = f'''<div class="vis"><div class="signs">
        <div class="sgn no"><span class="mk">✕</span><svg viewBox="0 0 120 70" width="100%" height="72%" aria-hidden="true"><rect x="10" y="40" width="100" height="12" rx="3" fill="#cfcfd4"/>{persona(60,22,'#8a8a90')}<rect x="66" y="26" width="8" height="12" rx="1.5" fill="#1c1c1f"/></svg><span class="cap">Sentado y con el móvil</span></div>
        <div class="sgn yes"><span class="mk">✓</span><svg viewBox="0 0 120 70" width="100%" height="72%" aria-hidden="true"><rect x="10" y="44" width="70" height="12" rx="3" fill="#fff"/>{persona(98,16,'#1c1c1f')}<path d="M92 12 q6 4 12 0" stroke="#fff" stroke-width="2" fill="none"/></svg><span class="cap">De pie, a un lado y sonriendo</span></div>
      </div></div>'''

def frase(txt, cap):
    return f'''<div class="vis"><div class="quote-card"><p>«{txt}»</p></div><span class="pin" style="left:2.5mm;bottom:2.5mm"><i></i>{cap}</span></div>'''

cierre = '''<div class="vis"><div class="steps3">
  <div class="s3"><span>1</span><p>Bolsa bonita</p></div>
  <div class="s3"><span>2</span><p>Tarjeta con QR</p></div>
  <div class="s3"><span>3</span><p>«Ya me contarás qué tal la próxima vez»</p></div>
</div></div>'''

tarjeta_qr = '''<div class="vis"><div class="poster" style="background:#f3f6f2"><div class="qrcard"><img class="qrbig" src="img/qr.png" alt=""><div class="qrt"><span class="logo">DISTRITO CERO <em>★</em></span><p>Escanéame y verás<br>los próximos drops</p><span class="ig">@distritocero</span></div></div></div><span class="pin" style="left:2.5mm;bottom:2.5mm"><i></i>Tarjeta con QR para llevarse</span></div>'''

pages = []
pages.append(block(5, SAGE, '03', P1, 'Verticalidad', '3', 'alturas', 'Lo plano no se ve. <b>Arriba</b> atrae, <b>a los ojos</b> se vende y <b>a mano</b> se coge.', [
    tip('01', 'Tres alturas, tres trabajos', 'Cada altura tiene su misión. No pongas todo al mismo nivel.', alturas),
    tip('02', 'Escalones con lo que tengas', 'Cajas, bandejas o libros debajo del mantel crean niveles.', foto('f46.jpg', 'Puesto con bandejas de madera a distintas alturas', 'Bandejas y cajas = escalones', '50% 40%')),
    tip('03', 'La pirámide', 'Lo alto en el centro y bajando hacia los lados. Tu pieza estrella, arriba.', foto('f_piramide.jpg', 'Cajas de madera en pirámide con una zapatilla arriba', 'Lo mejor, en lo más alto', '50% 35%')),
    tip('04', 'Usa el aire', 'Sube el producto hacia arriba: más a la vista sin ocupar mesa.', foto('f_aire.jpg', 'Láminas enmarcadas colocadas unas sobre otras hacia arriba detrás de la mesa', 'Láminas hacia arriba', '50% 25%')),
], closer('f80.jpg', 'Mesas escalonadas llenas de producto navideño en una tienda', '50% 50%', C_H, 'Flying Tiger', 'Mesas a <b>distintas alturas</b>: el producto sube como una escalera.', 'Flying Tiger', 'Alberto', 'Si todo está a la misma altura, el ojo <b>no se para</b> en nada.', 'c_ALB_03.png')))

pages.append(block(6, SAGE, '04', P1, 'Orden en bloques', '1', 'stand,<br>1 marca', 'Como en diseño gráfico: <b>una base</b> que lo une todo y <b>bloques</b> encima. Así todo parece de la misma marca.', [
    tip('01', 'Una base que lo une', 'Escalones iguales: en uno las tazas, en otro las latas. Distinto producto, misma marca.', foto('f_base.jpg', 'Dos escaleras blancas de exposición, una con tazas y bolsas y otra con latas de té', 'Mismo escalón, distinto producto', '50% 40%')),
    tip('02', 'Secciones claras', 'Cada familia en su zona. Que el cliente encuentre sin preguntar.', secciones),
    tip('03', 'Agrupa por color', 'Un degradado de color guía la mirada de un lado a otro.', foto('f_color.jpg', 'Mesa con mantel verde, vasos verdes y cestas de mimbre a juego', 'Verde con verde, mimbre con mimbre', '50% 40%')),
    tip('04', 'Deja respirar', 'Menos producto, mejor colocado. El resto, en tu trastienda.', respira),
], closer('ref_malvon_vitrina2.jpg', 'Vitrina de Empanadas Malvón con las empanadas en filas y sus carteles', '50% 50%', C_H, 'Empanadas Malvón', 'Su vitrina tiene <b>siempre el mismo orden</b>: cada sabor en su sitio. El cliente lo encuentra a la primera.', 'Empanadas Malvón', 'Aitana', 'Sudaderas con sudaderas, gorras con gorras. Y todo <b>verde, lila y naranja</b>.', 'c_AIT_01.png')))

pages.append(block(7, SAGE, '05', P1, 'Ambiente', 'Luz', 'cálida', 'La luz y la decoración hacen que tu stand <b>apetezca</b>. Sin tapar nunca el producto.', [
    tip('01', 'Trae tu propia luz', 'La luz de la nave es gris. Unos flexos o una guirnalda cálida lo cambian todo.', foto('f_luz.jpg', 'Puesto de collares con flexos propios iluminando cada pieza', 'Focos propios sobre cada pieza', '50% 40%')),
    tip('02', 'Luz a la estrella', 'Un flexo o un foco pequeño sobre lo que más quieres vender.', foto('f23b.jpg', 'Flexos que iluminan joyas sobre una mesa', 'Flexo al producto', '50% 30%')),
    tip('03', 'Decora sin tapar', 'Plantas, ramas o cartulinas que acompañan. El producto manda.', foto('f_planta_c.jpg', 'Planta de eucalipto junto a las cajas del stand de Distrito Cero', 'Una planta al lado, no delante', '50% 50%')),
    tip('04', 'Monta una escena', 'Enseña cómo se usa: una mesa de Navidad, no un almacén.', foto('f52.jpg', 'Mesa con mantel de cuadros, vajilla navideña y cesta', 'Una escena, no un almacén', '50% 42%')),
], closer('f63w.jpg', 'Caseta de madera con adornos colgando y luz cálida', '40% 50%', C_H, 'Mercados navideños', '<b>Luz cálida</b> y adornos colgando: la caseta brilla como un farol.', 'mercados navideños', 'Alberto', 'Con la luz de la nave todo parece gris. Con la tuya, <b>parece un regalo</b>.', 'c_ALB_06.png')))

pages.append(block(8, ORANGE, '06', P2, 'Precios que venden', '100 %', 'a la vista', 'Si tienen que preguntar el precio, <b>muchos se van</b>. Y los que se quedan, regatean.', [
    tip('01', 'Siempre a la vista', 'Un precio por producto o un cartel por grupo. Junto a lo que vendes.', foto('f82.jpg', 'Productos con etiquetas de precio grandes y claras', 'Un precio por producto', '50% 50%')),
    tip('02', 'Packs con la cuenta hecha', 'Junta productos que van bien y ponles un precio redondo.', pack),
    tip('03', 'Ofertas que se entienden', '«4 por 15 €» se entiende andando. «–17 %», no.', foto('f76z3.jpg', 'Cartel rojo de 4 por 15 euros sobre un expositor', 'Oferta en un vistazo', '50% 50%')),
    tip('04', 'Juega con el precio', 'Tres trucos de psicología que usan las tiendas.', psico),
], closer('ref_malvon_menu.jpg', 'Cartel del Menú XL de Empanadas Malvón a 8,85 euros', '50% 30%', C_V, 'Empanadas Malvón', 'Su <b>Menú XL</b>: 3 empanadas y un refresco por 8,85 €. Todo junto y con un precio grande: nadie tiene que sumar.', 'Empanadas Malvón', 'Aitana', 'Si lo tienen que calcular, <b>no lo compran</b>.', 'c_AIT_05.png')))

pages.append(block(9, ORANGE, '07', P2, 'Que no se vayan sin dejar rastro', '1', 'QR', 'No todos compran hoy. Pero si te siguen, <b>te compran mañana</b>.', [
    tip('01', 'Un QR que se lleven', 'En una tarjeta o en la bolsa: se lo llevan a casa.', tarjeta_qr),
    tip('02', 'Algo a cambio', 'Un sorteo o un descuento: si ganan algo, te dan su dato.', sorteo),
    tip('03', 'Formas de pago a la vista', 'Tarjeta, Bizum y efectivo, en un cartel junto a la caja.', pagos),
    tip('04', 'Apunta quién te compra', 'Nombre, Instagram y qué le gustó. Te sirve para la próxima.', hoja),
], closer('ref_malvon_club2.jpg', 'Soporte A5 del Club Malvón con un código QR', '50% 50%', C_V, 'El club Malvón', 'Un soporte A5 en la vitrina: <b>«Gana premios por ser del club»</b> y un QR para apuntarte en un segundo.', 'Empanadas Malvón', 'Alberto', 'Una venta es hoy. <b>Un seguidor</b> son muchas ventas.', 'c_ALB_04.png')))

pages.append(block(10, ORANGE, '08', P2, 'Tips de venta', '0', 'móviles', 'Tu actitud también se ve <b>desde 3 metros</b>.', [
    tip('01', 'De pie y sin móvil', 'Sentado y mirando el móvil parece que no quieres vender.', actitud),
    tip('02', 'Saluda y deja mirar', 'Un hola y espacio. Nada de perseguir ni de soltar el discurso.', frase('¡Hola! ¿Qué tal? Mira con calma, sin prisa.', 'Un hola y dejas mirar')),
    tip('03', 'Palabras que se sienten', 'Suave, calentita, única: lo que se toca y se imagina, se compra.', frase('Es súper suave por dentro. ¿Quieres tocarla?', 'Despierta las ganas')),
    tip('04', 'Cierra pensando en la próxima', 'Das por hecho que vuelve: habla de la siguiente vez.', cierre),
], closer('ref_malvon_venta.jpg', 'Guía de venta de experto de Empanadas Malvón con frases para el cliente', '50% 30%', C_H, 'Empanadas Malvón', 'Su <b>venta de experto</b>: primero te invitan a probar, despiertan las ganas y te llevan a lo más completo.', 'Empanadas Malvón', 'Aitana', 'Les dejo tocar y luego les enseño <b>el pack</b>. ¡Funciona!', 'c_AIT_04.png')))

# ---------- checklist ----------
mont = ['Se ve desde 3 metros qué vendo', 'Mi nombre está en alto', 'Mantel hasta el suelo', 'Cajas y stock, debajo y ordenados', 'Tres alturas: arriba, ojos y mano', 'Productos agrupados por familias y color']
vent = ['Todos los precios a la vista', 'Un pack con la cuenta hecha', 'QR y formas de pago visibles', 'De pie, sin móvil y sonriendo']
def lista(items, start):
    return ''.join(f'<li><span class="bx"></span><span class="nn">{start+i:02d}</span>{t}</li>' for i, t in enumerate(items))
check_inner = band('✓', 'Final', 'Checklist del stand', '10', 'casillas') + f'''
  <p class="lead">Antes de abrir, repasa las 10. Si marcas todas, <b>tu stand está listo</b>.</p>
  <div class="cklist">
    <div class="ckcol" style="--c:var(--sage-deep)"><p class="lbl">Parte 1 · Montaje</p><ul>{lista(mont,1)}</ul></div>
    <div class="ckcol" style="--c:var(--orange-deep)"><p class="lbl">Parte 2 · Venta</p><ul>{lista(vent,7)}</ul>
      <div class="ckfinal"><b>Prueba final</b><p>Aléjate 3 metros, cuenta hasta 3… ¿se entiende qué vendes?</p></div></div>
  </div>
  <div class="closer solo" style="grid-template-columns:1fr 60mm 32mm">
    <div class="txt"><p class="lbl">Tu turno</p><h4>Ahora, monta el tuyo</h4><p>Con tu producto, tus precios y tu marca. Papel y boli: dibuja tu stand visto de frente y marca dónde va cada cosa.</p></div>
    <div class="bub"><p class="q">Alberto</p><p>Si marcas las 10, <b>tu stand ya vende</b> antes de que abras la boca.</p></div>
    <div class="fig"><img src="img/c_ALB_03.png" alt=""></div>
  </div>'''
pages.append(page(11, LILAC, check_inner))

css = '''
/* ---- componentes bloques 03–08 ---- */
.math{position:absolute;inset:0;background:#fdf6ef;display:flex;flex-direction:column;justify-content:center;gap:2.2mm;padding:3mm 3.5mm}
.mrow{display:grid;grid-template-columns:auto auto auto auto auto auto 1fr;align-items:center;gap:1.6mm;background:#fff;border-radius:2.4mm;padding:2mm 2.6mm;box-shadow:inset 0 0 0 1px var(--line)}
.mrow .it{font-size:7.8pt;font-weight:600;color:var(--muted)}
.mrow b{font-family:var(--fd);font-weight:800;font-size:12pt}
.mrow em{font-style:normal;font-weight:800;color:var(--orange-deep)}
.mrow s{justify-self:end;font-family:var(--fd);font-weight:700;font-size:11pt;color:#9a9aa2}
.mrow.hi{background:#fde9d8;box-shadow:inset 0 0 0 1.4px #F07E2B}
.mrow.hi .it{grid-column:1/6;color:var(--text);font-weight:700;font-size:9pt}
.mrow strong{justify-self:end;font-family:var(--fd);font-weight:800;font-size:17pt;color:var(--orange-deep);letter-spacing:-.02em}
.msave{font-size:7.6pt;font-weight:700;color:var(--orange-deep);text-align:center}
.chips3{position:absolute;inset:0;background:#fdf6ef;display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:2mm;padding:2.6mm}
.c3{background:#fff;border-radius:2.6mm;padding:2.4mm 2.2mm;box-shadow:inset 0 0 0 1px var(--line);display:flex;flex-direction:column;gap:1.6mm}
.c3 .t{align-self:flex-start;font-size:6.8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:var(--orange-deep);border-radius:99px;padding:.8mm 2.2mm}
.c3 p{font-size:7.6pt;line-height:1.32;color:var(--text-2)}
.c3 b{font-family:var(--fd);font-weight:800;color:var(--text)}
.c3 s{color:#9a9aa2;font-weight:700}
.poster{position:absolute;inset:0;background:#efeee9;display:grid;place-items:center;padding:3mm 3mm 9mm}
.pst{background:var(--dc-sage);border-radius:3mm;padding:3mm 4mm;display:grid;gap:2mm;justify-items:start;box-shadow:0 6px 14px -8px #0005;max-width:92%;position:relative}
.pst .logo{font-family:var(--fd);font-weight:800;font-size:10pt;color:#fff;line-height:1;white-space:nowrap}
.pst .logo em{font-style:normal;color:var(--dc-orange)}
.pst .big{font-family:var(--fd);font-weight:700;font-size:11pt;line-height:1.15;color:#1c1c1f;max-width:46mm}
.pst .small{font-size:8pt;font-weight:700;color:#1c1c1fcc;text-transform:uppercase;letter-spacing:.08em}
.pst .qr{position:absolute;right:3mm;top:3mm;width:12mm;height:12mm;border-radius:1.5mm;background:#fff}
.pays{display:flex;gap:1.6mm}
.pays span{background:#fff;border-radius:99px;padding:1.4mm 3mm;font-size:9pt;font-weight:700}
.sheet{position:absolute;inset:3mm 3mm 9mm;background:#fff;border-radius:2mm;box-shadow:0 6px 14px -8px #0004;padding:2.6mm 3mm;display:flex;flex-direction:column;gap:1mm;
  background-image:repeating-linear-gradient(transparent 0 5.4mm,#1c1c1f14 5.4mm 5.6mm)}
.sh-t{font-family:var(--fd);font-weight:700;font-size:9pt}
.sh-r{display:grid;grid-template-columns:1fr 1fr 1.3fr;gap:2mm;font-size:7.6pt;min-height:4.4mm;border-bottom:1px dashed #1c1c1f22;align-items:end}
.sh-h{font-weight:700;color:var(--muted);font-size:6.8pt;text-transform:uppercase;letter-spacing:.06em}
.quote-card{position:absolute;inset:3mm 3mm 9mm;background:var(--dc-sage);border-radius:3mm;display:grid;place-items:center;padding:3mm 5mm}
.quote-card p{font-family:var(--fd);font-weight:700;font-size:12.5pt;line-height:1.2;color:#1c1c1f;text-align:center}
.steps3{position:absolute;inset:0;background:#fdf6ef;display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm;padding:3.5mm;align-items:center}
.s3{background:#fff;border-radius:3mm;height:80%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;box-shadow:inset 0 0 0 1px var(--line)}
.s3 span{width:9mm;height:9mm;border-radius:50%;background:var(--orange-deep);color:#fff;display:grid;place-items:center;font-family:var(--fd);font-weight:800;font-size:12pt}
.s3 p{font-size:8.4pt;font-weight:700;text-align:center;padding:0 2mm}
.cklist{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.ckcol{background:#fff;border-radius:4.5mm;padding:4.5mm 5mm;box-shadow:var(--shadow),inset 0 0 0 1px var(--line)}
.ckcol .lbl{color:var(--c);margin-bottom:3mm}
.ckcol ul{list-style:none;display:grid;gap:2.4mm}
.ckcol li{display:grid;grid-template-columns:6.5mm 7mm 1fr;align-items:center;font-size:10pt;font-weight:500;line-height:1.3;padding:2.2mm 0;border-bottom:1px dashed #1c1c1f1f}
.ckcol li:last-child{border-bottom:0}
.bx{width:5mm;height:5mm;border-radius:1.4mm;border:1.6px solid var(--c)}
.nn{font-family:var(--fd);font-weight:800;font-size:9pt;color:var(--c)}
.ckfinal{margin-top:4mm;border-radius:3mm;padding:3mm 3.5mm;background:#f1ebfb;box-shadow:inset 0 0 0 1px #7b5fc733}
.ckfinal b{font-family:var(--fd);font-weight:800;color:#7b5fc7;font-size:10pt}
.ckfinal p{font-size:9pt;margin-top:1mm}
.closer.solo{padding-left:6mm;margin-top:8mm}
.closer h4{white-space:nowrap}
.closer .fig img.wide{height:45mm;top:5mm}
.closer .bub{position:relative;z-index:3}
.closer .fig{z-index:1}
.qrcard{display:grid;grid-template-columns:20mm 1fr;gap:4mm;align-items:center;background:#fff;border-radius:3mm;padding:4mm 5mm;box-shadow:0 8px 18px -10px #0005;width:72mm}
.qrbig{box-sizing:border-box;width:20mm;height:20mm;padding:2.6mm;background:#fff;border:.7mm solid #9DB59A;border-radius:2.6mm}
.qrt .logo{font-family:var(--fd);font-weight:800;font-size:10pt;line-height:1;color:#4f7350;white-space:nowrap}
.qrt .logo em{font-style:normal;color:var(--dc-orange)}
.qrt p{font-size:8pt;font-weight:600;margin:1.6mm 0 1mm;line-height:1.3}
.qrt .ig{font-size:7.4pt;font-weight:700;color:#7b5fc7}
.pst{padding-right:17mm}
.pst .big{font-size:10pt}
.pst .qr{top:auto;bottom:3mm}
.ckcol li{font-size:11pt;padding:3.4mm 0}
.ckfinal{padding:4mm 4mm}
.ckfinal p{font-size:10pt}

'''

p = str(__import__('pathlib').Path(__file__).with_name('muestra.html'))
s = open(p).read()
s = re.sub(r'\n<!-- ============ (5|6|7|8|9|10|11) ============ -->.*?</section>\n', '', s, flags=re.S)
s = re.sub(r'\n/\* ---- componentes bloques 03–08 ---- \*/.*?(?=/\* Mapa del capítulo \*/)', '\n', s, flags=re.S)
s = s.replace('/* Mapa del capítulo */', css + '/* Mapa del capítulo */')
s = s.replace('\n</body>', ''.join(pages) + '\n</body>')
open(p, 'w').write(s)
print('ok', s.count('class="page'))
