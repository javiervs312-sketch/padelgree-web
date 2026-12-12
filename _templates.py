"""Shared monochrome editorial HTML chrome & SEO helpers for Padelgree."""

from html import escape
import json

LANGS = ("es", "en", "fr", "it", "de")
LANG_LABELS = {"es": "ES", "en": "EN", "fr": "FR", "it": "IT", "de": "DE"}
DEFAULT_HOME_ROUTES = {"es": "/", "en": "/en/", "fr": "/fr/", "it": "/it/", "de": "/de/"}

# Canonical 5-language route map shared across all Padelgree builders.
ROUTES_4: dict[str, dict[str, str]] = {
    "home": {"es": "/", "en": "/en/", "fr": "/fr/", "it": "/it/", "de": "/de/"},
    "sell": {"es": "/vender-club-padel/", "en": "/en/sell-padel-club/", "fr": "/fr/vendre-club-padel/", "it": "/it/vendere-club-padel/", "de": "/de/padel-club-verkaufen/"},
    "buy": {"es": "/comprar-club-padel/", "en": "/en/buy-padel-club/", "fr": "/fr/acheter-club-padel/", "it": "/it/comprare-club-padel/", "de": "/de/padel-club-kaufen/"},
    "warehouses": {"es": "/naves-para-padel/", "en": "/en/padel-warehouses/", "fr": "/fr/entrepots-padel/", "it": "/it/capannoni-padel/", "de": "/de/padel-hallen/"},
    "invest": {"es": "/invertir-en-padel/", "en": "/en/invest-in-padel/", "fr": "/fr/investir-dans-le-padel/", "it": "/it/investire-nel-padel/", "de": "/de/in-padel-investieren/"},
    "calc_val": {"es": "/calculadora-valoracion-club-padel/", "en": "/en/padel-club-valuation-calculator/", "fr": "/fr/calculateur-valorisation-club-padel/", "it": "/it/calcolatore-valutazione-club-padel/", "de": "/de/padel-club-bewertungsrechner/"},
    "calc_wh": {"es": "/calculadora-pistas-nave/", "en": "/en/padel-warehouse-court-calculator/", "fr": "/fr/calculateur-terrains-entrepot/", "it": "/it/calcolatore-campi-capannone/", "de": "/de/padel-hallen-plaetze-rechner/"},
    "franchises": {"es": "/franquicias-padel/", "en": "/en/padel-franchises/", "fr": "/fr/franchises-padel/", "it": "/it/franchising-padel/", "de": "/de/padel-franchises/"},
    "blog": {"es": "/blog/", "en": "/en/blog/", "fr": "/fr/blog/", "it": "/it/blog/", "de": "/de/blog/"},
    "art_val": {
        "es": "/blog/valoracion-clubes-padel-multiplos-ebitda/",
        "en": "/en/blog/padel-club-valuation-ebitda-multiples/",
        "fr": "/fr/blog/valorisation-club-padel-multiples-ebitda/",
        "it": "/it/blog/valutazione-club-padel-multipli-ebitda/",
        "de": "/de/blog/padel-club-bewertung-ebitda-multiples/",
    },
    "art_sell": {
        "es": "/blog/por-que-vender-club-padel-off-market-confidencial/",
        "en": "/en/blog/how-to-sell-a-padel-club-off-market/",
        "fr": "/fr/blog/vendre-club-padel-off-market-confidentiel/",
        "it": "/it/blog/vendere-club-padel-off-market-riservato/",
        "de": "/de/blog/padel-club-off-market-vertraulich-verkaufen/",
    },
    "art_wh": {
        "es": "/blog/requisitos-tecnicos-naves-industriales-padel/",
        "en": "/en/blog/padel-warehouse-requirements-ceiling-height-lease/",
        "fr": "/fr/blog/criteres-techniques-batiment-padel-hauteur/",
        "it": "/it/blog/requisiti-tecnici-capannoni-padel-altezza/",
        "de": "/de/blog/technische-anforderungen-padel-halle-hoehe/",
    },
    "art_unit": {
        "es": "/blog/unit-economics-inversion-club-padel-8-pistas/",
        "en": "/en/blog/cost-to-build-indoor-padel-club-unit-economics/",
        "fr": "/fr/blog/cout-construction-club-padel-indoor-rentabilite/",
        "it": "/it/blog/costo-costruzione-club-padel-indoor-unit-economics/",
        "de": "/de/blog/baukosten-indoor-padel-club-unit-economics/",
    },
    "art_dd": {
        "es": "/blog/due-diligence-compra-club-padel-checklist/",
        "en": "/en/blog/buy-padel-club-europe-uk-due-diligence/",
        "fr": "/fr/blog/due-diligence-achat-club-padel-checklist/",
        "it": "/it/blog/due-diligence-acquisto-club-padel-checklist/",
        "de": "/de/blog/due-diligence-padel-club-kauf-checkliste/",
    },
    "art_lease": {
        "es": "/blog/contrato-alquiler-nave-industrial-club-padel/",
        "en": "/en/blog/padel-warehouse-commercial-lease-clauses/",
        "fr": "/fr/blog/bail-commercial-entrepot-padel-clauses/",
        "it": "/it/blog/contratto-affitto-capannone-padel-clausole/",
        "de": "/de/blog/gewerbemietvertrag-padel-halle-klauseln/",
    },
    "art_roi": {
        "es": "/blog/inversion-pistas-padel-retorno-roi-payback/",
        "en": "/en/blog/padel-club-roi-payback-period-courts/",
        "fr": "/fr/blog/rentabilite-club-padel-roi-payback/",
        "it": "/it/blog/ritorno-investimento-padel-roi-payback/",
        "de": "/de/blog/padel-club-rendite-roi-amortisation/",
    },
    "art_build": {
        "es": "/blog/club-llave-en-mano-vs-comprar-club-en-marcha/",
        "en": "/en/blog/turnkey-padel-club-vs-acquiring-operating-club/",
        "fr": "/fr/blog/creer-club-padel-cle-en-main-vs-racheter/",
        "it": "/it/blog/aprire-club-padel-chiavi-in-mano-vs-comprare/",
        "de": "/de/blog/padel-club-neubau-vs-bestandskauf/",
    },
    "art_slb": {
        "es": "/blog/sale-and-leaseback-clubes-padel-nave-propiedad/",
        "en": "/en/blog/sale-and-leaseback-padel-club-real-estate/",
        "fr": "/fr/blog/sale-and-leaseback-club-padel-immobilier/",
        "it": "/it/blog/sale-and-leaseback-club-padel-immobili/",
        "de": "/de/blog/sale-and-leaseback-padel-club-immobilie/",
    },
    "art_prep": {
        "es": "/blog/preparar-club-padel-para-vender-subir-ebitda/",
        "en": "/en/blog/maximize-padel-club-valuation-before-selling/",
        "fr": "/fr/blog/optimiser-valorisation-club-padel-avant-cession/",
        "it": "/it/blog/massimizzare-valutazione-club-padel-prima-vendita/",
        "de": "/de/blog/padel-club-bewertung-vor-verkauf-steigern/",
    },
    "mkt_fr": {"en": "/en/markets/france/", "fr": "/fr/marches/france/", "it": "/it/mercati/francia/", "de": "/de/maerkte/frankreich/"},
    "mkt_it": {"en": "/en/markets/italy/", "fr": "/fr/marches/italie/", "it": "/it/mercati/italia/", "de": "/de/maerkte/italien/"},
    "mkt_de": {"en": "/en/markets/germany/", "fr": "/fr/marches/allemagne/", "it": "/it/mercati/germania/", "de": "/de/maerkte/deutschland/"},
    "mkt_no": {"en": "/en/markets/nordics/", "fr": "/fr/marches/nordiques/", "it": "/it/mercati/nordici/", "de": "/de/maerkte/skandinavien/"},
    "mkt_uk": {"en": "/en/markets/uk/", "fr": "/fr/marches/royaume-uni/", "it": "/it/mercati/regno-unito/", "de": "/de/maerkte/grossbritannien/"},
    "mkt_us": {"en": "/en/markets/usa/", "fr": "/fr/marches/usa/", "it": "/it/mercati/usa/", "de": "/de/maerkte/usa/"},
}


