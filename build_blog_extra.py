#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador determinista (cero tokens IA) de artículos M&A y Real Estate adicionales
en los 5 idiomas de Padelgree (ES, EN, FR, IT, DE):
- ES: 3 nuevos artículos (art_build, art_slb, art_prep) -> 19 artículos totales
- EN, FR, IT, DE: 5 nuevos artículos cada uno (art_lease, art_roi, art_build, art_slb, art_prep) -> 10 artículos cada uno

Actualiza además los 5 hubs de blog (/blog/, /en/blog/, /fr/blog/, /it/blog/, /de/blog/)
de forma idempotente. Cortafuegos: cero menciones a cámaras, llaveros ni Save my Play.
"""
from __future__ import annotations

from html import escape
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from _templates import ROUTES_4, build_head, build_header, build_footer, cta_box, route_hreflangs  # noqa: E402

SITE = "https://padelgree.com"
TODAY = "2026-12-12"


# ── CONTENIDO POR ARTÍCULO Y IDIOMA ───────────────────────────────────────────
EXTRA_ARTICLES: dict[str, dict[str, dict]] = {
    "art_lease": {
        "en": {
            "tag": "REAL ESTATE & LEASES",
            "read": "6 min read",
            "title": "Commercial Lease Clauses for Padel Warehouses: Term, Break Options & Rent-Free Periods",
            "desc": "How padel operators and industrial landlords structure 10–15 year warehouse leases: capex rent-free windows, change-of-use conditions, assignment rights, and rent indexation caps.",
            "keywords": "padel warehouse lease, commercial lease padel club, industrial lease 15 years padel, landlord padel tenant",
            "intro": "In European indoor padel M&A, the commercial lease is often more valuable than the courts themselves. A poorly drafted lease destroys exit multiples; a bankable 12–15 year lease unlocks institutional buyers.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Minimum Lease Tenure &amp; Extension Options</h2>
      <p>Because fitting out an indoor club requires €450k–€800k in non-recoverable civil works, HVAC, slab prep, and court installation, buyers and banks require at least <strong>10 to 15 years</strong> of remaining term (or 5+5+5 automatic tenant renewals).</p>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Clause</th><th class="p-3.5">Operator Standard</th><th class="p-3.5">Impact on M&amp;A Exit</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Initial Term + Renewals</td><td class="p-3.5">10y + 5y tenant option</td><td class="p-3.5">Supports 4.0x–5.5x EBITDA valuation</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Rent-Free Fit-Out</td><td class="p-3.5">4–6 months from handover</td><td class="p-3.5">Covers licensing &amp; court installation</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Assignment / Change of Control</td><td class="p-3.5">Permitted to solvent operators</td><td class="p-3.5">Allows club sale without landlord veto</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Condition Precedent: Sports Zoning &amp; Acoustic Permit</h2>
      <p>Never sign an unconditional rent start date. Leases should include a 90–120 day condition precedent tied to municipal sports/commercial activity approval and power capacity confirmation.</p>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">3. Assignment &amp; Share-Deal Protections</h2>
      <p>Landlords frequently include change-of-control triggers that let them renegotiate rent upon a club sale. Always pre-agree that transferring shares to an accredited multi-club operator does not trigger rent resets or penalties.</p>""",
            "cta_title": "Negotiating a padel warehouse lease or exit?",
            "cta_desc": "Padelgree structures bankable leases between industrial landlords and solvent padel chains across Europe.",
        },
        "fr": {
            "tag": "IMMOBILIER & BAUX",
            "read": "6 min",
            "title": "Bail Commercial pour Bâtiment Padel : Durée, Franchise de Loyer et Cession",
            "desc": "Comment opérateurs et bailleurs structurent un bail padel sur 10–15 ans : franchise travaux, clause résolutoire d'ERP, cession de bail et indexation.",
            "keywords": "bail commercial padel, loyer entrepôt padel, franchise loyer travaux padel, bail 12 ans padel",
            "intro": "En M&A padel, la valeur d'un club dépend autant de son bail commercial que de son EBITDA. Un bail de 3 ans sans renouvellement bloque toute revente ; un bail ferme de 10 à 15 ans attire les chaînes.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Durée du bail et visibilité amortissement</h2>
      <p>L'aménagement d'un club indoor exige 450 k€ à 800 k€ de Capex (dalle, terrains, vestiaires, éclairage, chauffage). Les opérateurs exigent des baux de <strong>10 à 15 ans</strong> (ou 9/12 ans fermes avec option de renouvellement).</p>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Clause clé</th><th class="p-3.5">Standard Marché</th><th class="p-3.5">Effet sur la Valorisation</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Durée ferme</td><td class="p-3.5">10–15 ans</td><td class="p-3.5">Sécurise un multiple de 4,0x–5,5x EBITDA</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Franchise travaux</td><td class="p-3.5">4 à 6 mois</td><td class="p-3.5">Absorbe les délais d'ERP et montage</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Clause de cession</td><td class="p-3.5">Libre à opérateur solvable</td><td class="p-3.5">Permet la revente du club sans blocage</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Conditions suspensives ERP et changement de destination</h2>
      <p>Le départ du loyer doit être conditionné à l'obtention des autorisations d'urbanisme et de classement ERP, afin d'éviter de payer un loyer plein pendant l'instruction administrative.</p>""",
            "cta_title": "Vous louez un bâtiment ou négociez un bail padel ?",
            "cta_desc": "Échangez en privé avec Javier Villoria pour connecter votre actif à des opérateurs solvables.",
        },
        "it": {
            "tag": "IMMOBILI & CONTRATTI",
            "read": "6 min",
            "title": "Contratto di Affitto Capannone Padel: Durata, Clausole Capex e Cessione",
            "desc": "Come operatori e proprietari strutturano locazioni 6+6 o 9+9 per club di padel indoor: mesi di grazia lavori, cambio destinazione d'uso e subentro M&A.",
            "keywords": "contratto affitto capannone padel, locazione commerciale padel, clausole padel capannone",
            "intro": "Nel mercato M&A del padel, il contratto di locazione pesa quanto l'EBITDA. Una scadenza ravvicinata comprime il multiplo; un contratto lungo con clausola di subentro apre la porta ai fondi e alle catene.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Durata residua e opzioni di rinnovo</h2>
      <p>Con un Capex iniziale tra 450.000 € e 800.000 €, gli operatori richiedono contratti di almeno <strong>12–15 anni</strong> (tipicamente 6+6 o 9+9 con rinnovo garantito a favore del conduttore).</p>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Clausola</th><th class="p-3.5">Standard Operatore</th><th class="p-3.5">Impatto M&amp;A</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Durata contrattuale</td><td class="p-3.5">6+6 / 9+9 anni</td><td class="p-3.5">Consente multipli 4,0x–5,5x EBITDA</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Mesi di grazia (Capex)</td><td class="p-3.5">4–6 mesi dalla consegna</td><td class="p-3.5">Copre permessi e posa campi</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Subentro / Cessione</td><td class="p-3.5">Libero a operatori solvibili</td><td class="p-3.5">Evita veti in fase di vendita club</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Condizione sospensiva urbanistica</h2>
      <p>Inserire sempre una clausola sospensiva di 90–120 giorni legata all'ottenimento del cambio di destinazione d'uso sportivo/commerciale e dell'agibilità.</p>""",
            "cta_title": "Hai un capannone o stai negoziando un contratto padel?",
            "cta_desc": "Padelgree collega proprietari immobiliari e catene solvibili in totale riservatezza.",
        },
        "de": {
            "tag": "IMMOBILIEN & MIETRECHT",
            "read": "6 Min.",
            "title": "Gewerbemietvertrag für Padel-Hallen: Laufzeit, Mietfreiheit & Exit-Klauseln",
            "desc": "Wie Padel-Betreiber und Halleneigentümer 10–15-Jahres-Verträge gestalten: Ausbau-Mietfreiheit, Nutzungsänderung, Indexierung und Übertragungsrechte beim Clubverkauf.",
            "keywords": "padel halle mietvertrag, gewerbemietvertrag padel, pachtvertrag padel halle",
            "intro": "Im Padel-M&A ist der Mietvertrag oft der entscheidende Werttreiber. Eine kurze Restlaufzeit drückt den Verkaufspreis; ein bankfähiger 12–15-Jahres-Vertrag zieht institutionelle Käufer an.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Mindestlaufzeit &amp; Verlängerungsoptionen</h2>
      <p>Bei Investitionen von 450.000–800.000 € in Bodenplatte, Courts, Umkleiden und Lüftung benötigen Betreiber mindestens <strong>10 bis 15 Jahre</strong> Vertragslaufzeit (z. B. 10 Jahre fest + 5 Jahre Mieteroption).</p>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Vertragsklausel</th><th class="p-3.5">Betreiber-Standard</th><th class="p-3.5">Wirkung auf Exit-Multiple</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Festlaufzeit + Option</td><td class="p-3.5">10J + 5J Option</td><td class="p-3.5">Ermöglicht 4,0x–5,5x EBITDA</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Mietfreie Ausbauzeit</td><td class="p-3.5">4–6 Monate</td><td class="p-3.5">Überbrückt Bau &amp; Abnahme</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Übertragungsrecht</td><td class="p-3.5">Zustimmung bei Bonität</td><td class="p-3.5">Sichert reibungslosen Clubverkauf</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Aufschiebende Bedingung: Nutzungsänderung</h2>
      <p>Der Mietbeginn sollte stets unter dem Vorbehalt der erteilten baurechtlichen Nutzungsänderung (Sport-/Freizeitanlage) stehen.</p>""",
            "cta_title": "Halle vermieten oder Padel-Mietvertrag prüfen?",
            "cta_desc": "Padelgree vernetzt Halleneigentümer im DACH-Raum diskret mit bonitätsstarken Betreibern.",
        },
    },
    "art_roi": {
        "en": {
            "tag": "INVESTMENT & ROI",
            "read": "6 min read",
            "title": "Padel Club ROI & Payback Period: 6 vs 8 vs 12 Indoor Courts Compared",
            "desc": "Financial comparison of 6, 8, and 12-court indoor padel clubs: fixed overhead dilution, EBITDA margins, cash-on-cash return, and realistic payback timelines (22–36 months).",
            "keywords": "padel club ROI, padel court payback period, padel club profit margin, invest in padel return",
            "intro": "Not all padel court counts scale equally. Below 5–6 indoor courts, reception staff and warehouse rent compress net margins; between 8 and 12 courts, operating leverage drives superior cash-on-cash returns.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Scale Economics by Court Count</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Format</th><th class="p-3.5">Typical Capex</th><th class="p-3.5">EBITDA Margin</th><th class="p-3.5">Payback Window</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">6 Indoor Courts</td><td class="p-3.5">€420k – €550k</td><td class="p-3.5">26% – 32%</td><td class="p-3.5">30 – 40 months</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">8 Indoor Courts</td><td class="p-3.5">€540k – €755k</td><td class="p-3.5">33% – 38%</td><td class="p-3.5">24 – 32 months</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">12 Indoor Courts</td><td class="p-3.5">€780k – €1.05M</td><td class="p-3.5">36% – 42%</td><td class="p-3.5">20 – 28 months</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Why 8–12 Courts Outperform</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Fixed Staff Amortization</strong>: One front-desk shift covers 12 courts as easily as 6.</li>
        <li><strong>Corporate &amp; Tournament Capacity</strong>: Larger clubs host weekend leagues and corporate events that monetize off-peak hours.</li>
        <li><strong>Higher Exit Liquidity</strong>: Institutional chains actively target ≥7-court clubs at 4.0x–5.5x EBITDA.</li>
      </ul>""",
            "cta_title": "Evaluating a padel investment or acquisition?",
            "cta_desc": "Speak directly with Javier Villoria to review vetted off-market club opportunities.",
        },
        "fr": {
            "tag": "INVESTISSEMENT & ROI",
            "read": "6 min",
            "title": "Rentabilité et ROI d'un Club de Padel : Comparatif 6, 8 et 12 Terrains",
            "desc": "Analyse comparative du retour sur investissement selon la taille du club : dilution des charges fixes, marge EBITDA et délai de payback (20 à 40 mois).",
            "keywords": "rentabilité club padel, ROI padel, retour sur investissement padel, marge EBITDA padel",
            "intro": "La rentabilité d'un club de padel dépend fortement de son effet d'échelle. En dessous de 6 terrains, le loyer et la masse salariale pèsent sur la marge ; entre 8 et 12 terrains, le levier opérationnel maximise le ROI.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Comparatif financier par taille de club</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Format</th><th class="p-3.5">Capex Moyen</th><th class="p-3.5">Marge EBITDA</th><th class="p-3.5">Payback</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">6 Terrains Indoor</td><td class="p-3.5">420 k€ – 550 k€</td><td class="p-3.5">26 % – 32 %</td><td class="p-3.5">30 – 40 mois</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">8 Terrains Indoor</td><td class="p-3.5">540 k€ – 755 k€</td><td class="p-3.5">33 % – 38 %</td><td class="p-3.5">24 – 32 mois</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">12 Terrains Indoor</td><td class="p-3.5">780 k€ – 1,05 M€</td><td class="p-3.5">36 % – 42 %</td><td class="p-3.5">20 – 28 mois</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Levier opérationnel et valeur de sortie</h2>
      <p>Un club de 8 à 12 terrains amortit les coûts d'accueil et attire les tournois d'entreprise en heures creuses, tout en offrant une liquidité M&amp;A supérieure à la revente (4,0x–5,5x EBITDA).</p>""",
            "cta_title": "Vous étudiez un investissement padel ?",
            "cta_desc": "Contactez Javier Villoria pour accéder à des projets clé en main ou clubs en activité.",
        },
        "it": {
            "tag": "INVESTIMENTO & ROI",
            "read": "6 min",
            "title": "ROI e Ritorno dell'Investimento nel Padel: Confronto 6, 8 e 12 Campi",
            "desc": "Confronto finanziario tra club indoor da 6, 8 e 12 campi: incidenza dei costi fissi, margini EBITDA e tempi medi di payback (20–40 mesi).",
            "keywords": "ROI club padel, quanto rende un club di padel, payback padel, margine EBITDA padel",
            "intro": "Non tutti i format di club offrono lo stesso ritorno sul capitale. Sotto i 6 campi i costi fissi comprimono l'EBITDA; tra 8 e 12 campi la leva operativa porta il payback tra 20 e 32 mesi.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Economia di scala per numero di campi</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Formato</th><th class="p-3.5">Capex Medio</th><th class="p-3.5">Margine EBITDA</th><th class="p-3.5">Payback</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">6 Campi Indoor</td><td class="p-3.5">420k € – 550k €</td><td class="p-3.5">26% – 32%</td><td class="p-3.5">30 – 40 mesi</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">8 Campi Indoor</td><td class="p-3.5">540k € – 755k €</td><td class="p-3.5">33% – 38%</td><td class="p-3.5">24 – 32 mesi</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">12 Campi Indoor</td><td class="p-3.5">780k € – 1,05M €</td><td class="p-3.5">36% – 42%</td><td class="p-3.5">20 – 28 mesi</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Liquidità in uscita (Exit)</h2>
      <p>Le catene multi-sede e i fondi privilegiano strutture da 7+ campi con storico consolidato, pagando multipli tra 4,0x e 5,5x l'EBITDA normalizzato.</p>""",
            "cta_title": "Stai valutando un investimento nel padel?",
            "cta_desc": "Scrivi a Javier Villoria per ricevere opportunità selezionate off-market.",
        },
        "de": {
            "tag": "INVESTITION & RENDITE",
            "read": "6 Min.",
            "title": "Padel-Club ROI & Amortisation: 6 vs. 8 vs. 12 Indoor-Courts im Vergleich",
            "desc": "Finanzvergleich nach Clubgröße: Fixkostendegression, EBITDA-Margen und realistische Amortisationszeiten (20–40 Monate) bei Indoor-Anlagen.",
            "keywords": "padel club rendite, padel investment ROI, amortisation padel halle, EBITDA marge padel",
            "intro": "Die Wirtschaftlichkeit eines Padel-Clubs skaliert stark mit der Court-Anzahl. Unter 6 Courts belasten Miete und Empfangspersonal die Marge; zwischen 8 und 12 Courts greift die volle Fixkostendegression.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Kennzahlen nach Hallengröße</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Format</th><th class="p-3.5">Typischer Capex</th><th class="p-3.5">EBITDA-Marge</th><th class="p-3.5">Amortisation</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">6 Indoor-Courts</td><td class="p-3.5">420k € – 550k €</td><td class="p-3.5">26 % – 32 %</td><td class="p-3.5">30 – 40 Monate</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">8 Indoor-Courts</td><td class="p-3.5">540k € – 755k €</td><td class="p-3.5">33 % – 38 %</td><td class="p-3.5">24 – 32 Monate</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">12 Indoor-Courts</td><td class="p-3.5">780k € – 1,05M €</td><td class="p-3.5">36 % – 42 %</td><td class="p-3.5">20 – 28 Monate</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Exit-Fähigkeit größerer Anlagen</h2>
      <p>Multi-Club-Betreiber bevorzugen Standorte ab 7 Courts, da diese die höchsten EBITDA-Multiples (4,0x–5,5x) erzielen.</p>""",
            "cta_title": "Planen Sie ein Padel-Investment im DACH-Raum?",
            "cta_desc": "Kontaktieren Sie Javier Villoria vertraulich für geprüfte Off-Market-Opportunitäten.",
        },
    },
    "art_build": {
        "es": {
            "tag": "M&A VS OBRA NUEVA",
            "read": "6 min lectura",
            "title": "Club Llave en Mano vs Comprar un Club de Pádel en Marcha: Capex, Plazos y Riesgo",
            "desc": "Comparativa financiera para operadores e inversores: construir un club indoor desde cero frente a adquirir un club operativo con flujo de caja desde el día 1.",
            "keywords": "comprar club padel vs montar, club padel llave en mano, adquisicion club padel, expansion cadenas padel",
            "intro": "Cuando una cadena o inversor quiere entrar en una ciudad, siempre surge el mismo dilema: buscar una nave vacía y montar un club desde cero, o adquirir un club que ya factura desde el primer día.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Comparativa directa: Obra Nueva vs Adquisición</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Factor</th><th class="p-3.5">Montar desde Cero (Llave en Mano)</th><th class="p-3.5">Comprar Club en Marcha (M&amp;A)</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Tiempo hasta facturar</td><td class="p-3.5">8 – 16 meses (licencias + obra)</td><td class="p-3.5">Día 1 tras la firma</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Riesgo de licencia</td><td class="p-3.5">Alto (acústica, bomberos, cambio uso)</td><td class="p-3.5">Nulo (licencia activa verificada)</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Base de clientes</td><td class="p-3.5">0 socios (ramp-up de 6–12 meses)</td><td class="p-3.5">Comunidad y escuela ya activas</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Desembolso típico (8 pistas)</td><td class="p-3.5">540k € – 755k € + pérdidas iniciales</td><td class="p-3.5">3,5x – 5,0x EBITDA consolidado</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Cuándo conviene cada estrategia</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Comprar en marcha</strong>: Ideal cuando buscas caja inmediata, ubicación consolidada en zona urbana densa o evitar retrasos municipales de 12 meses.</li>
        <li><strong>Llave en mano</strong>: Rentable cuando aseguras una nave con ≥9,5 m libres, renta por debajo de mercado y franquicia de obra de 5–6 meses.</li>
      </ul>""",
            "cta_title": "¿Buscas comprar un club operativo o una nave para abrir?",
            "cta_desc": "En Padelgree filtramos ambas vías de forma confidencial y sin exposición pública.",
        },
        "en": {
            "tag": "BUILD VS BUY",
            "read": "6 min read",
            "title": "Turnkey Padel Club vs Acquiring an Operating Club: Capex, Licensing & Risk",
            "desc": "Strategic comparison for chains and investors: greenfield warehouse fit-out versus acquiring an established padel club with day-one EBITDA and active permits.",
            "keywords": "buy padel club vs build, turnkey padel club, padel M&A vs greenfield, padel expansion strategy",
            "intro": "Multi-club operators entering a new metro face a core capital allocation choice: sign a raw warehouse lease and build from scratch, or acquire a cash-flowing club off-market.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Greenfield Fit-Out vs M&amp;A Acquisition</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Metric</th><th class="p-3.5">Greenfield / Turnkey</th><th class="p-3.5">Operating Club Acquisition</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Time to Revenue</td><td class="p-3.5">8 – 16 months</td><td class="p-3.5">Day 1 post-closing</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Permitting Risk</td><td class="p-3.5">High (zoning, fire, acoustics)</td><td class="p-3.5">Eliminated (existing permit)</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Member Base</td><td class="p-3.5">Starts at zero</td><td class="p-3.5">Active leagues &amp; academy</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Capital Outlay</td><td class="p-3.5">€540k–€755k + ramp burn</td><td class="p-3.5">3.5x – 5.0x LTM EBITDA</td></tr>
          </tbody>
        </table>
      </div>
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">2. Combining Both in Multi-Site Rollouts</h2>
      <p>Top operators use M&amp;A to capture scarce urban permits fast, and greenfield leases only where 9.5m+ clear-span warehouses come with long rent-free windows.</p>""",
            "cta_title": "Evaluating M&A vs a new warehouse opening?",
            "cta_desc": "Speak with Javier Villoria to review confidential off-market clubs and prime venues.",
        },
        "fr": {
            "tag": "CRÉATION VS RACHAT",
            "read": "6 min",
            "title": "Créer un Club de Padel Clé en Main vs Racheter un Club Existant",
            "desc": "Comparatif financier entre monter un club indoor de zéro et acquérir un club en activité : délais administratifs, Capex, risque ERP et cash-flow immédiat.",
            "keywords": "créer club padel vs racheter, rachat club padel, club padel clé en main",
            "intro": "Pour une chaîne ou un investisseur, le choix entre ouvrir un bâtiment vide et racheter un club rentable détermine la vitesse de déploiement du capital.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Comparatif direct Création vs Acquisition</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Critère</th><th class="p-3.5">Création (Clé en Main)</th><th class="p-3.5">Rachat Club Actif</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Délai d'ouverture</td><td class="p-3.5">8 – 16 mois</td><td class="p-3.5">Jour 1 après signature</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Risque administratif</td><td class="p-3.5">Élevé (ERP, PLU, acoustique)</td><td class="p-3.5">Nul (autorisations actives)</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Clientèle</td><td class="p-3.5">À construire</td><td class="p-3.5">Base active et récurrente</td></tr>
          </tbody>
        </table>
      </div>""",
            "cta_title": "Vous arbitrez entre rachat et création ?",
            "cta_desc": "Padelgree vous donne accès aux deux options en toute confidentialité.",
        },
        "it": {
            "tag": "NUOVA APERTURA VS M&A",
            "read": "6 min",
            "title": "Aprire un Club Padel Chiavi in Mano vs Comprare un Club Avviato",
            "desc": "Confronto strategico tra sviluppo greenfield in capannone e acquisizione di un club esistente: tempi, rischi urbanistici, Capex e cash-flow immediato.",
            "keywords": "aprire club padel vs comprare, acquisizione club padel, club padel chiavi in mano",
            "intro": "Chi vuole espandersi nel padel deve scegliere tra avviare un immobile da zero o acquisire un club già profittevole e autorizzato.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Confronto Greenfield vs Acquisizione</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Parametro</th><th class="p-3.5">Nuova Apertura</th><th class="p-3.5">Acquisto Club Avviato</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Tempo a regime</td><td class="p-3.5">8 – 16 mesi</td><td class="p-3.5">Giorno 1 dal closing</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Rischio permessi</td><td class="p-3.5">Alto (cambio d'uso, acustica)</td><td class="p-3.5">Zero (licenze già attive)</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Portafoglio clienti</td><td class="p-3.5">Da zero</td><td class="p-3.5">Comunità e scuola attive</td></tr>
          </tbody>
        </table>
      </div>""",
            "cta_title": "Valuti un'acquisizione o una nuova apertura?",
            "cta_desc": "Parla in privato con Javier Villoria per esplorare club e capannoni off-market.",
        },
        "de": {
            "tag": "NEUBAU VS. BESTANDSKAUF",
            "read": "6 Min.",
            "title": "Padel-Club Neubau vs. Bestandskauf: Capex, Genehmigungen & Risiko",
            "desc": "Strategischer Vergleich für Betreiber und Investoren: neue Gewerbehalle ausbauen oder laufenden Padel-Club mit sofortigem Cashflow übernehmen.",
            "keywords": "padel club kaufen vs neubau, padel halle bauen oder kaufen, padel expansion",
            "intro": "Wer im Padel-Markt expandiert, steht vor der Wahl: eine leere Halle monatelang genehmigen und ausbauen oder einen profitablen Bestandsclub diskret übernehmen.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Direkter Vergleich: Ausbau vs. Übernahme</h2>
      <div class="overflow-x-auto my-6 border border-slate-200 rounded-xl">
        <table class="w-full text-xs text-left">
          <thead class="bg-slate-50 border-b border-slate-200 text-slate-950 font-heading font-bold">
            <tr><th class="p-3.5">Kriterium</th><th class="p-3.5">Hallen-Neubau</th><th class="p-3.5">Bestandsübernahme</th></tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-3.5 font-bold text-slate-950">Zeit bis Umsatz</td><td class="p-3.5">8 – 16 Monate</td><td class="p-3.5">Tag 1 nach Übergabe</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Genehmigungsrisiko</td><td class="p-3.5">Hoch (Nutzungsänderung, Lärm)</td><td class="p-3.5">Gering (Genehmigung liegt vor)</td></tr>
            <tr><td class="p-3.5 font-bold text-slate-950">Spielerstamm</td><td class="p-3.5">Start bei Null</td><td class="p-3.5">Aktive Ligen &amp; Kurse</td></tr>
          </tbody>
        </table>
      </div>""",
            "cta_title": "Bestandsclub übernehmen oder Halle pachten?",
            "cta_desc": "Padelgree unterstützt beide Strategien vertraulich und off-market.",
        },
    },
    "art_slb": {
        "es": {
            "tag": "REAL ESTATE & LIQUIDEZ",
            "read": "5 min lectura",
            "title": "Sale & Leaseback en Clubes de Pádel: Cómo Liberar Capital de tu Nave en Propiedad",
            "desc": "Cómo los dueños de clubes con nave o suelo en propiedad venden el inmueble a un inversor patrimonialista y siguen operando con alquiler a 15 años.",
            "keywords": "sale and leaseback padel, vender nave club padel, inversor inmobiliario padel, liquidez club padel",
            "intro": "Muchos clubes rentables tienen gran parte de su patrimonio inmovilizado en la nave industrial. El Sale & Leaseback permite hacer caja con el ladrillo sin perder el control ni la rentabilidad del negocio deportivo.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Cómo funciona un Sale &amp; Leaseback en pádel</h2>
      <p>El propietario vende el inmueble (nave + terreno) a un inversor inmobiliario o family office y firma simultáneamente un contrato de arrendamiento a largo plazo (12–15 años) como inquilino operador.</p>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Liquidez inmediata</strong>: Libera entre 1M € y 4M+ € de capital para reducir deuda o abrir 2–3 clubes nuevos.</li>
        <li><strong>Yield atractivo para el comprador</strong>: Los inversores inmobiliarios buscan rentabilidades netas del 6,5 % al 8,5 % respaldadas por un negocio con flujo de caja probado.</li>
        <li><strong>Continuidad operativa</strong>: El club mantiene su marca, socios y EBITDA operativo descontando la nueva renta pactada.</li>
      </ul>""",
            "cta_title": "¿Tienes un club de pádel con nave en propiedad?",
            "cta_desc": "Conectamos operaciones de Sale & Leaseback de forma confidencial con inversores inmobiliarios.",
        },
        "en": {
            "tag": "REAL ESTATE & CAPITAL",
            "read": "5 min read",
            "title": "Sale & Leaseback in Padel Real Estate: Unlocking Capital from Freehold Clubs",
            "desc": "How freehold padel club owners sell the underlying warehouse or land to yield investors while retaining full operational control on a 15-year lease.",
            "keywords": "padel sale and leaseback, freehold padel club sale, padel real estate yield investor",
            "intro": "Freehold padel operators often hold €1M–€4M+ of illiquid equity in their building. A structured Sale & Leaseback unlocks that capital for multi-site expansion while keeping 100% of club operations.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Structure &amp; Yield Benchmarks</h2>
      <p>The club owner sells the real estate asset to an industrial yield buyer or family office and simultaneously signs a 12–15 year triple-net lease back to the operating company.</p>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Capital Unlocked</strong>: Redeploy brick-and-mortar equity into new courts or debt payoff.</li>
        <li><strong>Investor Yield</strong>: Real estate buyers typically underwrite 6.5%–8.5% net initial yields backed by proven club cash flows.</li>
      </ul>""",
            "cta_title": "Own a freehold padel club or land?",
            "cta_desc": "Speak privately with Javier Villoria to structure a confidential Sale & Leaseback.",
        },
        "fr": {
            "tag": "IMMOBILIER & CAPITAL",
            "read": "5 min",
            "title": "Sale & Leaseback dans le Padel : Libérer le Capital de Vos Murs",
            "desc": "Comment les propriétaires de clubs propriétaires des murs cèdent l'immobilier à un investisseur tout en conservant l'exploitation via un bail de 15 ans.",
            "keywords": "sale and leaseback padel, vendre murs club padel, investisseur immobilier padel",
            "intro": "De nombreux clubs rentables immobilisent plusieurs millions d'euros dans leurs murs. Le Sale & Leaseback permet de monétiser l'immobilier sans céder l'exploitation sportive.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Mécanisme et rendements attendus</h2>
      <p>Le dirigeant cède les murs à un investisseur patrimonial et signe simultanément un bail commercial de 12 à 15 ans. Les investisseurs ciblent généralement un rendement net de 6,5 % à 8,5 %.</p>""",
            "cta_title": "Vous êtes propriétaire des murs de votre club ?",
            "cta_desc": "Padelgree structure des opérations de Sale & Leaseback en toute confidentialité.",
        },
        "it": {
            "tag": "IMMOBILI & LIQUIDITÀ",
            "read": "5 min",
            "title": "Sale & Leaseback nei Club di Padel: Liberare Capitale dagli Immobili",
            "desc": "Come i proprietari di club con immobile di proprietà vendono i muri a investitori real estate mantenendo la gestione con contratto a 15 anni.",
            "keywords": "sale and leaseback padel, vendere mura club padel, investitore immobiliare padel",
            "intro": "Molti club redditizi hanno milioni bloccati nell'immobile. Il Sale & Leaseback consente di monetizzare le mura e finanziare l'espansione mantenendo il controllo operativo.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Struttura dell'operazione</h2>
      <p>Il proprietario vende l'immobile a un investitore e sottoscrive un contratto di locazione di 12–15 anni. I rendimenti netti richiesti dal mercato si collocano tra il 6,5% e l'8,5%.</p>""",
            "cta_title": "Possiedi le mura del tuo club di padel?",
            "cta_desc": "Contatta Javier Villoria per strutturare un Sale & Leaseback riservato.",
        },
        "de": {
            "tag": "IMMOBILIEN & KAPITAL",
            "read": "5 Min.",
            "title": "Sale & Leaseback bei Padel-Clubs: Immobilienkapital gezielt freisetzen",
            "desc": "Wie Eigentümer von Padel-Anlagen mit eigener Immobilie das Gebäude an Investoren verkaufen und den Betrieb über einen 15-Jahres-Pachtvertrag fortführen.",
            "keywords": "sale and leaseback padel, padel immobilie verkaufen, pachtvertrag padel",
            "intro": "Viele profitable Padel-Clubs binden Millionenkapital in ihrer eigenen Halle. Mit Sale & Leaseback wird dieses Kapital frei, während der sportliche Betrieb vollständig erhalten bleibt.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Ablauf &amp; Rendite-Benchmarks</h2>
      <p>Die Halle wird an einen Immobilieninvestor verkauft und gleichzeitig für 12–15 Jahre zurückgemietet. Käufer kalkulieren typischerweise mit 6,5 %–8,5 % Nettoanfangsrendite.</p>""",
            "cta_title": "Gehört Ihnen die Immobilie Ihres Padel-Clubs?",
            "cta_desc": "Javier Villoria vernetzt Sie vertraulich mit passenden Immobilieninvestoren.",
        },
    },
    "art_prep": {
        "es": {
            "tag": "PREPARACIÓN M&A",
            "read": "6 min lectura",
            "title": "Cómo Maximizar la Valoración de tu Club de Pádel 12 Meses Antes de Venderlo",
            "desc": "Guía práctica para dueños que planean vender: ordenar el P&L, ampliar el contrato de alquiler, reducir dependencia del fundador y elevar el múltiplo EBITDA.",
            "keywords": "aumentar valor club padel, preparar venta club padel, subir ebitda club padel, vender club al mejor precio",
            "intro": "Vender un club de pádel sin preparación previa suele costar entre 0,5x y 1,2x de múltiplo EBITDA. Con 6 a 12 meses de ajustes concretos, el precio final de venta sube de forma drástica.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Los 4 ajustes que más suben el precio en Due Diligence</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Ampliar los años de alquiler</strong>: Pasar de 4 años restantes a 10–12 años antes de salir al mercado puede subir el múltiplo de 3,2x a 4,5x+ EBITDA.</li>
        <li><strong>Trazabilidad 100 % en software y banco</strong>: Todo euro cobrado en reservas, escuela y barra debe coincidir entre TPV, software de reservas y extractos bancarios.</li>
        <li><strong>Delegar la operativa diaria</strong>: Un club que depende al 100 % de que el dueño esté en recepción sufre descuentos frente a un club con encargado autónomo.</li>
        <li><strong>Mantenimiento preventivo visible</strong>: Césped limpio, cristales impecables e iluminación LED uniforme evitan rebajas por Capex diferido.</li>
      </ul>""",
            "cta_title": "¿Piensas vender tu club este año o el próximo?",
            "cta_desc": "Habla en privado con Javier Villoria para valorar tu club sin compromiso y sin alertar al mercado.",
        },
        "en": {
            "tag": "EXIT PREPARATION",
            "read": "6 min read",
            "title": "How to Maximize Your Padel Club Valuation 12 Months Before Selling",
            "desc": "Actionable M&A prep for club owners: extending warehouse leases, cleaning up POS/bank reconciliation, delegating operations, and lifting your EBITDA multiple.",
            "keywords": "increase padel club value, prepare padel club for sale, boost padel EBITDA multiple",
            "intro": "Going to market unprepared often costs club owners 0.5x–1.2x on their final EBITDA multiple. Six to twelve months of targeted preparation directly increases exit proceeds.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Four Levers That Lift Your Exit Multiple</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Extend Lease Tenure First</strong>: Moving remaining lease life from 4 years to 10+ years before launch can lift multiples from ~3.2x to 4.5x+ EBITDA.</li>
        <li><strong>Clean POS &amp; Bank Reconciliation</strong>: Buyers underwrite only verifiable bank-settled revenue across courts, coaching, and F&amp;B.</li>
        <li><strong>Reduce Founder Dependency</strong>: Documented SOPs and an autonomous club manager remove buyer transition risk.</li>
        <li><strong>Avoid Deferred Capex</strong>: Fresh turf maintenance and uniform LED lighting prevent dollar-for-dollar price chips in due diligence.</li>
      </ul>""",
            "cta_title": "Considering an exit in the next 6–18 months?",
            "cta_desc": "Speak privately with Javier Villoria for a confidential valuation and buyer readiness check.",
        },
        "fr": {
            "tag": "PRÉPARATION CESSION",
            "read": "6 min",
            "title": "Comment Maximiser la Valorisation de Votre Club 12 Mois Avant la Vente",
            "desc": "Plan d'action M&A pour propriétaires : prolonger le bail commercial, fiabiliser les comptes, déléguer l'opérationnel et augmenter le multiple EBITDA.",
            "keywords": "maximiser valeur club padel, préparer cession club padel, augmenter multiple EBITDA",
            "intro": "Préparer un club 6 à 12 mois avant sa mise en vente permet souvent de gagner 0,5x à 1,2x de multiple EBITDA lors de la négociation finale.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Les 4 leviers clés avant de vendre</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Renégocier la durée du bail</strong> : Sécuriser 10+ ans avant la cession augmente directement le multiple acheteur.</li>
        <li><strong>Traçabilité bancaire totale</strong> : Aligner 100 % des réservations, cours et bar entre le logiciel et la banque.</li>
        <li><strong>Autonomie managériale</strong> : Un club géré sans présence quotidienne du fondateur rassure les chaînes.</li>
        <li><strong>Entretien des terrains</strong> : Gazon et éclairage LED entretenus évitent les décotes de Capex en due diligence.</li>
      </ul>""",
            "cta_title": "Vous envisagez de céder votre club ?",
            "cta_desc": "Échangez confidentiellement avec Javier Villoria sans alerter votre marché local.",
        },
        "it": {
            "tag": "PREPARAZIONE EXIT",
            "read": "6 min",
            "title": "Come Massimizzare la Valutazione del Tuo Club 12 Mesi Prima di Vendere",
            "desc": "Guida pratica M&A per proprietari: rinnovare la locazione, allineare incassi POS e software, delegare la gestione e alzare il multiplo EBITDA.",
            "keywords": "aumentare valore club padel, preparare vendita club padel, multiplo EBITDA padel",
            "intro": "Affrontare una vendita senza preparazione costa spesso tra 0,5x e 1,2x di multiplo EBITDA. Bastano pochi interventi mirati nei mesi precedenti per massimizzare l'incasso.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Le 4 leve che alzano il prezzo</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Allungare il contratto di affitto</strong>: Portare la durata residua sopra i 10 anni prima della vendita sblocca i multipli più alti.</li>
        <li><strong>Riconciliazione POS e banca</strong>: I compratori valorizzano solo i ricavi pienamente tracciabili tra gestionale e conto corrente.</li>
        <li><strong>Ridurre la dipendenza dal titolare</strong>: Avere un club manager autonomo elimina lo sconto di transizione.</li>
        <li><strong>Manutenzione visibile</strong>: Manto e LED in ordine evitano decurtazioni di Capex in due diligence.</li>
      </ul>""",
            "cta_title": "Valuti di vendere il tuo club nei prossimi mesi?",
            "cta_desc": "Parla in privato con Javier Villoria per una stima riservata.",
        },
        "de": {
            "tag": "EXIT-VORBEREITUNG",
            "read": "6 Min.",
            "title": "Wie Sie den Verkaufswert Ihres Padel-Clubs 12 Monate vor dem Exit steigern",
            "desc": "Praxisleitfaden für Club-Eigentümer: Mietvertrag verlängern, Buchungsdaten sauber abstimmen, Betrieb delegieren und EBITDA-Multiple erhöhen.",
            "keywords": "padel club wert steigern, padel club verkauf vorbereiten, EBITDA multiple erhöhen",
            "intro": "Wer ohne Vorbereitung verkauft, verschenkt oft 0,5x bis 1,2x beim EBITDA-Multiple. Mit 6–12 Monaten gezielter Vorbereitung steigt der erzielbare Verkaufspreis deutlich.",
            "body": """
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950">1. Vier Hebel vor dem Verkaufsstart</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Mietvertrag frühzeitig verlängern</strong>: Mindestens 10 Jahre Restlaufzeit sichern hohe Käufer-Multiples.</li>
        <li><strong>Saubere Datenabstimmung</strong>: Buchungssystem, Kasse und Bankauszüge müssen lückenlos übereinstimmen.</li>
        <li><strong>Unabhängige Clubleitung</strong>: Ein eingespielter Club-Manager senkt das Übergaberisiko für Ketten.</li>
        <li><strong>Gepflegte Courts &amp; LED</strong>: Vermeidet direkte Kaufpreisabschläge für anstehenden Capex.</li>
      </ul>""",
            "cta_title": "Planen Sie einen diskreten Clubverkauf?",
            "cta_desc": "Sprechen Sie vertraulich mit Javier Villoria über Ihre Exit-Strategie.",
        },
    },
}


def render_article_page(lang: str, route_key: str, cfg: dict) -> str:
    slug = ROUTES_4[route_key][lang].lstrip("/")
    canon = f"{SITE}/{slug}"
    hrefs = route_hreflangs(route_key, SITE)

    home_lbl = {"es": "Inicio", "en": "Home", "fr": "Accueil", "it": "Home", "de": "Start"}[lang]
    blog_lbl = "Blog"
    crumbs = [(home_lbl, f"/{lang}/" if lang != "es" else "/"), (blog_lbl, ROUTES_4["blog"][lang]), (cfg["title"], f"/{slug}")]

    crumbs_html = []
    schema_crumbs = []
    for idx, (lbl, href) in enumerate(crumbs, 1):
        schema_crumbs.append({"@type": "ListItem", "position": idx, "name": lbl, "item": SITE + href})
        if idx < len(crumbs):
            crumbs_html.append(f'<a href="{href}" class="hover:text-slate-950 transition">{escape(lbl)}</a><span>/</span>')
        else:
            crumbs_html.append(f'<span class="text-slate-900 font-bold truncate">{escape(lbl)}</span>')

    graph = [
        {
            "@type": "BlogPosting",
            "@id": f"{canon}#article",
            "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
            "headline": cfg["title"],
            "description": cfg["desc"],
            "inLanguage": lang,
            "datePublished": TODAY,
            "dateModified": TODAY,
            "author": {"@type": "Person", "name": "Javier Villoria", "url": "https://www.linkedin.com/in/javier-villoria-soleto-606737298/"},
            "publisher": {"@type": "Organization", "name": "Padelgree", "url": SITE},
        },
        {"@type": "BreadcrumbList", "itemListElement": schema_crumbs},
    ]

    head = build_head(
        lang=lang,
        title=f"{cfg['title']} | Padelgree",
        description=cfg["desc"],
        canonical=canon,
        keywords=cfg["keywords"],
        og_type="article",
        schema_graph=graph,
        **hrefs,
    )
    header = build_header(lang, alternates=ROUTES_4[route_key])
    footer = build_footer(lang)
    wa_msg = {
        "es": f"Hola Javier, te escribo tras leer '{cfg['title']}' en Padelgree.",
        "en": f"Hi Javier, reaching out after reading '{cfg['title']}' on Padelgree.",
        "fr": f"Bonjour Javier, je vous contacte suite à la lecture de '{cfg['title']}' sur Padelgree.",
        "it": f"Ciao Javier, ti contatto dopo aver letto '{cfg['title']}' su Padelgree.",
        "de": f"Hallo Javier, ich kontaktiere dich nach dem Lesen von '{cfg['title']}' auf Padelgree.",
    }[lang]

    body = f"""  <main class="w-full max-w-3xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">{"".join(crumbs_html)}</nav>
    <article class="space-y-6 text-sm sm:text-base text-slate-700 leading-relaxed">
      <header class="mb-8 border-b border-slate-200 pb-6">
        <div class="flex items-center gap-3 text-xs font-mono text-slate-400 uppercase mb-3">
          <span class="font-bold text-slate-900">{escape(cfg['tag'])}</span>
          <span>·</span>
          <span>{escape(cfg['read'])}</span>
        </div>
        <h1 class="font-heading font-black text-3xl sm:text-4xl text-slate-950 tracking-tight leading-tight mb-4">{escape(cfg['title'])}</h1>
        <p class="text-base sm:text-lg text-slate-600 font-normal leading-relaxed">{escape(cfg['intro'])}</p>
      </header>
      {cfg['body']}
    </article>
    {cta_box(lang, cfg['cta_title'], cfg['cta_desc'], wa_msg)}
  </main>"""
    return head + "\n" + header + "\n" + body + "\n" + footer


def make_hub_card(lang: str, route_key: str, cfg: dict) -> str:
    href = ROUTES_4[route_key][lang]
    if lang in ("es", "en"):
        cta_lbl = "Leer guía completa" if lang == "es" else "Read technical guide"
        return f"""      <a href="{href}" class="group block bg-white border border-slate-300 hover:border-slate-950 rounded-2xl p-6 sm:p-7 transition-all duration-200 hover:shadow-xl hover:-translate-y-0.5 flex flex-col justify-between cursor-pointer">
        <div>
          <div class="flex items-center justify-between text-xs text-slate-400 font-mono mb-3">
            <span class="font-bold text-slate-900 uppercase">{escape(cfg['tag'])}</span>
            <span>{escape(cfg['read'])}</span>
          </div>
          <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 group-hover:text-black leading-snug mb-3">{escape(cfg['title'])}</h2>
          <p class="text-xs sm:text-sm text-slate-600 leading-relaxed font-normal mb-6">{escape(cfg['desc'])}</p>
        </div>
        <div class="pt-4 border-t border-slate-100 flex items-center justify-between text-xs font-heading font-bold text-slate-950 group-hover:underline">
          <span>{cta_lbl}</span>
          <span class="w-7 h-7 rounded-full bg-slate-950 text-white flex items-center justify-center group-hover:scale-105 transition">→</span>
        </div>
      </a>"""
    return (
        f'<a href="{href}" class="block bg-white border border-slate-200 hover:border-slate-950 rounded-2xl p-6 transition">'
        f'<span class="text-[11px] font-mono font-bold text-slate-400 uppercase">{escape(cfg["tag"])} · {escape(cfg["read"])}</span>'
        f'<h2 class="font-heading font-black text-lg text-slate-950 mt-1 mb-2">{escape(cfg["title"])}</h2>'
        f'<p class="text-xs text-slate-600 leading-relaxed">{escape(cfg["desc"])}</p>'
        f'</a>'
    )


def append_cards_to_hub(lang: str, items: list[tuple[str, dict]]) -> int:
    hub_rel = "blog/index.html" if lang == "es" else f"{lang}/blog/index.html"
    hub_path = ROOT / hub_rel
    html = hub_path.read_text(encoding="utf-8")
    new_cards = [make_hub_card(lang, rk, cfg) for rk, cfg in items if ROUTES_4[rk][lang] not in html]
    if not new_cards:
        return 0
    if lang in ("es", "en"):
        marker = None
        for cand in ("    </div>\n\n    <!-- BANNER", "    </div>\n\n    <div class=\"mt-12", "    </div>\n  </main>"):
            if cand in html:
                marker = cand
                break
        assert marker is not None, f"Marker not found in {hub_rel}"
        html = html.replace(marker, "\n" + "\n".join(new_cards) + "\n\n" + marker, 1)
    else:
        marker = "</div>\n  </main>"
        assert marker in html, f"Marker not found in {hub_rel}"
        html = html.replace(marker, "".join(new_cards) + marker, 1)
    hub_path.write_text(html, encoding="utf-8")
    return len(new_cards)


def main() -> None:
    written = 0
    per_lang: dict[str, list[tuple[str, dict]]] = {lg: [] for lg in ("es", "en", "fr", "it", "de")}
    for route_key, langs_map in EXTRA_ARTICLES.items():
        for lang, cfg in langs_map.items():
            rel = ROUTES_4[route_key][lang].lstrip("/") + "index.html"
            out = ROOT / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render_article_page(lang, route_key, cfg), encoding="utf-8")
            written += 1
            per_lang[lang].append((route_key, cfg))

    cards_added = sum(append_cards_to_hub(lg, items) for lg, items in per_lang.items() if items)
    print(f"Built {written} extra blog articles across 5 languages; added {cards_added} hub cards.")


if __name__ == "__main__":
    main()
