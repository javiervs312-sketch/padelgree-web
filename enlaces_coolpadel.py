# -*- coding: utf-8 -*-
"""Enlaces de Padelgree a CoolPadel Studios (26/12/2026).

Pocos y con sentido, no en las ~960 páginas: las 5 portadas (pie), las 5 fichas de Javier y los
artículos de costes y rentabilidad. Idempotente. Se ejecuta el último, después de cualquier
generador: python enlaces_coolpadel.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CP = "https://coolpadelstudios.com"
A = 'class="font-semibold underline"'

PIE = {
    "": ("También de Javier:", "CoolPadel Studios", "cámaras y llaveros para clubes de pádel", f"{CP}/"),
    "en/": ("Also by Javier:", "CoolPadel Studios", "padel court cameras and club keychains", f"{CP}/en/"),
    "fr/": ("Aussi par Javier :", "CoolPadel Studios", "caméras et porte-clés pour clubs de padel", f"{CP}/fr/"),
    "it/": ("Sempre di Javier:", "CoolPadel Studios", "telecamere e portachiavi per club di padel", f"{CP}/it/"),
    "de/": ("Ebenfalls von Javier:", "CoolPadel Studios", "Kameras für Padel-Courts", f"{CP}/de/camaras/"),
}

FICHA = {
    "": f'También dirijo <a href="{CP}/" {A}>CoolPadel Studios</a>: distribuyo las <a href="{CP}/camaras/" {A}>cámaras de pádel Save my Play</a> y hago <a href="{CP}/llaveros-padel-personalizados/" {A}>llaveros personalizados</a> para clubes y torneos.',
    "en/": f'I also run <a href="{CP}/en/" {A}>CoolPadel Studios</a>: I distribute <a href="{CP}/en/camaras/" {A}>Save my Play padel cameras</a> and make <a href="{CP}/en/llaveros-padel-personalizados/" {A}>custom keychains</a> for clubs and tournaments.',
    "fr/": f'Je dirige aussi <a href="{CP}/fr/" {A}>CoolPadel Studios</a> : je distribue les <a href="{CP}/fr/camaras/" {A}>caméras de padel Save my Play</a> et je fabrique des <a href="{CP}/fr/llaveros-padel-personalizados/" {A}>porte-clés personnalisés</a> pour clubs et tournois.',
    "it/": f'Dirigo anche <a href="{CP}/it/" {A}>CoolPadel Studios</a>: distribuisco le <a href="{CP}/it/camaras/" {A}>telecamere da padel Save my Play</a> e realizzo <a href="{CP}/it/llaveros-padel-personalizados/" {A}>portachiavi personalizzati</a> per club e tornei.',
    "de/": f'Außerdem leite ich CoolPadel Studios und vertreibe die <a href="{CP}/de/camaras/" {A}>Padel-Kameras von Save my Play</a> für Clubs.',
}

# Párrafo delante del último H2 (calculadoras y guías relacionadas)
PARRAFOS = {
    "blog/cuanto-cuesta-construir-una-pista-de-padel": f'¿Quieres ver el presupuesto con tus números? La <a href="{CP}/herramientas/calculadora-coste-pistas-padel/" {A}>calculadora de coste de pistas de pádel</a> de CoolPadel suma estructura, solera, césped y focos, y calcula en cuántos meses se amortiza.',
    "en/blog/cost-to-build-indoor-padel-club-unit-economics": f'To test your own numbers, the CoolPadel <a href="{CP}/en/herramientas/calculadora-coste-pistas-padel/" {A}>padel court cost calculator</a> adds up structure, slab, turf and lighting. Budget <a href="{CP}/en/camaras/" {A}>court cameras</a> separately: €180 per court plus a monthly fee.',
    "fr/blog/cout-construction-club-padel-indoor-rentabilite": f'Pour tester vos chiffres, le <a href="{CP}/fr/herramientas/calculadora-coste-pistas-padel/" {A}>calculateur de coût de terrain de padel</a> de CoolPadel additionne structure, dalle, gazon et éclairage. Prévoyez à part les <a href="{CP}/fr/camaras/" {A}>caméras de terrain</a> : 180 € par terrain plus un abonnement mensuel.',
    "it/blog/costo-costruzione-club-padel-indoor-unit-economics": f'Per provare i tuoi numeri, il <a href="{CP}/it/herramientas/calculadora-coste-pistas-padel/" {A}>calcolatore del costo di un campo da padel</a> di CoolPadel somma struttura, soletta, erba e fari. Metti in conto a parte le <a href="{CP}/it/camaras/" {A}>telecamere da campo</a>: 180 € a campo più un canone mensile.',
    "de/blog/baukosten-indoor-padel-club-unit-economics": f'Planen Sie <a href="{CP}/de/camaras/" {A}>Kameras für die Courts</a> separat ein: 180 € pro Court plus Monatsgebühr.',
}

CAMBIOS = {
    "blog/cuanto-gana-un-club-de-padel-facturacion-rentabilidad": [
        ("y cámaras de streaming reducen", f'y <a href="{CP}/camaras/" {A}>cámaras en pista</a> reducen'),
        ("(pelotas, overgrips, protectores y calzado)", f'(pelotas, overgrips, protectores, calzado y <a href="{CP}/llaveros-padel-personalizados/" {A}>llaveros con el logo del club</a>)'),
    ],
}


# Precios reales de contratos públicos (España, 2025-2026, sin IVA), revisados uno a uno por CoolPadel.
# ruta: [(texto delante del cual va el párrafo, párrafo)]
_G = "blog/cuanto-cuesta-montar-pista-padel-presupuesto-rentabilidad/#precios-reales-contratos-publicos"
_R = "blog/mantenimiento-pistas-padel-cesped-cristales-costes/#precios-reales-reparaciones"
CONTRATOS = {
    "blog/cuanto-cuesta-construir-una-pista-de-padel": [
        ("2. Desglose Componente", f'¿Y qué se paga de verdad? CoolPadel ha revisado uno a uno <a href="{CP}/{_G}" {A}>106 contratos públicos de 2025 y 2026</a>: la mitad de las pistas nuevas al aire libre costó 48.700 € o menos, sin IVA. Cubrir una pista que ya existe tuvo una mediana de 54.500 €.'),
        ("Calculadoras y Guías", f'Para comparar: en 58 contratos públicos, cambiar el césped de una pista tuvo una mediana de 5.300 € sin IVA, y reponer un cristal, 1.280 €. Están en los <a href="{CP}/{_R}" {A}>precios reales de reparación de pistas</a>.'),
    ],
    "blog/cuanto-cuesta-montar-un-club-de-padel-indoor": [
        ("B. Obra Civil y Solera", f'Como referencia de obra completa, una pista nueva con su cubierta tuvo una mediana de 98.400 € sin IVA en <a href="{CP}/{_G}" {A}>19 contratos públicos en España</a>. En una nave alquilada te ahorras la cubierta.'),
    ],
    "en/blog/cost-to-build-indoor-padel-club-unit-economics": [
        ("Operating Profitability", f'As a reality check, in <a href="{CP}/en/{_G}" {A}>19 public contracts in Spain (2025–2026)</a> a new court with its own roof cost a median of €98,400 before VAT. A leased shell saves you the roof.'),
    ],
    "fr/blog/cout-construction-club-padel-indoor-rentabilite": [
        ("Multiples de valorisation, baux", f'Point de comparaison : dans <a href="{CP}/fr/{_G}" {A}>19 marchés publics en Espagne (2025–2026)</a>, un terrain neuf avec sa couverture a coûté 98 400 € HT en médiane. Un bâtiment loué vous évite la couverture.'),
    ],
    "it/blog/costo-costruzione-club-padel-indoor-unit-economics": [
        ("Multipli di valutazione, contratti", f'Un confronto utile: in <a href="{CP}/it/{_G}" {A}>19 contratti pubblici in Spagna (2025–2026)</a> un campo nuovo con la sua copertura è costato 98.400 € di mediana, IVA esclusa. Con un capannone in affitto la copertura non la paghi.'),
    ],
    "de/blog/baukosten-indoor-padel-club-unit-economics": [
        ("Bewertungsmultiples, Mietvertr", f'Zum Vergleich: In <a href="{CP}/de/{_G}" {A}>19 öffentlichen Aufträgen in Spanien (2025–2026)</a> kostete ein neuer Platz mit eigener Überdachung im Median 98.400 € netto. In einer gemieteten Halle entfällt die Überdachung.'),
    ],
}


def _guardar(p, antes, ahora):
    if ahora == antes:
        return 0
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ahora)
    return 1


def main():
    n = 0
    for lang, (pre, marca, texto, url) in PIE.items():
        p = ROOT / lang / "index.html"
        c = p.read_text(encoding="utf-8")
        i = c.index("<footer")
        if "coolpadelstudios.com" not in c[i:]:
            linea = f'\n          <p class="text-xs text-slate-500 leading-relaxed max-w-xs" data-enlace="coolpadel">{pre} <a href="{url}" class="font-semibold text-slate-800 hover:text-slate-950 hover:underline transition">{marca}</a>, {texto}.</p>'
            # Debajo de WhatsApp y correo, dentro de la primera columna
            m = re.search(r'javier@padelgree\.com</a>\s*</div>', c[i:])
            n += _guardar(p, c, c[: i + m.end()] + linea + c[i + m.end():])

        p = ROOT / lang / "javier-villoria" / "index.html"
        c = p.read_text(encoding="utf-8")
        if "coolpadelstudios.com" not in c:
            ancla = '<div class="flex flex-wrap gap-4">'
            assert c.count(ancla) == 1, p
            nuevo = c.replace(ancla, f'<p class="text-slate-600 mb-8">{FICHA[lang]}</p>\n    {ancla}')
            nuevo = nuevo.replace('"sameAs": [', f'"sameAs": ["{CP}/", ', 1)
            n += _guardar(p, c, nuevo)

    for ruta, html in PARRAFOS.items():
        p = ROOT / ruta / "index.html"
        c = p.read_text(encoding="utf-8")
        if "coolpadelstudios.com" in c:
            continue
        i = c.rindex("<h2")
        n += _guardar(p, c, c[:i] + f'<p class="text-sm text-slate-600 leading-relaxed mb-6">{html}</p>\n\n      ' + c[i:])

    for ruta, pares in CAMBIOS.items():
        p = ROOT / ruta / "index.html"
        c = nuevo = p.read_text(encoding="utf-8")
        for viejo, puesto in pares:
            if viejo not in c and puesto not in c:
                print(f"[AVISO] no está en {ruta}: {viejo}")
            nuevo = nuevo.replace(viejo, puesto)
        n += _guardar(p, c, nuevo)

    for ruta, pares in CONTRATOS.items():
        p = ROOT / ruta / "index.html"
        c = nuevo = p.read_text(encoding="utf-8")
        for titulo, html in pares:
            if html in nuevo:
                continue
            m = re.search(r"<h[23][^>]*>\s*" + re.escape(titulo), nuevo)
            assert m, (ruta, titulo)
            cl = ' class="text-sm text-slate-600 leading-relaxed mb-6"' if ruta[:3] in ("fr/", "it/", "de/") else ""
            nuevo = nuevo[: m.start()] + f"<p{cl}>{html}</p>\n\n      " + nuevo[m.start():]
        n += _guardar(p, c, nuevo)

    p = ROOT / "llms.txt"
    c = p.read_text(encoding="utf-8")
    if "Sister site" not in c:
        linea = f"- **Sister site (same founder)**: [CoolPadel Studios]({CP}/), Save my Play padel court cameras and custom keychains for clubs.\n"
        n += _guardar(p, c, c.replace("- **Headquarters**", linea + "- **Headquarters**", 1))
    print(f"[OK] Enlaces a CoolPadel: {n} archivos cambiados")


if __name__ == "__main__":
    main()