def route_hreflangs(key: str, site: str = "https://padelgree.com") -> dict[str, str | None]:
    r = ROUTES_4[key]
    return {f"hreflang_{lg}": (site + r[lg] if lg in r else None) for lg in LANGS}


def build_lang_nav(lang: str, alternates: dict[str, str] | None = None) -> str:
    merged = dict(DEFAULT_HOME_ROUTES)
    if alternates:
        for lg, href in alternates.items():
            if lg in merged and href:
                merged[lg] = href
    pills = "".join(
        f'<a href="{merged[lg]}" hreflang="{lg}" class="px-1.5 sm:px-2 py-0.5 sm:py-1 rounded-full text-[10px] sm:text-[11px] font-bold transition '
        + ("bg-slate-950 text-white" if lg == lang else "text-slate-600 hover:text-slate-950")
        + f'">{LANG_LABELS[lg]}</a>'
        for lg in LANGS
    )
    return f'<nav class="flex items-center gap-0.5 rounded-full border border-slate-300 p-0.5" aria-label="Language">{pills}</nav>'


def build_head(
    *,
    lang: str,
    title: str,
    description: str,
    canonical: str,
    keywords: str = "",
    og_type: str = "website",
    hreflang_es: str | None = None,
    hreflang_en: str | None = None,
    hreflang_fr: str | None = None,
    hreflang_it: str | None = None,
    hreflang_de: str | None = None,
    schema_graph: list[dict] | None = None,
) -> str:
    og_img = (
        "https://padelgree.com/assets/og/padelgree-es.png"
        if lang == "es"
        else "https://padelgree.com/assets/og/padelgree-en.png"
    )
    og_locale = {"es": "es_ES", "en": "en_US", "fr": "fr_FR", "it": "it_IT", "de": "de_DE"}.get(lang, "en_US")

    hreflang_tags = []
    if hreflang_es:
        hreflang_tags.append(f'  <link rel="alternate" hreflang="es" href="{hreflang_es}">')
    if hreflang_en:
        hreflang_tags.append(f'  <link rel="alternate" hreflang="en" href="{hreflang_en}">')
    if hreflang_fr:
        hreflang_tags.append(f'  <link rel="alternate" hreflang="fr" href="{hreflang_fr}">')
    if hreflang_it:
        hreflang_tags.append(f'  <link rel="alternate" hreflang="it" href="{hreflang_it}">')
    if hreflang_de:
        hreflang_tags.append(f'  <link rel="alternate" hreflang="de" href="{hreflang_de}">')
    xdef = hreflang_es or hreflang_en or canonical
    hreflang_tags.append(f'  <link rel="alternate" hreflang="x-default" href="{xdef}">')
    hreflang_block = "\n".join(hreflang_tags)

    kw_meta = f'\n  <meta name="keywords" content="{escape(keywords)}">' if keywords else ""

    schema_block = ""
    if schema_graph:
        payload = {"@context": "https://schema.org", "@graph": schema_graph}
        schema_block = (
            '\n  <script type="application/ld+json">\n'
            + json.dumps(payload, ensure_ascii=False, indent=2)
            + "\n  </script>"
        )

    return f"""<!DOCTYPE html>
<html lang="{lang}" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="author" content="Javier Villoria">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">{kw_meta}

  <link rel="icon" type="image/svg+xml" href="https://padelgree.com/favicon.svg">
  <link rel="apple-touch-icon" href="https://padelgree.com/favicon.svg">

  <link rel="canonical" href="{canonical}">
{hreflang_block}

  <link rel="alternate" type="text/markdown" href="https://padelgree.com/llms.txt" title="LLMs.txt">
  <link rel="alternate" type="text/markdown" href="https://padelgree.com/llms-full.txt" title="LLMs-Full.txt">

  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:site_name" content="Padelgree">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="{og_img}">{schema_block}

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/padelgree.min.css">
</head>"""


