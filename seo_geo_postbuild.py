#!/usr/bin/env python3
"""Post-build determinista SEO/GEO para padelgree-web (cero tokens IA)."""
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TODAY = "2026-12-12"

AUTHOR_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Javier Villoria",
    "jobTitle": "Founder & Managing Director",
    "worksFor": {"@type": "Organization", "name": "Padelgree", "url": "https://padelgree.com"},
    "url": "https://padelgree.com/javier-villoria/",
    "sameAs": [
        "https://www.linkedin.com/in/javier-villoria/",
        "https://www.linkedin.com/company/110877234/",
    ],
}

MODIFIED_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "WebPage",
    "dateModified": TODAY,
    "author": {"@type": "Person", "name": "Javier Villoria", "url": "https://padelgree.com/javier-villoria/"},
}


def clamp_text(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    if " | Padelgree" in text and max_len >= 55:
        base = text.split(" | Padelgree")[0].strip()
        avail = max_len - len(" | Padelgree")
        if len(base) > avail:
            cut = base[:avail].rsplit(" ", 1)[0].rstrip(" ,;:-·")
            return f"{cut} | Padelgree"
    cut = text[: max_len - 1].rsplit(" ", 1)[0].rstrip(" ,;:-·")
    return f"{cut}."


def process_html_files():
    updated = 0
    for p in ROOT.rglob("*.html"):
        if any(x in p.parts for x in ("assets", ".git", "__pycache__", "node_modules")):
            continue
        html = p.read_text(encoding="utf-8", errors="ignore")
        orig = html

        # 1. Title <= 65
        m_t = re.search(r"<title>(.*?)</title>", html, re.S)
        if m_t and len(m_t.group(1).strip()) > 65:
            new_t = clamp_text(m_t.group(1).strip(), 65)
            html = html[: m_t.start(1)] + new_t + html[m_t.end(1) :]

        # 2. Description <= 160
        m_d = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
        if m_d and len(m_d.group(1).strip()) > 160:
            new_d = clamp_text(m_d.group(1).strip(), 160)
            html = html[: m_d.start(1)] + new_d + html[m_d.end(1) :]

        # 3. Person & dateModified JSON-LD
        inject = []
        if not re.search(r'"@type"\s*:\s*"Person"', html):
            inject.append(f'<script type="application/ld+json">{json.dumps(AUTHOR_SCHEMA, ensure_ascii=False)}</script>')
        if "dateModified" not in html:
            inject.append(f'<script type="application/ld+json">{json.dumps(MODIFIED_SCHEMA, ensure_ascii=False)}</script>')
        if inject and "</head>" in html:
            html = html.replace("</head>", "\n  " + "\n  ".join(inject) + "\n</head>", 1)

        if html != orig:
            p.write_text(html, encoding="utf-8")
            updated += 1
    print(f"seo_geo_postbuild: {updated} HTML actualizados")


def build_author_pages():
    langs = {
        "es": {
            "path": "javier-villoria/index.html",
            "url": "https://padelgree.com/javier-villoria/",
            "title": "Javier Villoria | Fundador de Padelgree",
            "desc": "Javier Villoria, fundador de Padelgree: asesoramiento confidencial M&A y expansión inmobiliaria para clubes de pádel en Europa, UK y EE. UU.",
            "h1": "Javier Villoria — Fundador y Director de Padelgree",
            "lead": "Especializado en operaciones confidenciales de compraventa de clubes de pádel, búsqueda de naves industriales y expansión de cadenas multi-club en Europa, Reino Unido y Estados Unidos.",
            "role": "Asesoramiento Off-Market · M&A y Real Estate de Pádel",
            "bullets": [
                "Estructuración de ventas confidenciales de clubes de pádel sin exposición pública.",
                "Valoración financiera por múltiplos de EBITDA normalizado y análisis de contratos de alquiler.",
                "Conexión directa entre propietarios de naves industriales, operadores y fondos especializados.",
            ],
            "cta": "Contactar por WhatsApp",
            "home_lbl": "Volver a Padelgree",
            "home_url": "/",
        },
        "en": {
            "path": "en/javier-villoria/index.html",
            "url": "https://padelgree.com/en/javier-villoria/",
            "title": "Javier Villoria | Founder of Padelgree",
            "desc": "Javier Villoria, founder of Padelgree: confidential M&A advisory and industrial real estate expansion for padel clubs across Europe, UK & US.",
            "h1": "Javier Villoria — Founder & Managing Director at Padelgree",
            "lead": "Focused on confidential off-market padel club sales, industrial warehouse sourcing, and multi-club chain expansion across Europe, the UK, and the USA.",
            "role": "Off-Market Advisory · Padel M&A & Real Estate",
            "bullets": [
                "Confidential sell-side mandates for indoor padel clubs with zero public listings.",
                "EBITDA multiple valuation, lease-term auditing, and buyer qualification under NDA.",
                "Direct introductions between industrial landlords, international operators, and investors.",
            ],
            "cta": "Message on WhatsApp",
            "home_lbl": "Back to Padelgree",
            "home_url": "/en/",
        },
        "fr": {
            "path": "fr/javier-villoria/index.html",
            "url": "https://padelgree.com/fr/javier-villoria/",
            "title": "Javier Villoria | Fondateur de Padelgree",
            "desc": "Javier Villoria, fondateur de Padelgree : conseil M&A confidentiel et immobilier industriel pour clubs de padel en Europe, UK et USA.",
            "h1": "Javier Villoria — Fondateur et Directeur de Padelgree",
            "lead": "Spécialisé dans la cession confidentielle de clubs de padel, la recherche d'entrepôts industriels et l'expansion de réseaux multi-clubs en Europe.",
            "role": "Conseil Off-Market · M&A & Immobilier Padel",
            "bullets": [
                "Mandats de cession confidentiels sans publication d'annonces publiques.",
                "Valorisation par multiples d'EBITDA et audit des baux commerciaux.",
                "Mise en relation directe entre bailleurs, opérateurs et investisseurs qualifiés.",
            ],
            "cta": "Contacter sur WhatsApp",
            "home_lbl": "Retour à Padelgree",
            "home_url": "/fr/",
        },
        "it": {
            "path": "it/javier-villoria/index.html",
            "url": "https://padelgree.com/it/javier-villoria/",
            "title": "Javier Villoria | Fondatore di Padelgree",
            "desc": "Javier Villoria, fondatore di Padelgree: consulenza M&A riservata e real estate industriale per club di padel in Europa, UK e USA.",
            "h1": "Javier Villoria — Fondatore e Direttore di Padelgree",
            "lead": "Specializzato in operazioni riservate di compravendita di club di padel, ricerca di capannoni industriali ed espansione di catene multi-club.",
            "role": "Consulenza Off-Market · M&A e Real Estate Padel",
            "bullets": [
                "Mandati di vendita riservati senza annunci pubblici.",
                "Valutazione basata su multipli EBITDA e verifica dei contratti di locazione.",
                "Connessione diretta tra proprietari immobiliari, operatori e investitori.",
            ],
            "cta": "Contatta su WhatsApp",
            "home_lbl": "Torna a Padelgree",
            "home_url": "/it/",
        },
        "de": {
            "path": "de/javier-villoria/index.html",
            "url": "https://padelgree.com/de/javier-villoria/",
            "title": "Javier Villoria | Gründer von Padelgree",
            "desc": "Javier Villoria, Gründer von Padelgree: vertrauliche M&A-Beratung und Hallen-Expansion für Padel-Clubs in Europa, UK und den USA.",
            "h1": "Javier Villoria — Gründer & Geschäftsführer von Padelgree",
            "lead": "Spezialisiert auf vertrauliche Off-Market-Transaktionen von Padel-Clubs, Hallen-Scouting und Multi-Club-Expansion in Europa, Großbritannien und den USA.",
            "role": "Off-Market-Beratung · Padel M&A & Real Estate",
            "bullets": [
                "Vertrauliche Verkaufsmandate ohne öffentliche Inserate.",
                "EBITDA-Multiples, Mietvertragsprüfung und Bonitätsprüfung unter NDA.",
                "Direkte Vernetzung von Halleneigentümern, Betreibern und Investoren.",
            ],
            "cta": "Per WhatsApp kontaktieren",
            "home_lbl": "Zurück zu Padelgree",
            "home_url": "/de/",
        },
    }
    hreflangs = "\n  ".join(
        f'<link rel="alternate" hreflang="{k}" href="{v["url"]}">' for k, v in langs.items()
    ) + '\n  <link rel="alternate" hreflang="x-default" href="https://padelgree.com/javier-villoria/">'

    for code, d in langs.items():
        out = ROOT / d["path"]
        out.parent.mkdir(parents=True, exist_ok=True)
        lis = "".join(f"<li class='mb-2'>• {b}</li>" for b in d["bullets"])
        html = f"""<!DOCTYPE html>
<html lang="{code}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{d["title"]}</title>
  <meta name="description" content="{d["desc"]}">
  <meta name="author" content="Javier Villoria">
  <meta name="robots" content="index, follow">
  <meta property="og:title" content="{d["title"]}">
  <meta property="og:description" content="{d["desc"]}">
  <meta property="og:image" content="https://padelgree.com/favicon.svg">
  <link rel="canonical" href="{d["url"]}">
  {hreflangs}
  <link rel="stylesheet" href="/assets/padelgree.min.css">
</head>
<body class="bg-slate-950 text-slate-100 antialiased">
  <main class="max-w-3xl mx-auto px-6 py-16">
    <p class="text-xs uppercase tracking-widest text-emerald-400 font-semibold mb-3">{d["role"]}</p>
    <h1 class="text-3xl font-bold text-white mb-4">{d["h1"]}</h1>
    <p class="text-slate-300 text-lg leading-relaxed mb-6">{d["lead"]}</p>
    <ul class="text-slate-300 mb-8">{lis}</ul>
    <div class="flex flex-wrap gap-4">
      <a href="https://wa.me/34680317486" class="px-5 py-3 rounded-lg bg-emerald-500 text-slate-950 font-semibold">{d["cta"]}</a>
      <a href="{d["home_url"]}" class="px-5 py-3 rounded-lg border border-slate-700 text-slate-200">{d["home_lbl"]}</a>
    </div>
  </main>
</body>
</html>"""
        out.write_text(html, encoding="utf-8")
    print("Autor /javier-villoria/ generado en 5 idiomas")


if __name__ == "__main__":
    build_author_pages()
    process_html_files()
