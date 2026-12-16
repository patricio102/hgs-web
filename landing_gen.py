# Genera landing/index.html y landing/en/index.html (landing HGS, prompt de Pato 03-dic-2026).
# Los marcadores [[...]] quedan visibles a propósito: son datos que Pato debe completar.
import html, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "landing")
URL = "https://hgs.cl"
MAIL = "patricio@hgs.cl"
FORMSPREE = "https://formsubmit.co/ajax/patricio@hgs.cl"
CRM = "https://crm.hgs.cl"  # portal de seguimiento de compras para clientes (HGS App)

def ph(s):
    """Envuelve los marcadores [[...]] en un <span class="ph"> para que se vean."""
    out, i = "", 0
    while True:
        a = s.find("[[", i)
        if a < 0:
            return out + s[i:]
        b = s.find("]]", a)
        out += s[i:a] + f'<span class="ph">{s[a:b+2]}</span>'
        i = b + 2

# ---------- íconos de línea propios (stroke = currentColor) ----------
def svg(body, color="var(--hgs-green-ink)"):
    return (f'<svg viewBox="0 0 32 32" fill="none" stroke="{color}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

IC = {
    "brand": '<path d="M5 9l11-5 11 5v14l-11 5-11-5z"/><path d="M5 9l11 5 11-5M16 14v14"/><circle cx="21.5" cy="18.5" r="2"/>',
    "product": '<circle cx="16" cy="16" r="5"/><path d="M16 4v4M16 24v4M4 16h4M24 16h4M7.5 7.5l2.8 2.8M21.7 21.7l2.8 2.8M7.5 24.5l2.8-2.8M21.7 10.3l2.8-2.8"/>',
    "quality": '<path d="M16 3l10 4v8c0 6.5-4.3 11.3-10 14-5.7-2.7-10-7.5-10-14V7z"/><path d="M11 16l3.5 3.5L21 13"/>',
    "logistics": '<rect x="3" y="11" width="18" height="12" rx="1.5"/><path d="M21 15h4.5l3.5 4v4h-8"/><circle cx="9" cy="25" r="2.3"/><circle cx="24" cy="25" r="2.3"/><path d="M7 11v12M12 11v12M17 11v12"/>',
    "lock": '<rect x="7" y="14" width="18" height="14" rx="2.5"/><path d="M11 14v-4a5 5 0 0110 0v4"/><path d="M16 20v3"/>',
    "slide": '<rect x="3" y="11" width="26" height="4" rx="1"/><rect x="7" y="17" width="22" height="4" rx="1"/><circle cx="8" cy="13" r=".6"/><circle cx="12" cy="19" r=".6"/>',
    "handle": '<path d="M6 21V14a3 3 0 013-3h14a3 3 0 013 3v7"/><path d="M4 21h4M24 21h4"/>',
    "ladder": '<path d="M10 4L6 28M22 4l4 24"/><path d="M9.3 9h13.4M8.5 14.5h15M7.7 20h16.6M6.9 25.5h18.2"/>',
    "roof": '<path d="M3 17L16 6l13 11"/><path d="M7 14v13h18V14"/><path d="M7 19h18M7 23h18"/>',
    "membrane": '<path d="M4 9c4-3 8 3 12 0s8-3 12 0"/><path d="M4 16c4-3 8 3 12 0s8-3 12 0"/><path d="M4 23c4-3 8 3 12 0s8-3 12 0"/>',
    "wire": '<path d="M4 6l24 20M28 6L4 26M4 16h24"/><path d="M9.5 10.5l2 -2M20.5 21.5l2-2M20.5 10.5l2 2M9.5 21.5l2 2"/>',
    "screw": '<path d="M11 4h10l-1.5 4h-7z"/><path d="M13 8v14l3 6 3-6V8"/><path d="M13 11l6 2M13 15l6 2M13 19l6 2"/>',
    "wheel": '<circle cx="16" cy="18" r="9"/><circle cx="16" cy="18" r="3"/><path d="M16 9V4M10 4h12"/>',
    "bag": '<path d="M8 8h16l2 20H6z"/><path d="M8 8l2-4h12l2 4"/><path d="M11 14h10M11 18h10"/>',
}

T = {
 "es": {
  "lang": "es", "pre": "", "other": "en/", "self_path": "",
  "title": "HGS – Hardware Global Sourcing | Marcas propias desde Asia para la ferretería",
  "desc": "Desarrollamos marcas propias en Asia para cadenas, distribuidores y ferreterías de Latinoamérica: producto, marca, calidad y logística, con equipo en Santiago y Shanghái.",
  "og_locale": "es_CL", "skip": "Saltar al contenido", "menu": "Abrir menú",
  "nav": [("what", "Lo que hacemos"), ("cats", "Categorías"), ("how", "Cómo trabajamos"), ("team", "Equipo")],
  "book": "Agendar reunión", "client": "Acceso clientes",
  "h1": ["Tu marca propia,", "desarrollada en Asia."],
  "sub": "Ferretería, herrajes y materiales de construcción para cadenas, distribuidores y ferreterías de Latinoamérica. De la idea al contenedor, con equipo en Santiago y en Shanghái.",
  "cta2": "Ver lo que hacemos",
  "cards": [("20+", "Años de experiencia del equipo"), ("Santiago · Shanghái", "Equipo en ambos extremos"), ("Decenas", "De fábricas aprobadas")],
  "prob_eb": "Por qué HGS",
  "prob_h": "Comprar en China es fácil. Que llegue exactamente lo que pediste, no tanto.",
  "prob_p": "Especificaciones que se interpretan distinto, muestras que no se parecen a la producción, empaques que no cumplen lo acordado. Nosotros estamos en ambos extremos para que tu marca llegue como la diseñaste.",
  "what_eb": "Lo que hacemos", "what_h": "Un solo equipo, desde la idea hasta el embarque.",
  "blocks": [
    ("brand", "Desarrollo de marcas propias", "Creamos y cuidamos tu marca en cada pieza que toca el cliente final.",
     ["Diseño de marca y empaque", "Artes de empaque y etiquetas", "Manuales e instructivos", "Fichas técnicas"]),
    ("product", "Desarrollo de productos", "Encontramos la fábrica correcta y convertimos tu idea en una especificación clara.",
     ["Búsqueda y evaluación de fábricas", "Muestras y aprobación", "Especificaciones técnicas"]),
    ("quality", "Aseguramiento de calidad", "Verificamos antes de que el producto salga de China, no cuando ya llegó.",
     ["Auditorías de fábrica", "Inspecciones pre-embarque", "Control contra especificación aprobada"]),
    ("logistics", "Logística y documentación", "Coordinamos la salida de tu carga para que llegue sin sorpresas.",
     ["Consolidación de carga", "Documentos de exportación", "Coordinación de embarques FOB"]),
  ],
  "cats_eb": "Categorías", "cats_h": "Especialistas en ferretería y construcción.",
  "cats_p": "No hacemos de todo. Hacemos esto, y lo conocemos a fondo.",
  "cats": [("lock", "Cerraduras y herrajes"), ("slide", "Herrajes para muebles (correderas y bisagras)"), ("handle", "Manillas y tiradores"),
           ("ladder", "Escalas"), ("roof", "Techumbre y revestimientos"), ("wire", "Alambres y mallas"),
           ("screw", "Fijaciones"), ("wheel", "Ruedas"), ("bag", "Sacos y embalajes")],
  "figs": [("20+", "Años de experiencia del equipo"), ("Decenas", "De fábricas aprobadas"),
           ("Santiago · Shanghái", "Equipo en ambos extremos")],
  "figs_label": "Cifras",
  "how_eb": "Cómo trabajamos", "how_h": "De la idea al contenedor, en seis pasos.",
  "steps": [("Brief", "Entendemos tu categoría, tu cliente final y tu meta comercial."),
            ("Fábricas", "Buscamos y evaluamos proveedores que calcen con tu estándar."),
            ("Muestras", "Desarrollamos y ajustamos muestras hasta tu aprobación."),
            ("Marca y empaque", "Diseñamos artes, etiquetas, manuales y fichas técnicas."),
            ("Producción y calidad", "Seguimos la producción e inspeccionamos antes del embarque."),
            ("Embarque", "Coordinamos documentos y despacho FOB desde China.")],
  "team_eb": "Equipo", "team_h": "Más de 20 años de experiencia, en ambos lados del Pacífico.",
  "team": [("PC", "Patricio Campos", "Fundador · Santiago, Chile",
            "Fundó HGS en 2017. Antes fue Import Merchant corporativo en Sodimac y Product Manager en Imperial, con trayectoria en compras internacionales y desarrollo de producto para el retail de ferretería y mejoramiento del hogar."),
           ("P", "Phoebe", "Cofundadora · Shanghái, China",
            "Cerca de 20 años de trayectoria en la industria de ferretería y herrajes en China, con experiencia en desarrollo de proveedores, control de calidad y comercio exterior.")],
  "team_photo_alt": "Patricio Campos y Phoebe, fundadores de HGS, en China",
  "form_eb": "Conversemos", "form_h": "Agenda una reunión.",
  "form_p": "Cuéntanos qué categoría quieres desarrollar y te contactamos para coordinar.",
  "f": {"name": "Nombre", "company": "Empresa", "email": "Correo", "phone": "Teléfono", "country": "País",
        "cat": "Categoría de interés", "msg": "Mensaje", "choose": "Elige una opción", "other_cat": "Otra"},
  "countries": ["Chile", "Perú", "Colombia", "Ecuador", "Bolivia", "Argentina", "México", "Otro"],
  "send": "Enviar solicitud", "note": "Respondemos en días hábiles. Tus datos solo se usan para contactarte.",
  "ok": "¡Gracias! Recibimos tu solicitud y te contactaremos pronto.",
  "bad": f"No pudimos enviar tu solicitud. Escríbenos a {MAIL}.",
  "req_note": "* Campo obligatorio",
  "foot_line": "Desarrollamos marcas propias en Asia para la ferretería y construcción de Latinoamérica.",
  "foot_loc": "Santiago, Chile · Equipo propio en Shanghái, China",
 },
 "en": {
  "lang": "en", "pre": "../", "other": "../", "self_path": "en/",
  "title": "HGS – Hardware Global Sourcing | Private labels from Asia for the hardware industry",
  "desc": "We develop private-label brands in Asia for Latin American retail chains, distributors and hardware stores: product, brand, quality and logistics, with teams in Santiago and Shanghai.",
  "og_locale": "en_US", "skip": "Skip to content", "menu": "Open menu",
  "nav": [("what", "What we do"), ("cats", "Categories"), ("how", "How we work"), ("team", "Team")],
  "book": "Book a meeting", "client": "Client access",
  "h1": ["Your private label,", "developed in Asia."],
  "sub": "Hardware, fittings and building materials for retail chains, distributors and hardware stores across Latin America. From idea to container, with teams in Santiago and Shanghai.",
  "cta2": "See what we do",
  "cards": [("20+", "Years of team experience"), ("Santiago · Shanghai", "A team at both ends"), ("Dozens", "Of approved factories")],
  "prob_eb": "Why HGS",
  "prob_h": "Buying in China is easy. Getting exactly what you ordered is not.",
  "prob_p": "Specs read differently, samples that don't match production, packaging that misses what was agreed. We're on both ends so your brand arrives the way you designed it.",
  "what_eb": "What we do", "what_h": "One team, from idea to shipment.",
  "blocks": [
    ("brand", "Private-label brand development", "We build and protect your brand in every piece your end customer touches.",
     ["Brand and packaging design", "Packaging artwork and labels", "Manuals and instructions", "Technical data sheets"]),
    ("product", "Product development", "We find the right factory and turn your idea into a clear specification.",
     ["Factory sourcing and assessment", "Samples and approval", "Technical specifications"]),
    ("quality", "Quality assurance", "We check before the product leaves China, not after it arrives.",
     ["Factory audits", "Pre-shipment inspections", "Checks against the approved spec"]),
    ("logistics", "Logistics and documentation", "We coordinate your cargo so it arrives without surprises.",
     ["Cargo consolidation", "Export documents", "FOB shipment coordination"]),
  ],
  "cats_eb": "Categories", "cats_h": "Specialists in hardware and construction.",
  "cats_p": "We don't do everything. We do this, and we know it in depth.",
  "cats": [("lock", "Locks and hardware"), ("slide", "Furniture fittings (drawer slides and hinges)"), ("handle", "Handles and pulls"),
           ("ladder", "Ladders"), ("roof", "Roofing and siding"), ("wire", "Wire and mesh"),
           ("screw", "Fixings"), ("wheel", "Wheels"), ("bag", "Bags and packaging")],
  "figs": [("20+", "Years of team experience"), ("Dozens", "Of approved factories"),
           ("Santiago · Shanghai", "A team at both ends")],
  "figs_label": "Figures",
  "how_eb": "How we work", "how_h": "From idea to container, in six steps.",
  "steps": [("Brief", "We understand your category, your end customer and your commercial goal."),
            ("Factories", "We find and assess suppliers that meet your standard."),
            ("Samples", "We develop and refine samples until you approve."),
            ("Brand and packaging", "We design artwork, labels, manuals and data sheets."),
            ("Production and quality", "We follow production and inspect before shipment."),
            ("Shipment", "We coordinate documents and FOB dispatch from China.")],
  "team_eb": "Team", "team_h": "Over 20 years of experience, on both sides of the Pacific.",
  "team": [("PC", "Patricio Campos", "Founder · Santiago, Chile",
            "Founded HGS in 2017. Previously Corporate Import Merchant at Sodimac and Product Manager at Imperial, with a background in international sourcing and product development for hardware and home-improvement retail."),
           ("P", "Phoebe", "Co-founder · Shanghai, China",
            "Nearly 20 years in China's hardware and fittings industry, with experience in supplier development, quality control and international trade.")],
  "team_photo_alt": "Patricio Campos and Phoebe, HGS founders, in China",
  "form_eb": "Let's talk", "form_h": "Book a meeting.",
  "form_p": "Tell us which category you want to develop and we'll get in touch to schedule.",
  "f": {"name": "Name", "company": "Company", "email": "Email", "phone": "Phone", "country": "Country",
        "cat": "Category of interest", "msg": "Message", "choose": "Choose an option", "other_cat": "Other"},
  "countries": ["Chile", "Peru", "Colombia", "Ecuador", "Bolivia", "Argentina", "Mexico", "Other"],
  "send": "Send request", "note": "We reply on business days. Your data is only used to contact you.",
  "ok": "Thank you! We received your request and will be in touch soon.",
  "bad": f"We couldn't send your request. Email us at {MAIL}.",
  "req_note": "* Required field",
  "foot_line": "We develop private-label brands in Asia for the Latin American hardware and construction industry.",
  "foot_loc": "Santiago, Chile · Our own team in Shanghai, China",
 },
}

ARROW = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10h12M11 5l5 5-5 5"/></svg>'
LOCK = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4.5" y="9" width="11" height="8" rx="1.8"/><path d="M7 9V6.5a3 3 0 016 0V9"/></svg>'
BURGER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>'

def count_attr(v):
    if v.endswith("+") and v[:-1].isdigit():
        return f' data-count="{v[:-1]}" data-suffix="+"'
    return ""

def field(fid, label, kind="input", required=False, typ="text", options=None, auto="", full=False, ph_choose=""):
    star = ' <span class="req" aria-hidden="true">*</span>' if required else ""
    req = ' data-required required aria-required="true"' if required else ""
    desc = f' aria-describedby="{fid}-err"' if required else ""
    inv = ' aria-invalid="false"' if required else ""
    ac = f' autocomplete="{auto}"' if auto else ""
    if kind == "select":
        opts = f'<option value="">{ph_choose}</option>' + "".join(f"<option>{html.escape(o)}</option>" for o in options)
        ctl = f'<select id="{fid}" name="{label}"{req}{desc}{inv}>{opts}</select>'
    elif kind == "textarea":
        ctl = f'<textarea id="{fid}" name="{label}" rows="4"{desc}></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{label}" type="{typ}"{ac}{req}{desc}{inv}>'
    err = f'<p class="err" id="{fid}-err" role="alert"></p>' if required else ""
    return f'<div class="field"><label for="{fid}">{label}{star}</label>{ctl}{err}</div>'

BLOCK_IMG = ["foto-marcas-propias", "foto-desarrollo-productos", "foto-calidad", "foto-logistica"]
BLOCK_VID = [None, None, None, "logistica"]  # video corto en bucle; la foto queda como portada
BLOCK_ALT = {
  "es": ["Equipo revisando empaques de una marca propia: blíster, caja de venta, exhibidor, dispensador y caja máster junto a los productos",
         "Mesa redonda vista desde arriba: equipo dibujando bocetos de productos con medidas, reglas, lápices y computadores",
         "Inspector midiendo tiradores con pie de metro junto a cajas máster abiertas con sus marcas de embarque y pallets listos",
         "Documentos de exportación, camión, puerto y buque portacontenedores"],
  "en": ["Team reviewing private-label packaging: blister, retail box, display, dispenser and master carton next to the products",
         "Round table seen from above: a team sketching products with dimensions, rulers, pencils and laptops",
         "Inspector measuring cabinet pulls with a caliper next to opened master cartons with shipping marks and ready pallets",
         "Export documents, truck, port and container ship"],
}

# Fotos de cada categoría (se alternan solas). Archivo en assets/img/categorias/<nombre>.webp, 800x600.
CAT_IMG = {
  "lock": [("lock-1", "Cerradura de pomo de acero inoxidable para baño", "Stainless steel privacy knob lock"),
           ("lock-2", "Pomo de acero inoxidable instalado en una puerta", "Stainless steel knob installed on a door"),
           ("lock-3", "Cerradura de manilla tubular de acero inoxidable", "Stainless steel tubular lever lock")],
  "slide": [("slide-1", "Bisagra, correderas y tiradores para muebles", "Hinge, drawer slides and pulls"),
            ("slide-2", "Bisagra cazoleta", "Concealed cabinet hinge"),
            ("slide-3", "Correderas telescópicas sobre sus cajas", "Ball-bearing drawer slides on their cartons"),
            ("slide-4", "Correderas de rodillo", "Roller drawer slides")],
  "handle": [("handle-1", "Tiradores negros en un mueble de cocina", "Black pulls on a kitchen cabinet"),
             ("handle-2", "Manilla de acero en una puerta", "Steel lever handle on a door"),
             ("handle-3", "Tiradores embutidos de acero", "Recessed steel pulls"),
             ("handle-4", "Tirador negro en un cajón blanco", "Black pull on a white drawer")],
  "ladder": [("ladder-1", "Escala tijera, escala multipropósito y piso de dos peldaños", "Step ladder, multi-purpose ladder and two-step stool")],
  "roof": [("roof-1", "Casa con revestimiento metálico gris grafito", "House clad in graphite grey metal siding"),
           ("roof-2", "Casa con revestimiento metálico color madera", "House clad in wood-look metal siding"),
           ("roof-3", "Cabaña con revestimiento y techo metálico", "Cabin with metal siding and roof"),
           ("roof-4", "Instalación de paneles de revestimiento", "Installing siding panels")],
  "wire": [("wire-1", "Rollos de malla hexagonal galvanizada", "Galvanized hexagonal wire mesh rolls"),
           ("wire-2", "Rollos de alambre de púas galvanizado", "Galvanized barbed wire coils"),
           ("wire-3", "Alambre de púas", "Barbed wire"),
           ("wire-4", "Rollos de alambre", "Wire coils")],
  "screw": [("screw-1", "Tornillos para volcanita, lenteja y aglomerado", "Drywall, wafer-head and chipboard screws")],
  "wheel": [("wheel-1", "Rueda neumática de carretilla 3,50 x 8 con llanta roja", "3.50-8 pneumatic wheelbarrow wheel with red rim"),
            ("wheel-2", "Carretilla de 60 litros con tolva verde", "60-liter wheelbarrow with green tray"),
            ("wheel-3", "Ruedas de carretilla con llanta roja y azul", "Wheelbarrow wheels with red and blue rims"),
            ("wheel-4", "Plataforma de arrastre con ruedas", "Furniture dolly with castors")],
  "bag": [("bag-1", "Sacos de escombros de colores, impresos y sin impresión", "Colored debris bags, printed and plain"),
          ("bag-2", "Saco de escombros en obra", "Debris bag on a job site"),
          ("bag-3", "Sacos de escombros doblados y llenos", "Folded and filled debris bags")],
}

def block_media(L, pre, k):
    img = f"{pre}assets/img/servicios/{BLOCK_IMG[k]}.webp"; alt = BLOCK_ALT[L][k]
    if BLOCK_VID[k]:
        return (f'<figure class="block-media"><video muted loop playsinline preload="none" role="img" aria-label="{alt}" '
                f'poster="{img}" data-src="{pre}assets/video/{BLOCK_VID[k]}.mp4"></video></figure>')
    return (f'<figure class="block-media"><img src="{img}" alt="{alt}" width="1280" height="800" '
            f'loading="lazy" decoding="async"></figure>')

def cat_card(L, k, ic, name, pre):
    pics = CAT_IMG.get(ic, [])
    on = ' class="on"'
    imgs = "".join(f'<img src="{pre}assets/img/categorias/{f}.webp" alt="{es if L == "es" else en}" width="800" height="600" '
                   f'loading="lazy" decoding="async"{on if j == 0 else ""}>' for j, (f, es, en) in enumerate(pics))
    return (f'<li class="cat reveal" style="--i:{k}"><div class="cat-media">{imgs}</div>'
            f'<div class="cat-label">{svg(IC[ic])}<span>{name}</span></div></li>')


# ---------- HGS App (video de la app) ----------
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
CHECK = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 10.5l3.5 3.5 7.5-8"/></svg>'
PHONE = '<svg viewBox="0 0 32 32" fill="none" stroke="var(--hgs-green-ink)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="20" height="14" rx="2"/><path d="M9 24h8M13 20v4"/><rect x="21" y="11" width="8" height="15" rx="1.8"/><path d="M24.5 23h1"/></svg>'
APP = {
  "es": {"nav": "HGS App", "eb": "HGS App",
         "a_h": "Tus compras desde China, en un solo lugar.",
         "a_p": "Cada cliente tiene su propio acceso para seguir sus órdenes sin escribir un correo: en qué etapa va cada PO, cuándo llega y todos sus documentos. En el PC o en el celular.",
         "b_h": "¿Cuándo llegan las bisagras? Ya no tienes que preguntar.",
         "b_p": "Con HGS App sigues cada orden en línea: etapa, fecha de llegada y documentos, en el PC o en el celular.",
         "c_h": "Seguimiento en línea · HGS App",
         "c_p": "Sigue tus órdenes sin escribir un correo: etapa, llegada, documentos y fichas técnicas, en el PC o en el celular.",
         "items": ["Etapa y fecha de llegada de cada orden", "PI, factura, packing list, BL y certificado de origen",
                   "Ficha técnica de cada producto", "Solicitud de productos nuevos"],
         "play": "Ver video · 1 min", "demo": "Pide una demostración", "close": "Cerrar", "hero": "Ver HGS App · 1 min",
         "label": "Video de HGS App: seguimiento de compras, etapa de cada orden, documentos y fichas técnicas"},
  "en": {"nav": "HGS App", "eb": "HGS App",
         "a_h": "Your purchases from China, in one place.",
         "a_p": "Every client gets their own login to follow their orders without sending an email: the stage of each PO, its arrival date and all its documents. On a computer or a phone.",
         "b_h": "When do the hinges arrive? No need to ask anymore.",
         "b_p": "With HGS App you follow every order online: stage, arrival date and documents, on a computer or a phone.",
         "c_h": "Online tracking · HGS App",
         "c_p": "Follow your orders without sending an email: stage, arrival, documents and spec sheets, on a computer or a phone.",
         "items": ["Stage and arrival date of every order", "PI, invoice, packing list, B/L and certificate of origin",
                   "Spec sheet for every product", "Requests for new products"],
         "play": "Watch video · 1 min", "demo": "Request a demo", "close": "Close", "hero": "Watch HGS App · 1 min",
         "label": "HGS App video: purchase tracking, order stages, documents and spec sheets"},
}

def app_player(L, pre, teaser=False):
    a = APP[L]
    extra = f' muted loop data-teaser="{pre}assets/video/hgs-app-teaser.mp4"' if teaser else ''
    return (f'<div class="app-player{" is-teaser" if teaser else ""}" data-full="{pre}assets/video/hgs-app.mp4">'
            f'<video playsinline preload="none" poster="{pre}assets/img/app/hgs-app-poster.jpg" aria-label="{a["label"]}"{extra}></video>'
            f'<button class="app-play" type="button"><span class="app-play-ic">{PLAY}</span><span>{a["play"]}</span></button></div>')

def app_list(L):
    return "".join(f"<li>{CHECK}<span>{x}</span></li>" for x in APP[L]["items"])

def app_ctas(L, t, cls=""):
    a = APP[L]
    return (f'<div class="app-ctas{cls}"><a class="btn btn-client" href="{CRM}">{LOCK}{t["client"]}</a>'
            f'<a class="btn btn-primary" href="#book">{a["demo"]} {ARROW}</a></div>')

def app_section_a(L, pre, t):
    a = APP[L]
    return f"""
<section class="section app app-a" id="app" aria-labelledby="app-h">
  <div class="wrap app-grid">
    <div class="app-copy reveal"><p class="eyebrow">{a["eb"]}</p><h2 id="app-h">{a["a_h"]}</h2><p class="lead">{a["a_p"]}</p>
      <ul class="app-list">{app_list(L)}</ul>{app_ctas(L, t)}</div>
    <div class="app-media reveal" style="--i:1">{app_player(L, pre)}</div>
  </div>
</section>
"""

def app_section_b(L, pre, t):
    a = APP[L]
    return f"""
<section class="section app app-b" id="app" aria-labelledby="app-h">
  <div class="wrap">
    <div class="app-head reveal"><p class="eyebrow">{a["eb"]}</p><h2 id="app-h">{a["b_h"]}</h2><p class="lead">{a["b_p"]}</p></div>
    <div class="app-media reveal">{app_player(L, pre, teaser=True)}</div>
    <ul class="app-list app-chips reveal">{app_list(L)}</ul>
    {app_ctas(L, t, " center")}
  </div>
</section>
"""

def app_block_c(L, pre, t):
    a = APP[L]
    return (f'<article class="block block-wide reveal">'
            f'<button class="block-media app-thumb" type="button" data-app-open aria-label="{a["play"]}">'
            f'<img src="{pre}assets/img/app/hgs-app-poster.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async">'
            f'<span class="app-play"><span class="app-play-ic">{PLAY}</span><span>{a["play"]}</span></span></button>'
            f'<div class="block-body"><div class="ic">{PHONE}</div><h3>{a["c_h"]}</h3><p>{a["c_p"]}</p>'
            f'<ul>{"".join(f"<li>{x}</li>" for x in a["items"])}</ul>{app_ctas(L, t)}</div></article>')

def app_dialog(L, pre):
    a = APP[L]
    return (f'<dialog class="app-dlg" id="app-dlg" aria-label="HGS App">'
            f'<button class="app-dlg-x" type="button" aria-label="{a["close"]}">&times;</button>{app_player(L, pre)}</dialog>')

def prop_bar(variant):
    links = "".join(f'<a href="../{v.lower()}/"{" aria-current=\"page\"" if v == variant else ""}>{v}</a>' for v in "ABC")
    return f'<nav class="prop-bar" aria-label="Propuestas">Propuesta {links}<a href="../../">Actual</a></nav>'

def page(L, variant=None, pre_override=None):
    t = dict(T[L])
    if pre_override is not None:
        t["pre"] = pre_override; t["other"] = pre_override + ("en/" if L == "es" else "")
    pre = t["pre"]; es = L == "es"
    nav = list(t["nav"])
    if variant == "A": nav.insert(3, ("app", APP[L]["nav"]))
    if variant == "B": nav.insert(0, ("app", APP[L]["nav"]))
    t["nav"] = nav
    other_lang = "en" if es else "es"
    lang_sw = (f'<span class="lang" aria-label="{"Idioma" if es else "Language"}">'
               + (f'<span aria-current="true">ES</span><span class="sep">|</span><a href="{t["other"]}" hreflang="en" lang="en">EN</a>' if es
                  else f'<a href="{t["other"]}" hreflang="es" lang="es">ES</a><span class="sep">|</span><span aria-current="true">EN</span>')
               + '</span>')
    navlinks = "".join(f'<a href="#{k}">{v}</a>' for k, v in t["nav"])
    cards = "".join(f'<div class="gcard"><div class="v">{ph(v)}</div><div class="t">{ph(x)}</div></div>' for v, x in t["cards"])
    blocks = "".join(
        f'<article class="block reveal" style="--i:{k % 2}">'
        f'{block_media(L, pre, k)}'
        f'<div class="block-body"><div class="ic">{svg(IC[ic])}</div><h3>{h}</h3><p>{p}</p>'
        f'<ul>{"".join(f"<li>{li}</li>" for li in items)}</ul></div></article>' for k, (ic, h, p, items) in enumerate(t["blocks"]))
    chips = "".join(cat_card(L, k, ic, n, pre) for k, (ic, n) in enumerate(t["cats"]))
    figs = "".join(f'<div class="fig reveal" style="--i:{k}"><div class="v{' long' if len(v) > 6 else ''}"{count_attr(v)}>{ph(v)}</div><div class="t">{ph(x)}</div></div>' for k, (v, x) in enumerate(t["figs"]))
    steps = "".join(f'<li class="step reveal" style="--i:{i - 1}"><span class="n">{i}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(t["steps"], 1))
    team = "".join(f'<article class="person reveal" style="--i:{k}"><div class="avatar" aria-hidden="true">{ini}</div>'
                   f'<div><h3>{n}</h3><p class="role">{r}</p></div><p>{d}</p></article>' for k, (ini, n, r, d) in enumerate(t["team"]))
    f = t["f"]
    cat_opts = [n for _, n in t["cats"]] + [f["other_cat"]]
    form = f'''
<form id="contact-form" novalidate data-endpoint="{FORMSPREE}" data-mail="{MAIL}" action="{FORMSPREE}" method="POST">
  <input type="hidden" name="_subject" value="{'Solicitud de reunión – sitio HGS' if es else 'Meeting request – HGS website'}">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <div class="row two">{field("f-name", f["name"], required=True, auto="name")}{field("f-company", f["company"], required=True, auto="organization")}</div>
  <div class="row two">{field("f-email", f["email"], required=True, typ="email", auto="email")}{field("f-phone", f["phone"], typ="tel", auto="tel")}</div>
  <div class="row two">{field("f-country", f["country"], kind="select", required=True, options=t["countries"], ph_choose=f["choose"])}{field("f-cat", f["cat"], kind="select", options=cat_opts, ph_choose=f["choose"])}</div>
  <div class="row">{field("f-msg", f["msg"], kind="textarea")}</div>
  <div class="hp" aria-hidden="true"><label for="f-hp">Website</label><input id="f-hp" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
  <div class="form-actions">
    <button class="btn btn-primary" type="submit"><span class="spinner" aria-hidden="true"></span>{t["send"]} {ARROW}</button>
    <p class="form-note">{t["note"]} <span aria-hidden="true">{t["req_note"]}</span></p>
  </div>
  <p class="form-status ok" id="form-ok" role="status" tabindex="-1" hidden>{t["ok"]}</p>
  <p class="form-status bad" id="form-bad" role="alert" tabindex="-1" hidden>{ph(t["bad"])}</p>
</form>'''
    canon = f'{URL}/{t["self_path"]}'
    jsonld = ('{"@context":"https://schema.org","@type":"Organization","name":"HGS – Hardware Global Sourcing",'
              f'"url":"{URL}","logo":"{URL}/assets/img/logo-hgs.svg",'
              '"location":[{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"Santiago","addressCountry":"CL"}},'
              '{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"Shanghai","addressCountry":"CN"}}],'
              f'"contactPoint":{{"@type":"ContactPoint","contactType":"sales","email":"{MAIL}","availableLanguage":["es","en"]}}}}')
    return f'''<!doctype html>
<html lang="{t["lang"]}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">{'\n<meta name="robots" content="noindex">' if variant else ""}
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="es" href="{URL}/">
<link rel="alternate" hreflang="en" href="{URL}/en/">
<link rel="alternate" hreflang="x-default" href="{URL}/">
<meta name="theme-color" content="#0E1B1F">
<meta property="og:type" content="website">
<meta property="og:site_name" content="HGS – Hardware Global Sourcing">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}/assets/img/og-hgs.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{t["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t["title"]}">
<meta name="twitter:description" content="{t["desc"]}">
<meta name="twitter:image" content="{URL}/assets/img/og-hgs.jpg">
<link rel="icon" href="{pre}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{pre}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{pre}assets/css/styles.css">
<script>document.documentElement.className='js'+(matchMedia('(prefers-reduced-motion: reduce)').matches?'':' intro');</script>
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>

<header class="nav">
  <div class="wrap">
    <a class="nav-logo" href="#top" aria-label="HGS – Hardware Global Sourcing">
      <img class="on-dark" src="{pre}assets/img/logo-hgs-white.svg" alt="HGS – Hardware Global Sourcing" width="89" height="46">
      <img class="on-light" src="{pre}assets/img/logo-hgs.svg" alt="" width="89" height="46">
    </a>
    <nav class="nav-links" aria-label="{"Principal" if es else "Main"}"><div class="pill-group">{navlinks}</div></nav>
    <div class="nav-right">
      {lang_sw}
      <a class="btn btn-client" href="{CRM}">{LOCK}{t["client"]}</a>
      <a class="btn btn-primary" href="#book">{t["book"]}</a>
      <button class="burger" type="button" aria-expanded="false" aria-controls="mpanel" aria-label="{t["menu"]}">{BURGER}</button>
    </div>
  </div>
</header>
<div class="mpanel" id="mpanel" hidden>
  {navlinks}
  <a class="btn btn-client" href="{CRM}">{LOCK}{t["client"]}</a>
  <a class="btn btn-primary" href="#book">{t["book"]}</a>
</div>

<main id="main">
<section class="hero" id="top">
  <div class="hero-media" aria-hidden="true">
    <video autoplay muted loop playsinline preload="metadata" aria-hidden="true"
      poster="{pre}assets/img/hgs-hero-poster.jpg"
      data-src-large="{pre}assets/video/hgs-hero.mp4" data-src-small="{pre}assets/video/hgs-hero-movil.mp4"
      data-poster-small="{pre}assets/img/hgs-hero-poster-movil.jpg">
      <noscript></noscript>
    </video>
  </div>
  <div class="hero-veil"></div>
  <div class="wrap hero-inner">
    <div class="hero-bottom">
      <div>
        <h1><span class="line"><span>{t["h1"][0]}</span></span><span class="line"><span>{t["h1"][1]}</span></span></h1>
        <p class="sub">{t["sub"]}</p>
        <div class="ctas">
          <a class="btn btn-primary" href="#book">{t["book"]} {ARROW}</a>
          {f'<a class="btn btn-glass" href="#what" data-app-open>{PLAY} {APP[L]["hero"]}</a>' if variant == "C" else f'<a class="btn btn-glass" href="#what">{t["cta2"]}</a>'}
        </div>
      </div>
      <div class="stats-glass" role="list">{cards.replace('<div class="gcard">', '<div class="gcard" role="listitem">')}</div>
    </div>
  </div>
  <span class="scroll-cue" aria-hidden="true"></span>
</section>

<section class="section problem" aria-labelledby="prob-h">
  <div class="wrap">
    <div class="reveal"><p class="eyebrow">{t["prob_eb"]}</p><h2 id="prob-h">{t["prob_h"]}</h2></div>
    <p class="lead reveal">{t["prob_p"]}</p>
  </div>
</section>
{app_section_b(L, pre, t) if variant == "B" else ""}
<section class="section what" id="what" aria-labelledby="what-h">
  <div class="wrap">
    <div class="sec-head reveal"><p class="eyebrow">{t["what_eb"]}</p><h2 id="what-h">{t["what_h"]}</h2></div>
    <div class="grid-2">{blocks}{app_block_c(L, pre, t) if variant == "C" else ""}</div>
  </div>
</section>

<section class="section cats" id="cats" aria-labelledby="cats-h">
  <div class="wrap">
    <div class="sec-head reveal"><p class="eyebrow">{t["cats_eb"]}</p><h2 id="cats-h">{t["cats_h"]}</h2><p class="lead" style="margin-top:18px">{t["cats_p"]}</p></div>
    <ul class="cat-grid">{chips}</ul>
  </div>
</section>

<section class="figures" aria-label="{t["figs_label"]}">
  <div class="wrap fig-grid">{figs}</div>
</section>

<section class="section how" id="how" aria-labelledby="how-h">
  <div class="wrap">
    <div class="sec-head reveal"><p class="eyebrow">{t["how_eb"]}</p><h2 id="how-h">{t["how_h"]}</h2></div>
    <div class="steps"><span class="track" aria-hidden="true"><i></i></span><ol class="steps-list">{steps}</ol></div>
  </div>
</section>
{app_section_a(L, pre, t) if variant == "A" else ""}
<section class="section team" id="team" aria-labelledby="team-h">
  <div class="wrap">
    <div class="sec-head reveal"><p class="eyebrow">{t["team_eb"]}</p><h2 id="team-h">{t["team_h"]}</h2></div>
    <div class="team-wrap">
      <figure class="team-photo reveal"><img src="{pre}assets/img/equipo/patricio-phoebe.webp" alt="{t["team_photo_alt"]}" width="900" height="1200" loading="lazy" decoding="async"></figure>
      <div class="team-grid">{team}</div>
    </div>
  </div>
</section>

<section class="section contact" id="book" aria-labelledby="book-h" style="padding-top:0">
  <div class="wrap">
    <div class="panel reveal">
      <div><p class="eyebrow">{t["form_eb"]}</p><h2 id="book-h">{t["form_h"]}</h2><p class="lead" style="margin-top:18px">{t["form_p"]}</p></div>
      {form}
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap">
    <div class="top">
      <div style="display:grid;gap:22px"><img src="{pre}assets/img/logo-hgs-white.svg" alt="HGS – Hardware Global Sourcing" width="155" height="80"><p class="line">{t["foot_line"]}</p></div>
      <div class="meta">
        <p>{t["foot_loc"]}</p>
        <p><a href="mailto:{MAIL}">{MAIL}</a></p>
        <p><a class="foot-client" href="{CRM}">{LOCK}{t["client"]}</a></p>
        <p>{lang_sw}</p>
      </div>
    </div>
    <div class="bottom"><span>© 2026 HGS – Hardware Global Sourcing</span></div>
  </div>
</footer>
{app_dialog(L, pre) if variant == "C" else ""}{prop_bar(variant) if variant else ""}
<script src="{pre}assets/js/main.js" defer></script>
</body>
</html>
'''

for L in ("es", "en"):
    path = os.path.join(OUT, "index.html" if L == "es" else "en/index.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page(L))
for v in "ABC":
    d = os.path.join(OUT, "propuesta-video", v.lower())
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page("es", variant=v, pre_override="../../"))
with open(os.path.join(OUT, "robots.txt"), "w") as fh:
    fh.write(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
    fh.write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url><loc>{URL}/</loc><xhtml:link rel="alternate" hreflang="es" href="{URL}/"/><xhtml:link rel="alternate" hreflang="en" href="{URL}/en/"/></url>
  <url><loc>{URL}/en/</loc><xhtml:link rel="alternate" hreflang="es" href="{URL}/"/><xhtml:link rel="alternate" hreflang="en" href="{URL}/en/"/></url>
</urlset>
''')
print("ok")