def build_header(lang: str, alt_url: str | None = None, alternates: dict[str, str] | None = None) -> str:
    if lang == "en":
        home = "/en/"
        blog_href = "/en/blog/"
        val_href = "/en/padel-club-valuation-calculator/"
        val_label = "Valuation"
        cta_label = "Contact"
    elif lang == "fr":
        home = "/fr/"
        blog_href = "/fr/blog/"
        val_href = "/fr/calculateur-valorisation-club-padel/"
        val_label = "Valorisation"
        cta_label = "Contacter"
    elif lang == "it":
        home = "/it/"
        blog_href = "/it/blog/"
        val_href = "/it/calcolatore-valutazione-club-padel/"
        val_label = "Valutazione"
        cta_label = "Contattare"
    elif lang == "de":
        home = "/de/"
        blog_href = "/de/blog/"
        val_href = "/de/padel-club-bewertungsrechner/"
        val_label = "Bewertung"
        cta_label = "Kontakt"
    else:
        home = "/"
        blog_href = "/blog/"
        val_href = "/calculadora-valoracion-club-padel/"
        val_label = "Valoración"
        cta_label = "Contactar"

    resolved_alts = dict(alternates) if alternates else dict(DEFAULT_HOME_ROUTES)
    if not alternates and alt_url:
        resolved_alts["es" if lang == "en" else "en"] = alt_url
    lang_nav = build_lang_nav(lang, resolved_alts)

    return f"""<body class="bg-white text-slate-900 font-sans font-medium antialiased selection:bg-slate-900 selection:text-white min-h-screen flex flex-col justify-between">
  <header class="fixed top-0 left-0 w-full z-50 bg-white/95 backdrop-blur-md border-b border-slate-200">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-14 sm:h-16 flex items-center justify-between gap-2">
      <a href="{home}" class="flex items-center">
        <span class="font-heading font-black text-lg sm:text-2xl tracking-wider text-slate-950">PADELGREE</span>
      </a>
      <div class="flex items-center gap-1.5 sm:gap-4">
        <a href="{blog_href}" class="hidden sm:inline-block text-xs font-heading font-bold text-slate-700 hover:text-slate-950 tracking-wider uppercase transition">Blog</a>
        <a href="{val_href}" class="hidden md:inline-block text-xs font-heading font-bold text-slate-700 hover:text-slate-950 tracking-wider uppercase transition">{val_label}</a>
        {lang_nav}
        <a href="https://wa.me/34680317486" target="_blank" rel="noopener" class="px-2.5 sm:px-3.5 py-1.5 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-heading font-bold text-[11px] sm:text-xs uppercase tracking-wider transition">{cta_label}</a>
      </div>
    </div>
  </header>
  <div class="h-14 sm:h-16 w-full" aria-hidden="true"></div>"""


