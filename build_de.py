#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador determinista (cero tokens IA) de las páginas DE de Padelgree:
- Home: /de/
- 4 Money Pages (Verkaufen, Kaufen, Hallen, Investieren)
- 2 Calculadoras interactivas (Bewertungsrechner EBITDA y Hallen-Plätze-Rechner)
- Blog Hub + 5 artículos M&A/Real Estate
- 6 Market Hubs

Cortafuegos: cero menciones a cámaras, llaveros ni Save my Play.
"""
from __future__ import annotations

from html import escape
from pathlib import Path
import sys
import urllib.parse

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from _templates import ROUTES_4, build_head, build_header, build_footer, cta_box, render_landing_home, route_hreflangs  # noqa: E402

SITE = "https://padelgree.com"
LANG = "de"


def write_page(rel: str, html: str) -> None:
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def hrefs(key: str) -> dict:
    return route_hreflangs(key, SITE)


# ── 1. HOME PAGE (/de/) ──────────────────────────────────────────────────────
HOME_DE = {
    "title": "Padelgree | Padel-Clubs Off-Market Kaufen & Verkaufen",
    "desc": "Vertrauliches B2B-Netzwerk für Padel-Deals: diskreter Verkauf und Kauf von Padel-Clubs, Gewerbehallen ab 8,5 m Höhe und Kapital in Deutschland & Europa.",
    "keywords": "padel club verkaufen, padel club kaufen, padel halle mieten, in padel investieren, padel club bewertung EBITDA, M&A padel Deutschland",
    "nav_franchises": "Franchises",
    "nav_val": "Bewertung",
    "nav_contact": "Kontakt",
    "h1": "Das Vertrauliche B2B-Netzwerk für Padel-Transaktionen",
    "roles": [
        ("cadena", "EXPANSION", "Ich bin eine Kette oder ein Betreiber", "Ich suche bestehende Padel-Clubs zur Übernahme oder geeignete Hallen für neue Standorte.", "Suche angeben"),
        ("dueno", "VERKAUF / PARTNER", "Ich bin Club-Eigentümer", "Ich erwäge den Verkauf meines Clubs, einen Kapitalpartner oder den Anschluss an eine Kette.", "Privat sprechen"),
        ("inmueble", "HALLEN & FLÄCHEN", "Ich bin Immobilieneigentümer", "Ich habe eine Gewerbehalle oder ein Grundstück und suche einen solventen Padel-Betreiber.", "Fläche anbieten"),
        ("inversor", "KAPITAL", "Ich bin Investor", "Ich verfüge über Kapital für schlüsselfertige Padel-Projekte oder etablierte Franchises.", "Investment definieren"),
    ],
    "examples_h": "Beispielhafte Transaktionen",
    "examples_sub": "Repräsentative Mandate und Assets, die diskret off-market betreut werden.",
    "examples": [
        ("7-Court Indoor-Club (Madrid)", "M&A Exit", "Madrid · 100 % Verkauf", "7-Court Indoor Padel-Club", "Laufender Betrieb mit 10 m lichter Höhe, Gastro-Lounge und Parkplätzen. Altersnachfolge.", "Ähnlichen Club suchen"),
        ("3.600 m² Halle (Großraum London)", "Gewerbemietvertrag", "Surrey (UK) · Gewerbemiete", "3.600 m² stützenfreie Halle", "10,5 m lichte Höhe, ohne Stützen. Eigentümer sucht bonitätsstarken Padel-Betreiber (15 Jahre).", "Ähnliche Halle anbieten"),
        ("5-Court Club (Mailand)", "Eigenkapitalpartner", "Mailand · Kapitalpartner", "5-Court Indoor-Club", ">75 % Auslastung. Gesucht wird ein Kapitalpartner oder Co-Branding für 3 weitere Indoor-Courts.", "Ähnliches Investment suchen"),
    ],
    "steps_h": "So funktioniert es",
    "steps": [
        ("1. Konkretes Such- oder Objektprofil", "Sie nennen uns Ihre Übernahmekriterien, Club-Kennzahlen oder Hallendaten. Keine öffentliche Nennung von Namen oder Adressen."),
        ("2. Vertrauliche Vorprüfung & Matching", "Wir prüfen technische Machbarkeit, Eigentumsverhältnisse, Restlaufzeit des Mietvertrags und Kapitalnachweis vorab."),
        ("3. Vorstellung mit beidseitiger Freigabe", "Identitäten werden erst offengelegt, wenn beide Seiten den anonymisierten Teaser unter NDA ausdrücklich freigeben."),
    ],
    "faqs_h": "Häufige Fragen zur Padel-Vermittlung",
    "faqs": [
        ("Warum vertraulich und off-market agieren?", "Ein öffentliches Verkaufsinserat führt zu Abwanderung von Spielern, Unruhe im Trainerteam und Preisabschlägen. Bei Padelgree werden Objekte ausschließlich per anonymem Teaser an geprüfte Käufer unter NDA vorgestellt."),
        ("Welche technischen Maße braucht eine Padel-Halle?", "Mindestens 8,5 m bis 11,0 m lichte Höhe, stützenfreie Felder (11x21 m Raster pro Court), 1.800 bis 4.500+ m² Fläche, belastbare Bodenplatte und passende Sport-/Gewerbegenehmigung."),
        ("Wie wird ein laufender Padel-Club bewertet?", "In Westeuropa liegt der M&A-Richtwert meist bei 3,5x bis 5,5x des bereinigten EBITDA, stark beeinflusst durch die Restlaufzeit des Mietvertrags (ideal 8–15+ Jahre), Auslastung und Zustand der Courts."),
        ("Wie erreiche ich Javier Villoria direkt?", "Direkt per WhatsApp unter +34 680 31 74 86 oder per E-Mail an javier@padelgree.com. Jede Anfrage wird persönlich und vertraulich geprüft — Honorar nur bei Erfolg."),
    ],
    "footer_tagline": "Das Vertrauliche B2B-Netzwerk für Padel-Transaktionen",
    "footer_solutions_label": "LÖSUNGEN & RECHNER:",
    "footer_solutions": [
        ("sell", "Club verkaufen"),
        ("buy", "Club kaufen"),
        ("warehouses", "Padel-Hallen"),
        ("invest", "In Padel investieren"),
        ("calc_val", "Bewertungsrechner"),
        ("calc_wh", "Hallen-Plätze-Rechner"),
        ("franchises", "165 Franchises"),
    ],
    "footer_research_label": "ANALYSEN & MÄRKTE:",
    "footer_research": [
        ("art_val", "EBITDA-Bewertung"),
        ("art_sell", "Off-Market Verkauf"),
        ("art_wh", "Hallenhöhe & Technik"),
        ("art_unit", "8-Court Unit Economics"),
        ("art_dd", "M&A Due Diligence"),
        ("mkt_de", "Deutschland"),
        ("mkt_fr", "Frankreich"),
        ("mkt_it", "Italien"),
        ("mkt_uk", "Großbritannien"),
        ("mkt_no", "Skandinavien"),
        ("mkt_us", "USA"),
    ],
    "modal_title": "Sagen Sie uns, wonach Sie suchen",
    "modal_sub": "Vertrauliche Anfrage, persönlich geprüft von Javier Villoria.",
    "modal_role_label": "Profil",
    "modal_roles": [
        ("cadena", "Kette oder Betreiber (Expansionssuche)"),
        ("dueno", "Club-Eigentümer (Verkauf oder Partner)"),
        ("inmueble", "Halleneigentümer / Grundstück"),
        ("inversor", "Investor (Turnkey oder Franchise)"),
        ("otro", "Sonstiges"),
    ],
    "modal_name_label": "Name",
    "modal_name_ph": "Ihr Name",
    "modal_contact_label": "WhatsApp oder E-Mail",
    "modal_contact_ph": "+49 17... oder geschäftliche E-Mail",
    "modal_loc_label": "Zielstadt / Land",
    "modal_loc_ph": "z. B. Berlin, München, Hamburg, Zürich...",
    "modal_det_label": "Kurze Projektdetails",
    "modal_det_ph": "Anzahl Courts, Hallenhöhe, Budget oder Zeitplan...",
    "modal_submit": "Vertraulich per WhatsApp senden",
    "wa_prefix": "Hallo Javier, ich kontaktiere dich über Padelgree (DE):",
    "wa_labels": {"profile": "Profil", "name": "Name", "contact": "Kontakt", "location": "Standort", "details": "Details"},
    "ref_prefix": "Interesse an",
}


def build_home() -> None:
    write_page("de/index.html", render_landing_home(LANG, HOME_DE, SITE))


# ── 2. MONEY PAGES & MARKET HUBS ─────────────────────────────────────────────
def render_money_or_market(route_key: str, cfg: dict) -> None:
    slug = ROUTES_4[route_key][LANG].lstrip("/")
    canon = f"{SITE}/{slug}"
    crumbs = [("Start", "/de/"), (cfg["crumb"], f"/{slug}")]

    crumbs_html = []
    schema_crumbs = []
    for idx, (lbl, href) in enumerate(crumbs, 1):
        schema_crumbs.append({"@type": "ListItem", "position": idx, "name": lbl, "item": SITE + href})
        if idx < len(crumbs):
            crumbs_html.append(f'<a href="{href}" class="hover:text-slate-950 transition">{escape(lbl)}</a><span>/</span>')
        else:
            crumbs_html.append(f'<span class="text-slate-900 font-bold truncate">{escape(lbl)}</span>')

    faq_schema = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in cfg["faqs"]]
    graph = [
        {"@type": "WebPage", "@id": f"{canon}#webpage", "url": canon, "name": cfg["title"], "description": cfg["description"], "inLanguage": LANG},
        {"@type": "Service", "name": cfg["h1"], "serviceType": cfg["tag"], "provider": {"@type": "Organization", "name": "Padelgree", "url": SITE}, "description": cfg["description"]},
        {"@type": "FAQPage", "mainEntity": faq_schema},
        {"@type": "BreadcrumbList", "itemListElement": schema_crumbs},
    ]

    head = build_head(lang=LANG, title=cfg["title"], description=cfg["description"], canonical=canon, keywords=cfg.get("keywords", ""), schema_graph=graph, **hrefs(route_key))
    header = build_header(LANG, alternates=ROUTES_4[route_key])
    footer = build_footer(LANG)
    faqs_html = "\n".join(
        f'<div class="bg-white p-5 rounded-xl border border-slate-200"><h3 class="font-heading font-bold text-slate-950 text-sm mb-1.5">{escape(q)}</h3><p class="text-xs text-slate-600 leading-relaxed">{escape(a)}</p></div>'
        for q, a in cfg["faqs"]
    )
    related_links = " ".join(
        f'<a href="{u}" class="px-4 py-2 rounded-xl border border-slate-200 hover:border-slate-950 bg-white text-xs font-bold text-slate-900 transition">{escape(t)} →</a>'
        for t, u in cfg.get("related", [])
    )

    body = f"""  <main class="w-full max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">{"".join(crumbs_html)}</nav>
    <div class="mb-8">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{escape(cfg["tag"])}</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{escape(cfg["h1"])}</h1>
      <p class="text-base sm:text-lg text-slate-600 font-normal leading-relaxed">{escape(cfg["intro"])}</p>
    </div>
    <div class="prose max-w-none text-slate-800 text-sm sm:text-base leading-relaxed space-y-6">{cfg["body_html"]}</div>
    <div class="mt-12 pt-8 border-t border-slate-200">
      <h2 class="font-heading font-black text-xl text-slate-950 mb-4">Häufige Fragen</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">{faqs_html}</div>
    </div>
    <div class="mt-10 pt-6 border-t border-slate-200">
      <h2 class="font-heading font-black text-sm uppercase tracking-wider text-slate-400 mb-3">Relevante Rechner &amp; Leitfäden</h2>
      <div class="flex flex-wrap gap-2.5">{related_links}</div>
    </div>
    {cta_box(LANG, cfg["cta_title"], cfg["cta_desc"], cfg["wa"])}
  </main>"""
    write_page(f"{slug}index.html", head + "\n" + header + "\n" + body + "\n" + footer)


MONEY_PAGES = {
    "sell": {
        "crumb": "Club verkaufen",
        "tag": "M&A · OFF-MARKET-VERKAUF",
        "title": "Padel-Club Off-Market Verkaufen | Padelgree",
        "description": "Verkaufen Sie Ihren Padel-Club vertraulich an geprüfte Ketten und Fonds. Anonymer Teaser, beidseitiges NDA und reines Erfolgshonorar.",
        "keywords": "padel club verkaufen, padel anlage verkaufen, bewertung padel club, padel M&A broker",
        "h1": "Ihren Padel-Club vertraulich verkaufen (100 % Off-Market)",
        "intro": "Öffentliche Verkaufsinserate verunsichern Trainer und Stammspieler. Padelgree präsentiert Ihren Club ausschließlich geprüften Käufern unter strengem NDA.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Vertrauliches Protokoll in 3 Schritten</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>1. Anonymer Teaser</strong>: Aufbereitung von Court-Anzahl, Hallenhöhe, EBITDA und Mietlaufzeit ohne Nennung von Name oder Adresse.</li>
        <li><strong>2. Bonitätsprüfung</strong>: Vorqualifizierung von Ketten, Family Offices und Investoren vor jedem direkten Austausch.</li>
        <li><strong>3. NDA &amp; Abschluss</strong>: Strukturierte Verhandlung marktgerechter Multiples (3,5x–5,5x normalisiertes EBITDA).</li>
      </ul>""",
        "faqs": [
            ("Was kostet der Service von Padelgree?", "Keine Fixkosten und kein Exklusivvorschuss. Vergütung ausschließlich bei erfolgreichem Transaktionsabschluss."),
            ("Wie wird ein Padel-Club bewertet?", "Etablierte Indoor-Clubs mit langem Mietvertrag erzielen in der Regel 3,5x bis 5,5x EBITDA, abgesichert durch den Anlagenwert."),
        ],
        "related": [("EBITDA-Bewertungsrechner", "/de/padel-club-bewertungsrechner/"), ("Off-Market-Leitfaden", "/de/blog/padel-club-off-market-vertraulich-verkaufen/")],
        "cta_title": "Unverbindliche Marktbewertung Ihres Clubs anfragen",
        "cta_desc": "Direkter, vertraulicher Austausch mit Javier Villoria über Zahlen und passende Käufergruppen.",
        "wa": "Hallo Javier, ich erwäge den vertraulichen Verkauf meines Padel-Clubs.",
    },
    "buy": {
        "crumb": "Club kaufen",
        "tag": "M&A · AKQUISITIONEN",
        "title": "Padel-Club in Deutschland & Europa Kaufen | Padelgree",
        "description": "Off-Market-Zugang zu profitablen Padel-Clubs in Deutschland, DACH, Spanien und Europa mit verifizierten Buchungsdaten und langfristigen Mietverträgen.",
        "keywords": "padel club kaufen, padel anlage kaufen, padel expansion Deutschland, M&A padel",
        "h1": "Etablierte Padel-Clubs Off-Market Kaufen",
        "intro": "Umgehen Sie lange Baugenehmigungszeiten und erwerben Sie laufende Standorte mit verifizierter Auslastung und langfristigen Mietverträgen.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Padelgree Origination-Standards</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Substanz &amp; Courts</strong>: Anlagen ab 4 bis 14+ Courts, ≥8,5 m lichte Höhe und mindestens 8–15 Jahre Mietvertragslaufzeit.</li>
        <li><strong>Verifizierte Kennzahlen</strong>: Abgleich von Buchungssoftware (Playtomic, Matchi etc.), Auslastung und Gastronomie-/Pro-Shop-Marge.</li>
      </ul>""",
        "faqs": [
            ("Wie hoch ist das übliche Mindestinvestment?", "Einzelstandorte starten meist bei 350.000 € für 4–5 Courts und reichen bis über 1,5 Mio. € für Flagship-Anlagen."),
            ("Wie erhalte ich passende Dossiers?", "Teilen Sie uns Zielregion, Mindestanzahl an Courts und Budgetrahmen mit, um gezielte Teaser zu erhalten."),
        ],
        "related": [("Due-Diligence-Checkliste", "/de/blog/due-diligence-padel-club-kauf-checkliste/"), ("Franchise-Verzeichnis", "/de/padel-franchises/")],
        "cta_title": "Gezielte Kaufmandate und Teaser erhalten",
        "cta_desc": "Nennen Sie uns Wunschregion und Zielgröße für den Zugang zu unseren nächsten Off-Market-Deals.",
        "wa": "Hallo Javier, ich suche einen Padel-Club zum Kauf und möchte passende Dossiers erhalten.",
    },
    "warehouses": {
        "crumb": "Padel-Hallen",
        "tag": "GEWERBEIMMOBILIEN",
        "title": "Gewerbehalle an Padel-Betreiber Vermieten | Padelgree",
        "description": "Vermieten Sie Ihre Gewerbehalle (≥8,5 m lichte Höhe) langfristig für 10–15 Jahre an solvente Padel-Ketten und Betreiber.",
        "keywords": "padel halle mieten, gewerbehalle padel vermieten, deckenhöhe padel halle, padel immobilie",
        "h1": "Ihre Gewerbehalle an solvente Padel-Betreiber vermieten",
        "intro": "Expandierende Ketten suchen Gewerbe- und Logistikhallen von 1.500 bis 4.500 m² mit großer lichter Höhe und bieten stabile 10–15-Jahres-Mietverträge.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Technische Gebäudeanforderungen</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Lichte Höhe</strong>: Mindestens 8,0 m (optimal 8,5 m – 10,5 m unter Binder) für ungehindertes Lob-Spiel.</li>
        <li><strong>Stützenraster</strong>: Stützenfreie Felder passend für Court-Module von 22 × 11,5 m inklusive Umlaufzone.</li>
        <li><strong>Langfristige Bonität</strong>: Mehrjährige Mietbindungen gepaart mit hohen Betreiberinvestitionen in Bodenplatte, LED und Courts.</li>
      </ul>""",
        "faqs": [
            ("Welche Mindestfläche braucht man für 5–6 Courts?", "Planen Sie rund 1.600 bis 2.000 m² Hallenfläche inklusive Umkleiden und Empfang ein."),
            ("Wer finanziert den Innenausbau?", "In der Regel trägt der Padel-Betreiber die Kosten für Courts, LED-Beleuchtung und Sanitärbereich gegen eine mietfreie Ausbauphase."),
        ],
        "related": [("Hallen-Plätze-Rechner", "/de/padel-hallen-plaetze-rechner/"), ("Technische Hallenkriterien", "/de/blog/technische-anforderungen-padel-halle-hoehe/")],
        "cta_title": "Eignung Ihrer Halle kostenlos prüfen lassen",
        "cta_desc": "Senden Sie uns Fläche, lichte Höhe und Standort zum direkten Abgleich mit aktiven Betreibermandaten.",
        "wa": "Hallo Javier, ich habe eine Gewerbehalle und möchte prüfen, ob sie sich für Padel eignet.",
    },
    "invest": {
        "crumb": "Investieren",
        "tag": "KAPITAL & EXPANSION",
        "title": "In Padel-Clubs Investieren (Europa & DACH) | Padelgree",
        "description": "Investieren Sie in profitable Indoor-Padel-Clubs: Co-Investments, schlüsselfertige Neubauten und Multi-Club-Rollouts mit attraktiver Rendite.",
        "keywords": "in padel investieren, rendite padel club, padel investment ROI, padel franchise",
        "h1": "Mit erfahrenen Betreibern in Padel-Assets investieren",
        "intro": "Gut gelegene Indoor-Padel-Clubs verbinden planbare Cashflows, EBITDA-Margen von 30–42 % und kurze Amortisationszeiten von 24–38 Monaten.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">3 Wege für Kapitalallokation</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Übernahme von Bestandsclubs</strong>: Sofortiger Cashflow ohne Bau- und Genehmigungsrisiko.</li>
        <li><strong>Co-Investment bei Neueröffnungen</strong>: Partnerschaft mit operativen Ketten, die Standort und Betrieb verantworten.</li>
        <li><strong>Multi-Club-Konsolidierung</strong>: Multiple-Arbitrage zwischen Einzelclubs (3,5x) und strukturierten Portfolios (6x+).</li>
      </ul>""",
        "faqs": [
            ("Wie hoch ist der typische Payback?", "Bei einem gut ausgelasteten Indoor-Club mit 6–10 Courts liegt die Amortisation häufig zwischen 2,5 und 3,5 Jahren."),
            ("Betreibt Padelgree die Clubs selbst?", "Nein, wir agieren unabhängig zwischen Kapitalgebern, Halleneigentümern und qualifizierten Betreibern."),
        ],
        "related": [("Unit Economics 8 Courts", "/de/blog/baukosten-indoor-padel-club-unit-economics/"), ("Franchise-Verzeichnis", "/de/padel-franchises/")],
        "cta_title": "Ihre Investment-These im Padel besprechen",
        "cta_desc": "Erhalten Sie kuratierte Co-Investment- und Expansionsprojekte in DACH und Europa.",
        "wa": "Hallo Javier, ich möchte in Padel-Clubs oder schlüsselfertige Projekte investieren.",
    },
}

MARKETS_DATA = [
    ("mkt_de", "Deutschland & DACH", "MARKT DEUTSCHLAND", "Padel-Expansion & M&A in Deutschland | Padelgree",
     "Indoor-Padel-Projekte in Deutschland (München, Berlin, Hamburg, Rhein-Ruhr, Frankfurt): Gewerbehallen ≥8,5 m, Betreiber und Investoren.",
     "Aufbau und M&A von Indoor-Padel-Clubs in Deutschland",
     "Hohe Kaufkraft bei weiterhin niedriger Court-Dichte macht Deutschland zu einem der attraktivsten Wachstumsmärkte für konforme Indoor-Hallen."),
    ("mkt_fr", "Frankreich", "MARKT FRANKREICH", "Padel M&A & Hallen in Frankreich | Padelgree",
     "Off-Market-Chancen in Frankreich: Clubverkäufe, Gewerbehallen ≥8,5 m in Paris, Lyon, Marseille und Investoren.",
     "Expansion und Club-Transaktionen in Frankreich",
     "Frankreich verzeichnet eine stark steigende Nachfrage nach Indoor-Courts bei gleichzeitig knappen hochdeckigen Hallen in Ballungsräumen."),
    ("mkt_it", "Italien", "MARKT ITALIEN", "Padel M&A & Clubs in Italien | Padelgree",
     "Marktkonsolidierung in Italien: Übernahme profitabler Clubs in Mailand, Rom und Norditalien sowie Hallenüberdachungen.",
     "Konsolidierung und Club-Verkäufe in Italien",
     "Als weltweit zweitgrößter Padel-Markt bewegt sich Italien von Outdoor-Anlagen hin zu professionell geführten Indoor-Standorten."),
    ("mkt_no", "Skandinavien", "MARKT SKANDINAVIEN", "Padel M&A in Schweden & Skandinavien | Padelgree",
     "Restrukturierungen und Übernahmen bestehender Padel-Hallen in Schweden, Norwegen, Finnland und Dänemark zu attraktiven Multiples.",
     "Übernahmen und Konsolidierung in Skandinavien",
     "Skandinavien bietet moderne Bestandsanlagen, die nach Mietanpassungen zu attraktiven Cashflow-Multiples übernommen werden können."),
    ("mkt_uk", "Großbritannien", "MARKT GROSSBRITANNIEN", "Padel-Expansion in Großbritannien | Padelgree",
     "Gewerbehallen in London, Manchester und Birmingham, Nutzungsänderungen und britische Betreiberpartnerschaften.",
     "Padel-Expansion und Hallen in Großbritannien",
     "Großbritannien erzielt dank hoher Stundenpreise und Angebotsknappheit einige der höchsten Umsätze pro Court in Europa."),
    ("mkt_us", "USA", "MARKT USA", "Padel-Expansion & Investments in den USA | Padelgree",
     "Padel-Entwicklung in Florida, Texas, New York und Kalifornien: Immobilien, Joint Ventures und Flagship-Clubs.",
     "Padel-Wachstum und Investments in den USA",
     "Der US-Markt wächst rasant über erlebnisorientierte Flagship-Clubs mit hohen Durchschnittserlösen je Mitglied."),
]


def build_money_and_markets() -> None:
    for rkey, cfg in MONEY_PAGES.items():
        render_money_or_market(rkey, cfg)
    for rkey, crumb, tag, title, desc, h1, intro in MARKETS_DATA:
        body_html = (
            f'<p>{escape(intro)}</p>'
            f'<p>Padelgree begleitet Eigentümer, Immobilienhalter und expandierende Ketten vollständig vertraulich auf Basis eines reinen Erfolgshonorars.</p>'
        )
        cfg = {
            "crumb": crumb,
            "tag": tag,
            "title": title,
            "description": desc,
            "keywords": f"padel {crumb.lower()}, padel club {crumb.lower()}, padelgree",
            "h1": h1,
            "intro": intro,
            "body_html": body_html,
            "faqs": [
                ("Wie arbeitet Padelgree in diesem Markt?",
                 "Direkte Off-Market-Vermittlung unter NDA mit Vergütung ausschließlich bei erfolgreichem Abschluss."),
            ],
            "related": [
                ("Franchise-Verzeichnis", ROUTES_4["franchises"][LANG]),
                ("Bewertungsrechner", ROUTES_4["calc_val"][LANG]),
            ],
            "cta_title": f"Transaktion im Markt {crumb} prüfen",
            "cta_desc": "Direkter und vertraulicher Kontakt zu Javier Villoria.",
            "wa": f"Hallo Javier, ich kontaktiere dich über Padelgree wegen des Marktes {crumb}.",
        }
        render_money_or_market(rkey, cfg)


# ── 3. CALCULATORS ───────────────────────────────────────────────────────────
def build_calculators() -> None:
    # Valuation Calculator
    slug_v = ROUTES_4["calc_val"][LANG].lstrip("/")
    canon_v = f"{SITE}/{slug_v}"
    title_v = "Padel-Club Bewertungsrechner (EBITDA) | Padelgree"
    desc_v = "Berechnen Sie kostenlos den M&A-Marktwert Ihres Padel-Clubs nach EBITDA, Mietlaufzeit, Court-Anzahl und Zustand der Anlage."
    h1_v = "Padel-Club Bewertungsrechner"
    head_v = build_head(lang=LANG, title=title_v, description=desc_v, canonical=canon_v, **hrefs("calc_val"))
    header_v = build_header(LANG, alternates=ROUTES_4["calc_val"])
    footer_v = build_footer(LANG)
    body_v = f"""  <main class="w-full max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">
      <a href="/de/" class="hover:text-slate-950 transition">Start</a><span>/</span>
      <span class="text-slate-900 font-bold">Bewertungsrechner</span>
    </nav>
    <div class="mb-8">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">KOSTENLOSES M&amp;A-TOOL</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{h1_v}</h1>
      <p class="text-base text-slate-600 font-normal leading-relaxed">{desc_v}</p>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <div class="lg:col-span-7 bg-white border border-slate-300 rounded-2xl p-6 space-y-4">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="vc-courts" class="block text-xs font-bold text-slate-700 mb-1.5">Anzahl der Courts</label>
            <input id="vc-courts" type="number" min="1" max="30" value="8" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950">
          </div>
          <div>
            <label for="vc-type" class="block text-xs font-bold text-slate-700 mb-1.5">Anlagentyp</label>
            <select id="vc-type" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="indoor">100 % Indoor (Halle)</option>
              <option value="semi">Überdacht / Traglufthalle</option>
              <option value="outdoor">Outdoor</option>
            </select>
          </div>
        </div>
        <div>
          <label for="vc-ebitda" class="block text-xs font-bold text-slate-700 mb-1.5">Normalisiertes Jahres-EBITDA (€)</label>
          <input id="vc-ebitda" type="number" min="0" step="5000" value="180000" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950">
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="vc-lease" class="block text-xs font-bold text-slate-700 mb-1.5">Restlaufzeit Mietvertrag</label>
            <select id="vc-lease" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="short">&lt; 5 Jahre</option>
              <option value="mid" selected>5 bis 9 Jahre</option>
              <option value="long">10+ Jahre</option>
              <option value="freehold">Eigentumsimmobilie</option>
            </select>
          </div>
          <div>
            <label for="vc-cond" class="block text-xs font-bold text-slate-700 mb-1.5">Zustand der Courts</label>
            <select id="vc-cond" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="new">Neuwertig (&lt;2 Jahre)</option>
              <option value="good" selected>Guter Zustand (2–5 Jahre)</option>
              <option value="aged">Rasentausch / LED fällig (&gt;5 J.)</option>
            </select>
          </div>
        </div>
      </div>
      <div class="lg:col-span-5 bg-slate-950 text-white rounded-2xl p-6 space-y-5 border border-slate-900">
        <div>
          <span class="text-[11px] font-mono uppercase tracking-widest text-slate-400 block mb-1">GESCHÄTZTE BEWERTUNG</span>
          <div id="vc-range" class="font-heading font-black text-2xl sm:text-3xl text-white tracking-tight">—</div>
        </div>
        <div class="grid grid-cols-2 gap-3 pt-4 border-t border-slate-800 text-xs">
          <div><span class="text-slate-400 block mb-0.5">Multiple</span><span id="vc-mult" class="font-mono font-bold text-base text-white">—</span></div>
          <div><span class="text-slate-400 block mb-0.5">Substanzwert</span><span id="vc-floor" class="font-mono font-bold text-base text-white">—</span></div>
        </div>
        <a id="vc-wa" href="https://wa.me/34680317486" target="_blank" rel="noopener" class="block w-full text-center px-5 py-3 rounded-full bg-white hover:bg-slate-200 text-slate-950 font-heading font-bold text-xs uppercase tracking-wider transition">
          Vertrauliche Einschätzung anfordern →
        </a>
      </div>
    </div>
  </main>
  <script>
    function fmtEur(n){{return Math.round(n).toLocaleString('de-DE')+' €';}}
    function recalcVal(){{
      const c=Math.max(1,parseInt(document.getElementById('vc-courts').value||'1',10));
      const t=document.getElementById('vc-type').value;
      const e=Math.max(0,parseFloat(document.getElementById('vc-ebitda').value||'0'));
      const l=document.getElementById('vc-lease').value;
      const d=document.getElementById('vc-cond').value;
      let lo=3.5,hi=4.4;
      if(c>=8){{lo+=.4;hi+=.5;}}else if(c<=4){{lo-=.5;hi-=.5;}}
      if(t==='indoor'){{lo+=.2;hi+=.3;}}else if(t==='outdoor'){{lo-=.7;hi-=.7;}}
      if(l==='short'){{lo-=1;hi-=1.1;}}else if(l==='long'){{lo+=.4;hi+=.6;}}else if(l==='freehold'){{lo+=1.2;hi+=1.6;}}
      if(d==='new'){{lo+=.2;hi+=.2;}}else if(d==='aged'){{lo-=.3;hi-=.3;}}
      lo=Math.max(2,lo);hi=Math.max(lo+.5,hi);
      const fl=c*(t==='indoor'?26000:18000);
      const vLo=Math.max(fl,e*lo),vHi=Math.max(fl*1.2,e*hi);
      document.getElementById('vc-range').innerText=fmtEur(vLo)+' – '+fmtEur(vHi);
      document.getElementById('vc-mult').innerText=lo.toFixed(1)+'x – '+hi.toFixed(1)+'x';
      document.getElementById('vc-floor').innerText=fmtEur(fl);
      document.getElementById('vc-wa').href='https://wa.me/34680317486?text='+encodeURIComponent(`Padelgree (de): ${{c}} Courts | EBITDA ${{e}}€ | Schätzung ${{fmtEur(vLo)}}-${{fmtEur(vHi)}}`);
    }}
    ['vc-courts','vc-type','vc-ebitda','vc-lease','vc-cond'].forEach(id=>{{
      document.getElementById(id).addEventListener('input',recalcVal);
      document.getElementById(id).addEventListener('change',recalcVal);
    }});
    recalcVal();
  </script>"""
    write_page(f"{slug_v}index.html", head_v + "\n" + header_v + "\n" + body_v + "\n" + footer_v)

    # Warehouse Court Calculator
    slug_w = ROUTES_4["calc_wh"][LANG].lstrip("/")
    canon_w = f"{SITE}/{slug_w}"
    title_w = "Padel-Hallen & Plätze-Rechner | Padelgree"
    desc_w = "Berechnen Sie, wie viele Indoor-Padel-Courts in Ihre Halle passen, prüfen Sie die lichte Höhe und die erzielbare Betreibermiete."
    h1_w = "Hallen-Kapazitätsrechner für Padel-Courts"
    head_w = build_head(lang=LANG, title=title_w, description=desc_w, canonical=canon_w, **hrefs("calc_wh"))
    header_w = build_header(LANG, alternates=ROUTES_4["calc_wh"])
    footer_w = build_footer(LANG)
    body_w = f"""  <main class="w-full max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">
      <a href="/de/" class="hover:text-slate-950 transition">Start</a><span>/</span>
      <span class="text-slate-900 font-bold">Hallen-Rechner</span>
    </nav>
    <div class="mb-8">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">IMMOBILIEN-MACHBARKEIT</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{h1_w}</h1>
      <p class="text-base text-slate-600 font-normal leading-relaxed">{desc_w}</p>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <div class="lg:col-span-7 bg-white border border-slate-300 rounded-2xl p-6 space-y-4">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div><label for="wc-len" class="block text-xs font-bold text-slate-700 mb-1.5">Länge (m)</label><input id="wc-len" type="number" min="20" max="200" value="60" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950"></div>
          <div><label for="wc-wid" class="block text-xs font-bold text-slate-700 mb-1.5">Breite (m)</label><input id="wc-wid" type="number" min="12" max="150" value="46" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950"></div>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div><label for="wc-h" class="block text-xs font-bold text-slate-700 mb-1.5">Lichte Höhe (m)</label><input id="wc-h" type="number" step="0.5" min="5" max="20" value="9.5" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950"></div>
          <div><label for="wc-market" class="block text-xs font-bold text-slate-700 mb-1.5">Standortkategorie</label>
            <select id="wc-market" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="eu_high">München / Berlin / Paris / London / Mailand</option>
              <option value="es_prime">Regionale Großstädte</option>
            </select>
          </div>
        </div>
      </div>
      <div class="lg:col-span-5 bg-slate-950 text-white rounded-2xl p-6 space-y-5">
        <div class="grid grid-cols-2 gap-3">
          <div><span class="text-[11px] font-mono uppercase tracking-widest text-slate-400 block mb-1">Max. Courts</span><div id="wc-courts" class="font-heading font-black text-3xl text-white">—</div></div>
          <div><span class="text-[11px] font-mono uppercase tracking-widest text-slate-400 block mb-1">Fläche</span><div id="wc-sqm" class="font-heading font-black text-2xl text-white pt-1">—</div></div>
        </div>
        <div class="pt-4 border-t border-slate-800 space-y-2 text-xs">
          <div class="flex justify-between"><span class="text-slate-400">Höhenbewertung:</span><span id="wc-hstatus" class="font-bold text-white">—</span></div>
          <div class="flex justify-between"><span class="text-slate-400">Zielmiete:</span><span id="wc-rent" class="font-mono font-bold text-white">—</span></div>
        </div>
        <a id="wc-wa" href="https://wa.me/34680317486" target="_blank" rel="noopener" class="block w-full text-center px-5 py-3 rounded-full bg-white hover:bg-slate-200 text-slate-950 font-heading font-bold text-xs uppercase tracking-wider transition">
          Halle mit Betreibern abgleichen →
        </a>
      </div>
    </div>
  </main>
  <script>
    function recalcWarehouse(){{
      const L=Math.max(10,parseFloat(document.getElementById('wc-len').value||'10'));
      const W=Math.max(10,parseFloat(document.getElementById('wc-wid').value||'10'));
      const H=Math.max(4,parseFloat(document.getElementById('wc-h').value||'4'));
      const m=document.getElementById('wc-market').value;
      const sqm=Math.round(L*W), u=sqm*.84;
      const c=Math.max(0,Math.min(Math.floor(u/255),Math.max(Math.floor(L/22)*Math.floor(W/11.5),Math.floor(W/22)*Math.floor(L/11.5),Math.floor(u/270))));
      let hm=H<8?'Zu niedrig (<8m)':H<8.5?'Knappes Minimum (8,0–8,5m)':H<10?'Optimal kommerziell (8,5–10m)':'Turnierstandard (10m+)';
      const r=m==='eu_high'?[7,11]:[4.5,6.8];
      document.getElementById('wc-courts').innerText=c+' Courts';
      document.getElementById('wc-sqm').innerText=sqm.toLocaleString('de-DE')+' m²';
      document.getElementById('wc-hstatus').innerText=hm;
      document.getElementById('wc-rent').innerText=Math.round(sqm*r[0]).toLocaleString('de-DE')+' – '+Math.round(sqm*r[1]).toLocaleString('de-DE')+' €/Monat';
      document.getElementById('wc-wa').href='https://wa.me/34680317486?text='+encodeURIComponent(`Padelgree (de): ${{sqm}}m² (${{L}}x${{W}}m) H=${{H}}m -> ${{c}} Courts`);
    }}
    ['wc-len','wc-wid','wc-h','wc-market'].forEach(id=>{{
      document.getElementById(id).addEventListener('input',recalcWarehouse);
      document.getElementById(id).addEventListener('change',recalcWarehouse);
    }});
    recalcWarehouse();
  </script>"""
    write_page(f"{slug_w}index.html", head_w + "\n" + header_w + "\n" + body_w + "\n" + footer_w)


# ── 4. BLOG HUB + 5 ARTICLES ─────────────────────────────────────────────────
BLOG_ARTICLES = [
    ("art_val", "M&A & BEWERTUNG", "6 Min.", "Padel-Club Bewertung: EBITDA-Multiples & Mietverträge",
     "Wie Ketten und Fonds Padel-Clubs in Europa bewerten: 3,5x–5,5x EBITDA, Mietlaufzeit und Substanzwert der Anlage.",
     "<p>Gemietete Indoor-Padel-Clubs werden in Europa meist zwischen <strong>3,5x und 5,5x des normalisierten EBITDA</strong> gehandelt — abhängig von der Restlaufzeit des Mietvertrags (ideal 10–15 Jahre), der Auslastung in Randzeiten und dem Zustand der Courts.</p>"),
    ("art_sell", "VERTRAULICHER VERKAUF", "5 Min.", "Warum Sie Ihren Padel-Club 100 % Off-Market verkaufen sollten",
     "Vermeiden Sie Abwanderung von Spielern und Trainern durch das anonyme Teaser- und NDA-Protokoll von Padelgree.",
     "<p>Ein öffentliches Inserat alarmiert sofort lokale Wettbewerber und verunsichert Mitglieder. Der strukturierte Off-Market-Prozess mit anonymem Teaser und vorherigem Kapitalnachweis schützt den Unternehmenswert bis zum Closing.</p>"),
    ("art_wh", "IMMOBILIEN & NORMEN", "7 Min.", "Technische Anforderungen an Padel-Hallen: Höhe & Bodenplatte",
     "Checkliste für Indoor-Padel-Hallen: 8,5 m bis 10,5 m lichte Höhe, 22×11,5 m Stützenraster, Betonplatte und Akustik.",
     "<p>Die lichte Höhe unter Binder (≥8,5 m empfohlen) sowie ein Stützenraster für 22×11,5-m-Felder ohne Flächenverlust bestimmen unmittelbar die Wirtschaftlichkeit jedes Indoor-Projekts.</p>"),
    ("art_unit", "UNIT ECONOMICS", "6 Min.", "Baukosten & Rentabilität eines Indoor-Padel-Clubs (8 Courts)",
     "Analyse von Capex, Opex, EBITDA-Marge (30–42 %) und Amortisationszeit für einen 8-Court-Indoor-Club.",
     "<p>Ein Indoor-Club mit 8 Courts benötigt rund 2.200 bis 2.600 m² Hallenfläche und erwirtschaftet bei 65–75 % Auslastung ein jährliches EBITDA zwischen 180 T€ und 320 T€ inklusive Gastronomie und Pro-Shop.</p>"),
    ("art_dd", "DUE DILIGENCE", "6 Min.", "Due-Diligence-Checkliste für den Kauf eines Padel-Clubs",
     "Rechtliche, finanzielle und technische Prüfpunkte vor dem Kauf eines Padel-Clubs in Deutschland oder Europa.",
     "<p>Vor dem Signing sollten Buchungslogs (Playtomic, Matchi etc.) mit Kontoauszügen abgeglichen, Mietvertragsabtretungen, Baugenehmigungen sowie Zustand von Kunstrasen und LED-Licht geprüft werden.</p>"),
]


def build_blogs() -> None:
    cards = []
    for rkey, tag, read_t, title, desc, body_extra in BLOG_ARTICLES:
        slug = ROUTES_4[rkey][LANG].lstrip("/")
        canon = f"{SITE}/{slug}"
        head = build_head(lang=LANG, title=f"{title} | Padelgree", description=desc, canonical=canon, og_type="article", **hrefs(rkey))
        header = build_header(LANG, alternates=ROUTES_4[rkey])
        footer = build_footer(LANG)
        body = f"""  <main class="w-full max-w-3xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">
      <a href="/de/" class="hover:text-slate-950 transition">Start</a><span>/</span>
      <a href="/de/blog/" class="hover:text-slate-950 transition">Blog</a><span>/</span>
      <span class="text-slate-900 font-bold truncate">{escape(tag)}</span>
    </nav>
    <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{escape(tag)} · {escape(read_t)}</span>
    <h1 class="font-heading font-black text-3xl sm:text-4xl text-slate-950 tracking-tight leading-tight mb-4">{escape(title)}</h1>
    <p class="text-base text-slate-600 leading-relaxed mb-8">{escape(desc)}</p>
    <div class="prose max-w-none text-slate-800 text-sm sm:text-base leading-relaxed space-y-4">{body_extra}</div>
    {cta_box(LANG, "Über Ihr Projekt sprechen", "Direkter, vertraulicher Austausch mit Javier Villoria.", "Hallo Javier, ich kontaktiere dich über den Padelgree Blog (/de/).")}
  </main>"""
        write_page(f"{slug}index.html", head + "\n" + header + "\n" + body + "\n" + footer)
        cards.append(
            f'<a href="/{slug}" class="block bg-white border border-slate-200 hover:border-slate-950 rounded-2xl p-6 transition">'
            f'<span class="text-[11px] font-mono font-bold text-slate-400 uppercase">{escape(tag)} · {escape(read_t)}</span>'
            f'<h2 class="font-heading font-black text-lg text-slate-950 mt-1 mb-2">{escape(title)}</h2>'
            f'<p class="text-xs text-slate-600 leading-relaxed">{escape(desc)}</p>'
            f'</a>'
        )

    hub_slug = ROUTES_4["blog"][LANG].lstrip("/")
    hub_title = "Padel M&A & Immobilien Blog | Padelgree"
    hub_desc = "Fachleitfäden zu EBITDA-Bewertung, Off-Market-Verkauf und Indoor-Padel-Hallen in Deutschland und Europa."
    head_h = build_head(lang=LANG, title=hub_title, description=hub_desc, canonical=f"{SITE}/{hub_slug}", **hrefs("blog"))
    header_h = build_header(LANG, alternates=ROUTES_4["blog"])
    footer_h = build_footer(LANG)
    body_h = f"""  <main class="w-full max-w-5xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <h1 class="font-heading font-black text-3xl sm:text-4xl text-slate-950 mb-3">Padel Fachleitfäden (DE)</h1>
    <p class="text-base text-slate-600 mb-8">{escape(hub_desc)}</p>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-5">{"".join(cards)}</div>
  </main>"""
    write_page(f"{hub_slug}index.html", head_h + "\n" + header_h + "\n" + body_h + "\n" + footer_h)


def main() -> None:
    build_home()
    build_money_and_markets()
    build_calculators()
    build_blogs()
    print("Built DE pages for Padelgree (home, money pages, markets, calculators, blogs)")


if __name__ == "__main__":
    main()
