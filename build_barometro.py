#!/usr/bin/env python3
"""Genera el Barómetro Padelgree 2027 en 5 idiomas a partir de dataset_franquicias.py (cero tokens IA)."""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from dataset_franquicias import FRANQUICIAS  # noqa: E402

BARO_ROUTES = {
    "es": "https://padelgree.com/barometro-clubes-padel/",
    "en": "https://padelgree.com/en/padel-clubs-barometer/",
    "fr": "https://padelgree.com/fr/barometre-clubs-padel/",
    "it": "https://padelgree.com/it/barometro-club-padel/",
    "de": "https://padelgree.com/de/padel-clubs-barometer/",
}

OUT_PATHS = {
    "es": "barometro-clubes-padel/index.html",
    "en": "en/padel-clubs-barometer/index.html",
    "fr": "fr/barometre-clubs-padel/index.html",
    "it": "it/barometro-club-padel/index.html",
    "de": "de/padel-clubs-barometer/index.html",
}

COPY = {
    "es": ("Barómetro Padelgree 2027: Operadores y M&A | Padelgree", "Datos agregados de cadenas de pádel, software de reservas y múltiplos EBITDA en Europa, UK y EE. UU.", "Barómetro Padelgree 2027 — Operadores, Software y M&A", "Análisis agregado de los operadores y cadenas de pádel activos en nuestra base verificada, junto con los benchmarks de valoración y requisitos inmobiliarios utilizados en operaciones off-market.", "Distribución por país (Top 10)", "Software de reservas dominante", "Benchmarks M&A y Real Estate", "Volver a Padelgree", "/"),
    "en": ("Padelgree Barometer 2027: Operators & M&A | Padelgree", "Aggregated data on padel club chains, booking software, and EBITDA multiples across Europe, UK & US.", "Padelgree Barometer 2027 — Operators, Software & M&A", "Aggregated breakdown of active padel chains and multi-club operators in our verified directory, alongside the valuation multiples and warehouse benchmarks used in off-market deals.", "Breakdown by country (Top 10)", "Leading booking software", "M&A & Real Estate Benchmarks", "Back to Padelgree", "/en/"),
    "fr": ("Baromètre Padelgree 2027 : Opérateurs & M&A | Padelgree", "Données agrégées sur les réseaux de padel, logiciels de réservation et multiples EBITDA en Europe.", "Baromètre Padelgree 2027 — Opérateurs, Logiciels & M&A", "Analyse agrégée des réseaux et chaînes de padel actifs dans notre répertoire vérifié, avec les benchmarks de valorisation et d'immobilier industriel.", "Répartition par pays (Top 10)", "Logiciels de réservation dominants", "Benchmarks M&A & Immobilier", "Retour à Padelgree", "/fr/"),
    "it": ("Barometro Padelgree 2027: Operatori e M&A | Padelgree", "Dati aggregati su catene di padel, software di prenotazione e multipli EBITDA in Europa.", "Barometro Padelgree 2027 — Operatori, Software & M&A", "Analisi aggregata delle catene e degli operatori multi-club presenti nel nostro elenco verificato, insieme ai benchmark di valutazione e real estate.", "Distribuzione per paese (Top 10)", "Software di prenotazione principali", "Benchmark M&A e Real Estate", "Torna a Padelgree", "/it/"),
    "de": ("Padelgree Barometer 2027: Betreiber & M&A | Padelgree", "Aggregierte Daten zu Padel-Ketten, Buchungssoftware und EBITDA-Multiples in Europa.", "Padelgree Barometer 2027 — Betreiber, Software & M&A", "Aggregierte Auswertung aktiver Padel-Ketten aus unserem verifizierten Verzeichnis sowie zentrale M&A-Multiples und Hallen-Benchmarks.", "Verteilung nach Ländern (Top 10)", "Führende Buchungssoftware", "M&A- & Hallen-Benchmarks", "Zurück zu Padelgree", "/de/"),
}


def main():
    total = len(FRANQUICIAS)
    by_country = collections.Counter(f.get("pais", "N/A") for f in FRANQUICIAS)
    by_soft = collections.Counter((f.get("software") or "Propio / N/D").split("/")[0].strip() for f in FRANQUICIAS)

    hreflangs = "\n  ".join(f'<link rel="alternate" hreflang="{k}" href="{u}">' for k, u in BARO_ROUTES.items())
    hreflangs += f'\n  <link rel="alternate" hreflang="x-default" href="{BARO_ROUTES["es"]}">'

    top_c = "".join(f"<li><strong>{k}</strong>: {v}</li>" for k, v in by_country.most_common(10))
    top_s = "".join(f"<li><strong>{k}</strong>: {v}</li>" for k, v in by_soft.most_common(8))

    for lang, out_rel in OUT_PATHS.items():
        t, d, h1, lead, h_c, h_s, h_b, back_lbl, back_url = COPY[lang]
        ds_schema = {
            "@context": "https://schema.org",
            "@type": "Dataset",
            "name": h1,
            "description": d,
            "url": BARO_ROUTES[lang],
            "dateModified": "2026-12-12",
            "creator": {"@type": "Organization", "name": "Padelgree", "url": "https://padelgree.com"},
        }
        html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="robots" content="index, follow">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:image" content="https://padelgree.com/favicon.svg">
  <link rel="canonical" href="{BARO_ROUTES[lang]}">
  {hreflangs}
  <link rel="stylesheet" href="/assets/css/padelgree.min.css">
  <script type="application/ld+json">{json.dumps(ds_schema, ensure_ascii=False)}</script>
</head>
<body class="bg-white text-slate-800 antialiased">
  <main class="max-w-4xl mx-auto px-6 py-12">
    <p class="text-xs uppercase tracking-widest text-slate-500 font-semibold mb-2">Padelgree Data · {total} Operators</p>
    <h1 class="text-3xl font-bold text-slate-950 mb-4">{h1}</h1>
    <p class="text-slate-600 text-lg leading-relaxed mb-8">{lead}</p>
    <div class="grid md:grid-cols-2 gap-8 mb-10">
      <section class="p-6 rounded-xl bg-slate-50 border border-slate-200">
        <h2 class="text-xl font-bold text-slate-950 mb-3">{h_c}</h2>
        <ul class="space-y-1 text-slate-600 text-sm">{top_c}</ul>
      </section>
      <section class="p-6 rounded-xl bg-slate-50 border border-slate-200">
        <h2 class="text-xl font-bold text-slate-950 mb-3">{h_s}</h2>
        <ul class="space-y-1 text-slate-600 text-sm">{top_s}</ul>
      </section>
    </div>
    <section class="p-6 rounded-xl bg-slate-50 border border-slate-200 mb-8">
      <h2 class="text-xl font-bold text-slate-950 mb-3">{h_b}</h2>
      <ul class="space-y-2 text-slate-600 text-sm">
        <li>• <strong>EBITDA Multiple (Indoor 6–12 courts):</strong> 3.5x – 5.5x normalised EBITDA</li>
        <li>• <strong>Minimum Clear Height:</strong> 8.5 m – 10.0 m (column-free)</li>
        <li>• <strong>Footprint per Court:</strong> 200 sqm + 35–45% ancillary areas</li>
        <li>• <strong>Target Lease Term:</strong> 10 – 15 years, rent &lt; 20% of gross revenue</li>
      </ul>
    </section>
    <a href="{back_url}" class="inline-block px-5 py-3 rounded-lg border border-slate-200 text-slate-900">{back_lbl}</a>
  </main>
</body>
</html>"""
        out = ROOT / out_rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
    print("Barómetro generado en 5 idiomas")


if __name__ == "__main__":
    main()