def build_footer(lang: str) -> str:
    if lang == "en":
        links = (
            '<a href="/en/" class="hover:text-slate-950 transition">Home</a><span>·</span>'
            '<a href="/en/sell-padel-club/" class="hover:text-slate-950 transition">Sell Club</a><span>·</span>'
            '<a href="/en/buy-padel-club/" class="hover:text-slate-950 transition">Buy Club</a><span>·</span>'
            '<a href="/en/padel-warehouses/" class="hover:text-slate-950 transition">Warehouses</a><span>·</span>'
            '<a href="/en/padel-club-valuation-calculator/" class="hover:text-slate-950 transition font-bold text-slate-800">Valuation Tool</a><span>·</span>'
            '<a href="/en/padel-franchises/" class="hover:text-slate-950 transition">Franchises</a><span>·</span>'
            '<a href="/en/blog/" class="hover:text-slate-950 transition">Blog</a><span>·</span>'
            '<a href="/" class="hover:text-slate-950 transition">ES</a><span>·</span>'
            '<a href="/fr/" class="hover:text-slate-950 transition">FR</a><span>·</span>'
            '<a href="/it/" class="hover:text-slate-950 transition">IT</a><span>·</span>'
            '<a href="/de/" class="hover:text-slate-950 transition">DE</a>'
        )
    elif lang == "fr":
        links = (
            '<a href="/fr/" class="hover:text-slate-950 transition">Accueil</a><span>·</span>'
            '<a href="/fr/vendre-club-padel/" class="hover:text-slate-950 transition">Vendre Club</a><span>·</span>'
            '<a href="/fr/acheter-club-padel/" class="hover:text-slate-950 transition">Acheter Club</a><span>·</span>'
            '<a href="/fr/entrepots-padel/" class="hover:text-slate-950 transition">Bâtiments</a><span>·</span>'
            '<a href="/fr/calculateur-valorisation-club-padel/" class="hover:text-slate-950 transition font-bold text-slate-800">Calculateur</a><span>·</span>'
            '<a href="/fr/franchises-padel/" class="hover:text-slate-950 transition">Franchises</a><span>·</span>'
            '<a href="/fr/blog/" class="hover:text-slate-950 transition">Blog</a><span>·</span>'
            '<a href="/" class="hover:text-slate-950 transition">ES</a><span>·</span>'
            '<a href="/en/" class="hover:text-slate-950 transition">EN</a><span>·</span>'
            '<a href="/it/" class="hover:text-slate-950 transition">IT</a><span>·</span>'
            '<a href="/de/" class="hover:text-slate-950 transition">DE</a>'
        )
    elif lang == "it":
        links = (
            '<a href="/it/" class="hover:text-slate-950 transition">Home</a><span>·</span>'
            '<a href="/it/vendere-club-padel/" class="hover:text-slate-950 transition">Vendere Club</a><span>·</span>'
            '<a href="/it/comprare-club-padel/" class="hover:text-slate-950 transition">Comprare Club</a><span>·</span>'
            '<a href="/it/capannoni-padel/" class="hover:text-slate-950 transition">Capannoni</a><span>·</span>'
            '<a href="/it/calcolatore-valutazione-club-padel/" class="hover:text-slate-950 transition font-bold text-slate-800">Calcolatore</a><span>·</span>'
            '<a href="/it/franchising-padel/" class="hover:text-slate-950 transition">Franchising</a><span>·</span>'
            '<a href="/it/blog/" class="hover:text-slate-950 transition">Blog</a><span>·</span>'
            '<a href="/" class="hover:text-slate-950 transition">ES</a><span>·</span>'
            '<a href="/en/" class="hover:text-slate-950 transition">EN</a><span>·</span>'
            '<a href="/fr/" class="hover:text-slate-950 transition">FR</a><span>·</span>'
            '<a href="/de/" class="hover:text-slate-950 transition">DE</a>'
        )
    elif lang == "de":
        links = (
            '<a href="/de/" class="hover:text-slate-950 transition">Start</a><span>·</span>'
            '<a href="/de/padel-club-verkaufen/" class="hover:text-slate-950 transition">Club verkaufen</a><span>·</span>'
            '<a href="/de/padel-club-kaufen/" class="hover:text-slate-950 transition">Club kaufen</a><span>·</span>'
            '<a href="/de/padel-hallen/" class="hover:text-slate-950 transition">Hallen</a><span>·</span>'
            '<a href="/de/padel-club-bewertungsrechner/" class="hover:text-slate-950 transition font-bold text-slate-800">Bewertungsrechner</a><span>·</span>'
            '<a href="/de/padel-franchises/" class="hover:text-slate-950 transition">Franchises</a><span>·</span>'
            '<a href="/de/blog/" class="hover:text-slate-950 transition">Blog</a><span>·</span>'
            '<a href="/" class="hover:text-slate-950 transition">ES</a><span>·</span>'
            '<a href="/en/" class="hover:text-slate-950 transition">EN</a><span>·</span>'
            '<a href="/fr/" class="hover:text-slate-950 transition">FR</a><span>·</span>'
            '<a href="/it/" class="hover:text-slate-950 transition">IT</a>'
        )
    else:
        links = (
            '<a href="/" class="hover:text-slate-950 transition">Inicio</a><span>·</span>'
            '<a href="/vender-club-padel/" class="hover:text-slate-950 transition">Vender Club</a><span>·</span>'
            '<a href="/comprar-club-padel/" class="hover:text-slate-950 transition">Comprar Club</a><span>·</span>'
            '<a href="/naves-para-padel/" class="hover:text-slate-950 transition">Naves</a><span>·</span>'
            '<a href="/calculadora-valoracion-club-padel/" class="hover:text-slate-950 transition font-bold text-slate-800">Calculadora Valor</a><span>·</span>'
            '<a href="/franquicias-padel/" class="hover:text-slate-950 transition">Franquicias</a><span>·</span>'
            '<a href="/blog/" class="hover:text-slate-950 transition">Blog</a><span>·</span>'
            '<a href="/en/" class="hover:text-slate-950 transition">EN</a><span>·</span>'
            '<a href="/fr/" class="hover:text-slate-950 transition">FR</a><span>·</span>'
            '<a href="/it/" class="hover:text-slate-950 transition">IT</a><span>·</span>'
            '<a href="/de/" class="hover:text-slate-950 transition">DE</a>'
        )

    return f"""  <footer class="w-full border-t border-slate-200 bg-white py-8 mt-12">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
      <span class="font-heading font-bold text-slate-950">PADELGREE · The Confidential B2B Network for Padel Deals</span>
      <div class="flex flex-wrap items-center justify-center gap-x-2.5 gap-y-1">
        {links}
      </div>
    </div>
  </footer>
  <script src="https://unpkg.com/lucide@0.468.0/dist/umd/lucide.min.js" defer></script>
  <script>document.addEventListener('DOMContentLoaded', () => {{ if (window.lucide) lucide.createIcons(); }});</script>
</body>
</html>"""


