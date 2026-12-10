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
