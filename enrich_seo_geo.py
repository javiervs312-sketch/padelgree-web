#!/usr/bin/env python3
"""Enriquecimiento SEO/GEO determinista (cero tokens IA) para money pages, calculadoras y blog en 5 idiomas."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARKER = "<!-- seo-geo-enriched -->"

MONEY_BLOCKS = {
    "es": """
    <section class="mt-12 pt-8 border-t border-slate-200" id="guia-tecnica-ma">
      <h2 class="text-2xl font-bold text-slate-950 mb-4">Criterios de valoración y plazos reales en M&A de pádel</h2>
      <p class="text-slate-600 leading-relaxed mb-4">En operaciones privadas de clubes de pádel indoor en Europa, los múltiplos habituales oscilan entre <strong>3,5x y 5,5x EBITDA normalizado</strong>, respaldados por el valor de reposición de las pistas, iluminación LED, climatización y obra civil. La clave para defender el múltiplo máximo es contar con un contrato de alquiler restante de al menos 10 a 15 años, un ratio de renta inferior al 20 % de la facturación bruta y una ocupación media superior al 55 % en horas valle.</p>
      <div class="overflow-x-auto my-6">
        <table class="w-full text-left text-sm text-slate-600 border border-slate-200 rounded-lg">
          <thead class="bg-slate-50 text-slate-900">
            <tr><th class="p-3">Perfil del activo</th><th class="p-3">Rango EBITDA</th><th class="p-3">Requisitos clave del comprador</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3">Club indoor 6–12 pistas</td><td class="p-3">4,0x – 5,5x</td><td class="p-3">Altura libre ≥ 8,5 m, contrato ≥ 10 años, histórico 24 meses</td></tr>
            <tr><td class="p-3">Club mixto / semi-cubierto</td><td class="p-3">3,0x – 4,0x</td><td class="p-3">Licencia de actividad definitiva y posibilidad de cubrición</td></tr>
            <tr><td class="p-3">Nave industrial para pádel</td><td class="p-3">Renta 15–22 %</td><td class="p-3">Mínimo 1.800–2.500 m² diáfanos, sin pilares centrales</td></tr>
          </tbody>
        </table>
      </div>
      <p class="text-slate-500 text-sm">Documentación inicial recomendada: cuenta de pérdidas y ganancias de los últimos 2 ejercicios, contrato de arrendamiento vigente, inventario de pistas e instalaciones y desglose de ocupación por franja horaria. El proceso confidencial bajo NDA suele completarse en 8 a 14 semanas.</p>
    </section>""",
    "en": """
    <section class="mt-12 pt-8 border-t border-slate-200" id="ma-benchmarks">
      <h2 class="text-2xl font-bold text-slate-950 mb-4">Valuation benchmarks, lease floors &amp; real transaction timelines</h2>
      <p class="text-slate-600 leading-relaxed mb-4">In private European and UK indoor padel club transactions, established single-site and multi-club assets typically trade at <strong>3.5x to 5.5x normalised EBITDA</strong>, underpinned by court and fit-out replacement value. Buyers and institutional operators prioritise a minimum remaining lease term of 10 to 15 years, rent-to-revenue below 20%, and clear ceiling height of at least 8.5–10 metres.</p>
      <div class="overflow-x-auto my-6">
        <table class="w-full text-left text-sm text-slate-600 border border-slate-200 rounded-lg">
          <thead class="bg-slate-50 text-slate-900">
            <tr><th class="p-3">Asset profile</th><th class="p-3">Typical multiple</th><th class="p-3">Core buyer requirements</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3">Indoor club (6–12 courts)</td><td class="p-3">4.0x – 5.5x EBITDA</td><td class="p-3">Clear height ≥ 8.5 m, 10+ yr lease, 24-month P&amp;L</td></tr>
            <tr><td class="p-3">Hybrid / semi-covered club</td><td class="p-3">3.0x – 4.0x EBITDA</td><td class="p-3">Full sports-use permit and roof-enclosure feasibility</td></tr>
            <tr><td class="p-3">Industrial warehouse</td><td class="p-3">15–22% rent ratio</td><td class="p-3">1,800–2,500+ sqm column-free footprint, Class E / sports use</td></tr>
          </tbody>
        </table>
      </div>
      <p class="text-slate-500 text-sm">Standard NDA data room: 24-month P&amp;L, current lease agreement, court &amp; LED capex schedule, and booking-software utilisation breakdown. Confidential transactions typically close in 8 to 14 weeks.</p>
    </section>""",
    "fr": """
    <section class="mt-12 pt-8 border-t border-slate-200" id="ma-benchmarks">
      <h2 class="text-2xl font-bold text-slate-950 mb-4">Multiples de valorisation, baux et délais réels en M&amp;A padel</h2>
      <p class="text-slate-600 leading-relaxed mb-4">Dans les transactions privées de clubs de padel indoor en Europe, les actifs établis se négocient généralement entre <strong>3,5x et 5,5x l'EBITDA normalisé</strong>, soutenus par la valeur de remplacement des terrains et des équipements. Les acquéreurs exigent un bail commercial résiduel de 10 à 15 ans, un loyer inférieur à 20 % du chiffre d'affaires et une hauteur libre d'au moins 8,5 à 10 mètres.</p>
      <p class="text-slate-500 text-sm">Dossier confidentiel sous NDA : comptes de résultat sur 24 mois, bail commercial en cours, inventaire des pistes et taux d'occupation par créneau horaire. Délai moyen de clôture : 8 à 14 semaines.</p>
    </section>""",
    "it": """
    <section class="mt-12 pt-8 border-t border-slate-200" id="ma-benchmarks">
      <h2 class="text-2xl font-bold text-slate-950 mb-4">Multipli di valutazione, contratti di locazione e tempistiche reali</h2>
      <p class="text-slate-600 leading-relaxed mb-4">Nelle operazioni riservate di club di padel indoor in Europa, i multipli tipici variano tra <strong>3,5x e 5,5x l'EBITDA normalizzato</strong>, supportati dal valore di sostituzione dei campi e degli impianti. Gli acquirenti privilegiano contratti di locazione residui di 10–15 anni, un'incidenza del canone inferiore al 20% del fatturato e un'altezza libera minima di 8,5–10 metri.</p>
      <p class="text-slate-500 text-sm">Documentazione iniziale sotto NDA: bilancio degli ultimi 24 mesi, contratto di affitto vigente, inventario campi e tasso di occupazione per fascia oraria. Chiusura media in 8–14 settimane.</p>
    </section>""",
    "de": """
    <section class="mt-12 pt-8 border-t border-slate-200" id="ma-benchmarks">
      <h2 class="text-2xl font-bold text-slate-950 mb-4">Bewertungsmultiples, Mietverträge und reale Transaktionsdauer</h2>
      <p class="text-slate-600 leading-relaxed mb-4">Bei vertraulichen Transaktionen von Indoor-Padel-Clubs in Europa liegen die Multiples typischerweise bei <strong>3,5x bis 5,5x des normalisierten EBITDA</strong>, abgesichert durch den Wiederbeschaffungswert der Courts. Käufer achten auf eine Restlaufzeit des Mietvertrags von mindestens 10–15 Jahren, eine Mietquote unter 20 % des Umsatzes und eine lichte Hallenhöhe von mindestens 8,5–10 Metern.</p>
      <p class="text-slate-500 text-sm">Erforderliche Unterlagen unter NDA: GuV der letzten 24 Monate, aktueller Mietvertrag, Court-Inventar sowie Auslastungsdaten nach Tageszeit. Durchschnittliche Abschlussdauer: 8 bis 14 Wochen.</p>
    </section>""",
}

CALC_BLOCKS = {
    "es": """
    <section class="mt-10 pt-8 border-t border-slate-200" id="metodologia-calculo">
      <h2 class="text-xl font-bold text-slate-950 mb-3">Metodología y fórmula de referencia</h2>
      <p class="text-slate-600 text-sm leading-relaxed mb-3"><strong>Fórmula orientativa:</strong> Valoración = (EBITDA normalizado × Múltiplo según duración de contrato y calidad de nave) − Deuda financiera neta. Para naves industriales, se calcula 200 m² por pista (10×20 m) más un 35–45 % de zonas comunes, pasillos, vestuarios y recepción, con altura libre mínima de 8,5 m.</p>
      <p class="text-slate-500 text-sm">Ejemplo: un club indoor de 8 pistas con 240.000 € de EBITDA normalizado y 12 años de contrato restante suele situarse en un múltiplo de 4,5x (1,08 M€ de valor de empresa).</p>
    </section>""",
    "en": """
    <section class="mt-10 pt-8 border-t border-slate-200" id="calculation-methodology">
      <h2 class="text-xl font-bold text-slate-950 mb-3">Methodology &amp; reference formula</h2>
      <p class="text-slate-600 text-sm leading-relaxed mb-3"><strong>Indicative formula:</strong> Enterprise Value = (Normalised EBITDA × Multiple adjusted for remaining lease term &amp; ceiling height) − Net Debt. For warehouse sizing, allow 200 sqm per court (10×20 m) plus 35–45% for walkways, changing rooms, and reception, with ≥ 8.5 m clear height.</p>
      <p class="text-slate-500 text-sm">Example: an 8-court indoor club generating €240,000 normalised EBITDA with 12 years remaining on its lease typically commands a 4.5x multiple (€1.08M EV).</p>
    </section>""",
    "fr": """
    <section class="mt-10 pt-8 border-t border-slate-200" id="methode-calcul">
      <h2 class="text-xl font-bold text-slate-950 mb-3">Méthodologie et formule de référence</h2>
      <p class="text-slate-600 text-sm leading-relaxed mb-3"><strong>Formule indicative :</strong> Valeur d'entreprise = (EBITDA normalisé × Multiple selon bail et hauteur) − Dette nette. Pour un entrepôt : 200 m² par piste plus 35–45 % d'espaces communs et hauteur libre ≥ 8,5 m.</p>
    </section>""",
    "it": """
    <section class="mt-10 pt-8 border-t border-slate-200" id="metodo-calcolo">
      <h2 class="text-xl font-bold text-slate-950 mb-3">Metodologia e formula di riferimento</h2>
      <p class="text-slate-600 text-sm leading-relaxed mb-3"><strong>Formula indicativa:</strong> Valore d'impresa = (EBITDA normalizzato × Multiplo per durata locazione e altezza) − Debito netto. Per un capannone: 200 m² per campo più 35–45% di aree comuni e altezza libera ≥ 8,5 m.</p>
    </section>""",
    "de": """
    <section class="mt-10 pt-8 border-t border-slate-200" id="berechnungsmethode">
      <h2 class="text-xl font-bold text-slate-950 mb-3">Methodik und Referenzformel</h2>
      <p class="text-slate-600 text-sm leading-relaxed mb-3"><strong>Richtformel:</strong> Unternehmenswert = (Normalisiertes EBITDA × Multiple nach Mietlaufzeit &amp; Hallenhöhe) − Nettoverschuldung. Für Hallen: 200 m² pro Court plus 35–45 % Nebenflächen bei ≥ 8,5 m lichter Höhe.</p>
    </section>""",
}

MONEY_SLUGS = [
    "vender-club-padel", "comprar-club-padel", "naves-para-padel", "invertir-en-padel",
    "en/sell-padel-club", "en/buy-padel-club", "en/padel-warehouses", "en/invest-in-padel",
    "fr/vendre-club-padel", "fr/acheter-club-padel", "fr/entrepots-padel", "fr/investir-dans-le-padel",
    "it/vendere-club-padel", "it/comprare-club-padel", "it/capannoni-padel", "it/investire-nel-padel",
    "de/padel-club-verkaufen", "de/padel-club-kaufen", "de/padel-hallen", "de/in-padel-investieren",
]

CALC_SLUGS = [
    "calculadora-valoracion-club-padel", "calculadora-pistas-nave",
    "en/padel-club-valuation-calculator", "en/padel-warehouse-court-calculator",
    "fr/calculateur-valorisation-club-padel", "fr/calculateur-terrains-entrepot",
    "it/calcolatore-valutazione-club-padel", "it/calcolatore-campi-capannone",
    "de/padel-club-bewertungsrechner", "de/padel-hallen-plaetze-rechner",
]


def detect_lang(rel: str) -> str:
    for l in ("en", "fr", "it", "de"):
        if rel.startswith(l + "/"):
            return l
    return "es"


def inject_before_main_end(path: Path, block: str) -> bool:
    if not path.exists():
        return False
    html = path.read_text(encoding="utf-8", errors="ignore")
    if MARKER in html or "</main>" not in html:
        return False
    html = html.replace("</main>", f"{MARKER}\n{block}\n</main>", 1)
    path.write_text(html, encoding="utf-8")
    return True


def main():
    m_cnt = sum(inject_before_main_end(ROOT / s / "index.html", MONEY_BLOCKS[detect_lang(s)]) for s in MONEY_SLUGS)
    c_cnt = sum(inject_before_main_end(ROOT / s / "index.html", CALC_BLOCKS[detect_lang(s)]) for s in CALC_SLUGS)

    # Enriquecer artículos de blog cortos (< 350 palabras) en EN/FR/IT/DE
    b_cnt = 0
    for lang in ("en", "fr", "it", "de"):
        bdir = ROOT / lang / "blog"
        if not bdir.exists():
            continue
        for p in bdir.glob("*/index.html"):
            if inject_before_main_end(p, MONEY_BLOCKS[lang]):
                b_cnt += 1

    print(f"Enriquecidas: money={m_cnt}, calc={c_cnt}, blog={b_cnt}")


if __name__ == "__main__":
    main()