def cta_box(lang: str, heading: str, body: str, wa_prefill: str) -> str:
    import urllib.parse
    wa_url = "https://wa.me/34680317486?text=" + urllib.parse.quote(wa_prefill)
    btn_txt = {
        "en": "Talk to Javier on WhatsApp",
        "fr": "Parler à Javier sur WhatsApp",
        "it": "Parla con Javier su WhatsApp",
        "de": "Mit Javier auf WhatsApp sprechen",
    }.get(lang, "Hablar con Javier por WhatsApp")
    return f"""    <div class="mt-12 bg-slate-50 border border-slate-300 rounded-2xl p-6 sm:p-8">
      <h3 class="font-heading font-black text-lg sm:text-xl text-slate-950 mb-2">{escape(heading)}</h3>
      <p class="text-xs sm:text-sm text-slate-600 mb-5 leading-relaxed font-normal">{escape(body)}</p>
      <div class="flex flex-col sm:flex-row gap-3">
        <a href="{wa_url}" target="_blank" rel="noopener" class="px-5 py-2.5 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-heading font-bold text-xs uppercase tracking-wider text-center transition">
          {btn_txt}
        </a>
        <a href="mailto:javier@padelgree.com" class="px-5 py-2.5 rounded-full border border-slate-300 hover:border-slate-950 text-slate-950 font-heading font-bold text-xs uppercase tracking-wider text-center transition">
          javier@padelgree.com
        </a>
      </div>
    </div>"""


def render_landing_home(lang: str, d: dict, site: str = "https://padelgree.com") -> str:
    """Renderiza la portada B2B (ES/EN layout) con las 4 tarjetas interactivas, ejemplos, flujo, FAQ y modal."""
    canon = f"{site}/{lang}/"
    hrefs = route_hreflangs("home", site)
    faq_schema = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in d["faqs"]
    ]
    graph = [
        {
            "@type": "WebSite",
            "@id": f"{canon}#website",
            "url": canon,
            "name": "Padelgree",
            "description": d["desc"],
            "inLanguage": lang,
        },
        {
            "@type": "FinancialService",
            "@id": f"{site}/#organization",
            "name": "Padelgree",
            "alternateName": "Padelgree B2B Network",
            "url": canon,
            "logo": f"{site}/favicon.svg",
            "priceRange": "Success Fee",
            "currenciesAccepted": "EUR, GBP, USD",
            "email": "javier@padelgree.com",
            "telephone": "+34680317486",
            "description": d["desc"],
        },
        {"@type": "FAQPage", "@id": f"{canon}#faq", "mainEntity": faq_schema},
        {
            "@type": "BreadcrumbList",
            "@id": f"{canon}#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": f"Padelgree {lang.upper()}", "item": canon}
            ],
        },
    ]

    head = build_head(
        lang=lang,
        title=d["title"],
        description=d["desc"],
        canonical=canon,
        keywords=d["keywords"],
        schema_graph=graph,
        **hrefs,
    )
    lang_nav = build_lang_nav(lang, ROUTES_4["home"])

    role_cards = []
    for idx, (role_key, tag, title, desc, cta) in enumerate(d["roles"], 1):
        num = f"{idx:02d}"
        role_cards.append(
            f"""        <button onclick="openModal('{role_key}')" class="group text-left bg-white border border-slate-300 hover:border-slate-950 rounded-2xl p-6 transition-all duration-200 flex flex-col justify-between cursor-pointer hover:shadow-lg hover:-translate-y-0.5 shadow-2xs">
          <div>
            <div class="flex items-center justify-between mb-3">
              <span class="font-heading font-black text-3xl text-slate-300 group-hover:text-slate-950 transition duration-200">{num}</span>
              <span class="text-[10px] font-mono font-bold tracking-widest text-slate-400 group-hover:text-slate-600 uppercase transition">{escape(tag)}</span>
            </div>
            <h2 class="font-heading font-black text-lg sm:text-xl text-slate-950 leading-snug mb-2">
              {escape(title)}
            </h2>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed font-normal">
              {escape(desc)}
            </p>
          </div>
          <div class="w-full mt-5 pt-3.5 border-t border-slate-100 flex items-center justify-between">
            <span class="font-heading font-bold text-xs uppercase tracking-wider text-slate-950 group-hover:underline">
              {escape(cta)}
            </span>
            <span class="w-8 h-8 rounded-full bg-slate-950 text-white flex items-center justify-center group-hover:scale-105 transition duration-200">
              <i data-lucide="arrow-up-right" class="w-4 h-4"></i>
            </span>
          </div>
        </button>"""
        )
    roles_html = "\n\n".join(role_cards)

    examples_html = "\n\n".join(
        f"""          <div onclick="openModalWithRef('{escape(ref_title, quote=True)}', '{escape(ref_type, quote=True)}')" class="bg-white border border-slate-200 hover:border-slate-900 rounded-xl p-5 transition cursor-pointer flex flex-col justify-between group shadow-2xs">
            <div class="space-y-1.5">
              <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">{escape(meta)}</span>
              <h3 class="font-heading font-bold text-base text-slate-950">{escape(title)}</h3>
              <p class="text-xs text-slate-600">{escape(desc)}</p>
            </div>
            <span class="mt-4 text-xs font-bold text-slate-950 group-hover:underline flex items-center gap-1">{escape(cta)} →</span>
          </div>"""
        for ref_title, ref_type, meta, title, desc, cta in d["examples"]
    )

    steps_html = "\n".join(
        f"""          <div class="bg-white p-5 rounded-xl border border-slate-200">
            <span class="font-heading font-black text-slate-950 text-sm block mb-1">{escape(title)}</span>
            {escape(desc)}
          </div>"""
        for title, desc in d["steps"]
    )

    faqs_html = "\n".join(
        f"""          <div class="bg-white p-5 rounded-xl border border-slate-200">
            <h3 class="font-heading font-bold text-slate-950 text-sm mb-1.5">{escape(q)}</h3>
            <p class="text-slate-600 leading-relaxed">{escape(a)}</p>
          </div>"""
        for q, a in d["faqs"]
    )

    sol_items = "".join(
        f'<li><a href="{ROUTES_4[key][lang]}" class="hover:text-slate-950 transition">{escape(lbl)}</a></li>'
        for key, lbl in d["footer_solutions"]
        if key not in ("calc_val", "calc_wh")
    )
    tool_items = "".join(
        f'<li><a href="{ROUTES_4[key][lang]}" class="hover:text-slate-950 font-semibold text-slate-800 transition">{escape(lbl)}</a></li>'
        for key, lbl in d["footer_solutions"]
        if key in ("calc_val", "calc_wh")
    ) + f'<li><a href="{ROUTES_4["blog"][lang]}" class="hover:text-slate-950 transition">Blog M&amp;A</a></li>' + '<li><a href="/llm-knowledge.html" class="hover:text-slate-950 transition">Knowledge Hub</a></li>'

    mkt_items = "".join(
        f'<li><a href="{ROUTES_4[key][lang]}" class="hover:text-slate-950 transition">{escape(lbl)}</a></li>'
        for key, lbl in d["footer_research"]
        if key.startswith("mkt_")
    )
    guide_items = "".join(
        f'<li><a href="{ROUTES_4[key][lang]}" class="hover:text-slate-950 transition">{escape(lbl)}</a></li>'
        for key, lbl in d["footer_research"]
        if key.startswith("art_")
    )

    other_langs = [
        ("es", "ES", "/"),
        ("en", "EN", "/en/"),
        ("fr", "FR", "/fr/"),
        ("it", "IT", "/it/"),
        ("de", "DE", "/de/"),
    ]
    lang_links = "".join(
        f'<a href="{href}" class="px-2 py-0.5 rounded-full text-[11px] font-bold transition '
        + ("bg-slate-950 text-white" if lg == lang else "text-slate-500 hover:text-slate-950")
        + f'">{lbl}</a>'
        for lg, lbl, href in other_langs
    )

    role_options = "\n".join(
        f'            <option value="{val}">{escape(lbl)}</option>'
        for val, lbl in d["modal_roles"]
    )

    wa_prefix = d["wa_prefix"]
    wa_lbl_profile = d["wa_labels"]["profile"]
    wa_lbl_name = d["wa_labels"]["name"]
    wa_lbl_contact = d["wa_labels"]["contact"]
    wa_lbl_loc = d["wa_labels"]["location"]
    wa_lbl_det = d["wa_labels"]["details"]
    ref_prefix = d["ref_prefix"]

    return f"""{head}

<body class="bg-white text-slate-900 font-sans font-medium antialiased selection:bg-slate-900 selection:text-white min-h-screen flex flex-col justify-between">

  <!-- COMPACT STICKY HEADER -->
  <header class="fixed top-0 left-0 w-full z-50 bg-white/95 backdrop-blur-md border-b border-slate-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 h-14 sm:h-16 flex items-center justify-between">
      <a href="/{lang}/" class="flex items-center">
        <span class="font-heading font-black text-xl sm:text-2xl tracking-wider text-slate-950">PADELGREE</span>
      </a>

      <div class="flex items-center gap-1.5 sm:gap-4">
        <a href="{ROUTES_4['blog'][lang]}" class="hidden sm:inline-block text-xs font-heading font-bold text-slate-700 hover:text-slate-950 tracking-wider uppercase transition">Blog</a>
        <a href="{ROUTES_4['franchises'][lang]}" class="hidden sm:inline-block text-xs font-heading font-bold text-slate-700 hover:text-slate-950 tracking-wider uppercase transition">{escape(d['nav_franchises'])}</a>
        <a href="{ROUTES_4['calc_val'][lang]}" class="hidden md:inline-block text-xs font-heading font-bold text-slate-700 hover:text-slate-950 tracking-wider uppercase transition">{escape(d['nav_val'])}</a>
        {lang_nav}
        <button onclick="openModal('general')" class="px-2.5 sm:px-4 py-1.5 sm:py-2 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-heading font-bold text-[11px] sm:text-xs uppercase tracking-wider transition cursor-pointer">
          {escape(d['nav_contact'])}
        </button>
      </div>
    </div>
  </header>

  <div class="h-14 sm:h-16 w-full" aria-hidden="true"></div>

  <!-- HERO: CLEAN TITLE + 4 BALANCED ACTION BUTTONS -->
  <main class="w-full min-h-[calc(100vh-3.5rem)] sm:min-h-[calc(100vh-4rem)] flex flex-col justify-start items-center px-4 sm:px-6 lg:px-8 pt-8 sm:pt-12 pb-12 sm:pb-16 mx-auto">
    <div class="max-w-6xl w-full mx-auto flex flex-col items-center">
      <div class="w-full text-center mb-6 sm:mb-8">
        <h1 class="font-heading font-black text-2xl sm:text-3xl md:text-4xl text-slate-950 tracking-tight leading-tight max-w-3xl mx-auto">
          {escape(d['h1'])}
        </h1>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-5 w-full">
{roles_html}
      </div>
    </div>
  </main>

  <!-- BELOW THE FOLD: DEAL EXAMPLES, WORKFLOW, FAQ & TOOLS -->
  <section class="w-full bg-slate-50/70 border-t border-slate-200 py-12 sm:py-16">
    <div class="max-w-7xl mx-auto px-4 sm:px-6">
      <div class="mb-14">
        <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-1">
          {escape(d['examples_h'])}
        </h2>
        <p class="text-xs text-slate-500 mb-6">
          {escape(d['examples_sub'])}
        </p>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
{examples_html}
        </div>
      </div>

      <div class="mb-14 pt-10 border-t border-slate-200">
        <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-6">
          {escape(d['steps_h'])}
        </h2>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 text-xs text-slate-600 leading-relaxed">
{steps_html}
        </div>
      </div>

      <div class="pt-10 border-t border-slate-200">
        <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-6">
          {escape(d['faqs_h'])}
        </h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
{faqs_html}
        </div>
      </div>
    </div>
  </section>

  <!-- FOOTER -->
  <footer class="w-full border-t border-slate-200 bg-white pt-12 pb-8">
    <div class="max-w-7xl mx-auto px-4 sm:px-6">
      <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-8 pb-10 border-b border-slate-100">
        <div class="col-span-2 sm:col-span-3 lg:col-span-1 space-y-3">
          <span class="font-heading font-black text-slate-950 text-base tracking-wider block">PADELGREE</span>
          <p class="text-xs text-slate-500 leading-relaxed max-w-xs">{escape(d['footer_tagline'])}</p>
          <div class="pt-1 space-y-1.5 text-xs font-semibold text-slate-800">
            <a href="https://wa.me/34680317486" target="_blank" rel="noopener" class="block hover:text-slate-950 hover:underline transition">WhatsApp: +34 680 31 74 86</a>
            <a href="mailto:javier@padelgree.com" class="block hover:text-slate-950 hover:underline transition">javier@padelgree.com</a>
          </div>
        </div>

        <div>
          <h4 class="font-heading font-bold text-[11px] uppercase tracking-wider text-slate-950 mb-3">{escape(d['footer_solutions_label'].rstrip(' :'))}</h4>
          <ul class="space-y-2 text-xs text-slate-600">{sol_items}</ul>
        </div>

        <div>
          <h4 class="font-heading font-bold text-[11px] uppercase tracking-wider text-slate-950 mb-3">{escape({'fr': 'Outils & Hub', 'it': 'Strumenti & Hub', 'de': 'Rechner & Hub'}.get(lang, 'Tools & Hub'))}</h4>
          <ul class="space-y-2 text-xs text-slate-600">{tool_items}</ul>
        </div>

        <div>
          <h4 class="font-heading font-bold text-[11px] uppercase tracking-wider text-slate-950 mb-3">{escape({'fr': 'Marchés', 'it': 'Mercati', 'de': 'Märkte'}.get(lang, 'Markets'))}</h4>
          <ul class="space-y-2 text-xs text-slate-600">{mkt_items}</ul>
        </div>

        <div>
          <h4 class="font-heading font-bold text-[11px] uppercase tracking-wider text-slate-950 mb-3">{escape(d['footer_research_label'].rstrip(' :'))}</h4>
          <ul class="space-y-2 text-xs text-slate-600">{guide_items}</ul>
        </div>
      </div>

      <div class="pt-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-[11px] text-slate-400">
        <div class="flex items-center gap-1">{lang_links}</div>
        <div class="flex items-center gap-4 font-mono font-bold text-slate-500">
          <a href="https://padelgree.com/llms.txt" class="hover:text-slate-950 transition">llms.txt</a>
          <a href="https://padelgree.com/llms-full.txt" class="hover:text-slate-950 transition">llms-full.txt</a>
          <a href="https://padelgree.com/sitemap.xml" class="hover:text-slate-950 transition">sitemap.xml</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- PRIVATE CONTACT MODAL -->
  <div id="modal-form" class="fixed inset-0 z-50 bg-slate-950/40 backdrop-blur-xs hidden flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-md w-full p-6 shadow-xl border border-slate-200 relative">
      <button onclick="closeModal()" class="absolute top-4 right-4 text-slate-400 hover:text-slate-900 p-1 cursor-pointer">
        <i data-lucide="x" class="w-5 h-5"></i>
      </button>

      <h3 class="font-heading font-black text-lg text-slate-950 mb-1" id="modal-title">
        {escape(d['modal_title'])}
      </h3>
      <p class="text-xs text-slate-500 mb-4">
        {escape(d['modal_sub'])}
      </p>

      <form onsubmit="submitForm(event)" class="space-y-3">
        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">{escape(d['modal_role_label'])}</label>
          <select id="f-role" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900 focus:outline-none focus:border-slate-900">
{role_options}
          </select>
        </div>

        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">{escape(d['modal_name_label'])}</label>
          <input type="text" id="f-name" required placeholder="{escape(d['modal_name_ph'], quote=True)}" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900 focus:outline-none focus:border-slate-900">
        </div>

        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">{escape(d['modal_contact_label'])}</label>
          <input type="text" id="f-contact" required placeholder="{escape(d['modal_contact_ph'], quote=True)}" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900 focus:outline-none focus:border-slate-900">
        </div>

        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">{escape(d['modal_loc_label'])}</label>
          <input type="text" id="f-location" required placeholder="{escape(d['modal_loc_ph'], quote=True)}" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900 focus:outline-none focus:border-slate-900">
        </div>

        <div>
          <label class="block text-xs font-bold text-slate-700 mb-1">{escape(d['modal_det_label'])}</label>
          <textarea id="f-details" rows="2" placeholder="{escape(d['modal_det_ph'], quote=True)}" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-xs text-slate-900 focus:outline-none focus:border-slate-900"></textarea>
        </div>

        <button type="submit" class="w-full py-2.5 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-heading font-bold text-xs uppercase tracking-wider transition cursor-pointer mt-2">
          {escape(d['modal_submit'])}
        </button>
      </form>
    </div>
  </div>

  <script src="https://unpkg.com/lucide@0.468.0/dist/umd/lucide.min.js" defer></script>
  <script>
    document.addEventListener('DOMContentLoaded', () => {{
      if (window.lucide) lucide.createIcons();
    }});
    function openModal(roleKey) {{
      document.getElementById('modal-form').classList.remove('hidden');
      if (roleKey && roleKey !== 'general') {{
        const select = document.getElementById('f-role');
        if (select) select.value = roleKey;
      }}
    }}
    function closeModal() {{
      document.getElementById('modal-form').classList.add('hidden');
    }}
    function openModalWithRef(title, type) {{
      openModal('otro');
      const details = document.getElementById('f-details');
      if (details) details.value = `{ref_prefix}: ${{title}} (${{type}}). `;
    }}
    function submitForm(e) {{
      e.preventDefault();
      const role = document.getElementById('f-role').value;
      const name = document.getElementById('f-name').value;
      const contact = document.getElementById('f-contact').value;
      const location = document.getElementById('f-location').value;
      const details = document.getElementById('f-details').value;
      const text = `{wa_prefix}%0A` +
                   `• {wa_lbl_profile}: ${{role}}%0A` +
                   `• {wa_lbl_name}: ${{name}}%0A` +
                   `• {wa_lbl_contact}: ${{contact}}%0A` +
                   `• {wa_lbl_loc}: ${{location}}%0A` +
                   `• {wa_lbl_det}: ${{details}}`;
      window.open(`https://wa.me/34680317486?text=${{text}}`, '_blank');
      closeModal();
    }}
  </script>
</body>
</html>"""
