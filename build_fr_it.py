#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador determinista (cero tokens IA) de las páginas FR e IT de Padelgree:
- Home: /fr/ y /it/
- 4 Money Pages por idioma (Vender, Comprar, Naves, Invertir)
- 2 Calculadoras interactivas por idioma (Valoración EBITDA y Pistas en Nave)
- Blog Hub + 5 artículos M&A/Real Estate por idioma
- 6 Market Hubs por idioma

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


def write_page(rel: str, html: str) -> None:
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def hrefs(key: str) -> dict:
    return route_hreflangs(key, SITE)


# ── 1. HOME PAGES (/fr/ and /it/) ────────────────────────────────────────────
HOME_DATA = {
    "fr": {
        "title": "Padelgree | Achat & Vente de Clubs de Padel Off-Market",
        "desc": "Réseau B2B confidentiel pour les opérations de padel : cession et acquisition de clubs, baux commerciaux pour bâtiments et capital en Europe.",
        "keywords": "vendre club padel, acheter club padel, bâtiment padel, investir dans le padel, valorisation club padel EBITDA, M&A padel France",
        "nav_franchises": "Franchises",
        "nav_val": "Valorisation",
        "nav_contact": "Contacter",
        "h1": "Le Réseau B2B Confidentiel pour les Opérations de Padel",
        "roles": [
            ("cadena", "EXPANSION", "Je suis une chaîne ou un opérateur", "Je cherche à acquérir des clubs en activité ou des locaux pour de nouvelles ouvertures.", "Indiquer ma recherche"),
            ("dueno", "CESSION / ASSOCIÉ", "Je suis propriétaire d'un club", "J'envisage de céder mon club, d'intégrer un associé ou de rejoindre une enseigne.", "Parler en privé"),
            ("inmueble", "BÂTIMENTS & FONCIER", "Je suis propriétaire d'un bien", "Je dispose d'un entrepôt ou terrain et je cherche un opérateur solvable à long terme.", "Proposer un espace"),
            ("inversor", "CAPITAL", "Je suis investisseur", "Je dispose de capitaux pour des projets clé en main ou des franchises établies.", "Définir mon investissement"),
        ],
        "examples_h": "Exemples d'opérations types",
        "examples_sub": "Mandats et actifs représentatifs gérés en toute confidentialité hors marché.",
        "examples": [
            ("Club Indoor 7 Terrains (Madrid)", "Cession M&A", "Madrid · Cession 100 %", "Club Padel Indoor 7 Terrains", "Club en activité, 10 m de hauteur libre, club-house F&B et parking. Départ à la retraite du dirigeant.", "Je cherche un actif similaire"),
            ("Entrepôt 3 600 m² (Grand Londres)", "Bail Commercial", "Surrey (UK) · Bail Commercial", "Entrepôt 3 600 m² sans poteaux", "10,5 m de hauteur libre, zéro poteau gênant. Bailleur cherchant un opérateur padel solide sur 15 ans.", "J'ai un local similaire"),
            ("Club 5 Terrains (Milan)", "Associé en Capital", "Milan · Associé / Capital", "Club Indoor 5 Terrains", "Taux d'occupation >75 %. Recherche partenaire financier ou enseigne pour ajouter 3 terrains couverts.", "Je cherche un actif similaire"),
        ],
        "steps_h": "Comment ça fonctionne",
        "steps": [
            ("1. Recherche ou actif précis", "Vous nous transmettez vos critères d'acquisition, les paramètres du club ou du bâtiment. Zéro exposition publique de noms ni d'adresses."),
            ("2. Filtrage et qualification privés", "Nous validons la faisabilité technique, la propriété, la durée du bail et la capacité financière avant toute mise en relation."),
            ("3. Mise en relation à double accord", "Les identités ne sont révélées que lorsque les deux parties valident explicitement le teaser aveugle sous NDA."),
        ],
        "faqs_h": "Questions fréquentes sur l'intermédiation padel",
        "faqs": [
            ("Pourquoi opérer de manière confidentielle et off-market ?", "Publier la mise en vente d'un club de padel provoque la fuite des adhérents vers les concurrents, l'inquiétude des coachs et des offres opportunistes au rabais. Chez Padelgree, les actifs sont présentés uniquement via teaser aveugle à des acheteurs qualifiés sous NDA."),
            ("Quelles sont les caractéristiques techniques requises pour un bâtiment padel ?", "Une hauteur libre minimale de 8,5 m à 11 m, une trame sans poteaux adaptée (11x21 m par terrain), 1 800 à 4 500+ m², une dalle béton armé et un zonage compatible sport/commercial."),
            ("Comment est valorisé un club de padel en exploitation ?", "En Europe occidentale, le benchmark M&A se situe généralement entre 3,5x et 5,5x l'EBITDA normalisé, selon les années de bail restantes (idéalement 8 à 15+ ans), le taux d'occupation et l'état des terrains."),
            ("Comment contacter Javier Villoria ?", "Directement sur WhatsApp au +34 680 31 74 86 ou par email à javier@padelgree.com. Chaque dossier est étudié personnellement en toute confidentialité, avec honoraires uniquement au succès."),
        ],
        "footer_tagline": "Le Réseau B2B Confidentiel pour les Opérations de Padel",
        "footer_solutions_label": "SOLUTIONS & OUTILS :",
        "footer_solutions": [
            ("sell", "Vendre un Club"),
            ("buy", "Acheter un Club"),
            ("warehouses", "Bâtiments & Locaux"),
            ("invest", "Investir dans le Padel"),
            ("calc_val", "Calculateur Valorisation"),
            ("calc_wh", "Calculateur Terrains"),
            ("franchises", "165 Franchises"),
        ],
        "footer_research_label": "GUIDES & MARCHÉS :",
        "footer_research": [
            ("art_val", "Valorisation EBITDA"),
            ("art_sell", "Cession Off-Market"),
            ("art_wh", "Hauteur Bâtiment"),
            ("art_unit", "Unit Economics 8 Terrains"),
            ("art_dd", "Due Diligence M&A"),
            ("mkt_fr", "France"),
            ("mkt_it", "Italie"),
            ("mkt_uk", "Royaume-Uni"),
            ("mkt_de", "Allemagne"),
            ("mkt_no", "Pays Nordiques"),
            ("mkt_us", "États-Unis"),
        ],
        "modal_title": "Indiquez-nous ce que vous recherchez",
        "modal_sub": "Demande confidentielle étudiée personnellement par Javier Villoria.",
        "modal_role_label": "Profil",
        "modal_roles": [
            ("cadena", "Chaîne ou Opérateur (Recherche d'expansion)"),
            ("dueno", "Propriétaire de Club (Cession ou associé)"),
            ("inmueble", "Propriétaire d'Entrepôt / Terrain"),
            ("inversor", "Investisseur (Clé en main ou franchise)"),
            ("otro", "Autre"),
        ],
        "modal_name_label": "Nom",
        "modal_name_ph": "Votre nom",
        "modal_contact_label": "WhatsApp ou Email",
        "modal_contact_ph": "+33 6... ou email professionnel",
        "modal_loc_label": "Ville / Pays ciblé",
        "modal_loc_ph": "ex. Paris, Lyon, Milan, Madrid...",
        "modal_det_label": "Détails du projet",
        "modal_det_ph": "Nombre de terrains, hauteur libre, budget ou horizon...",
        "modal_submit": "Envoyer en privé via WhatsApp",
        "wa_prefix": "Bonjour Javier, je vous contacte depuis Padelgree (FR) :",
        "wa_labels": {"profile": "Profil", "name": "Nom", "contact": "Contact", "location": "Localisation", "details": "Détails"},
        "ref_prefix": "Intérêt pour",
    },
    "it": {
        "title": "Padelgree | Compravendita Club di Padel Off-Market",
        "desc": "Network B2B riservato per operazioni padel: cessione e acquisizione di club, capannoni industriali e capitali in Italia ed Europa.",
        "keywords": "vendere club padel, comprare club padel, capannoni padel, investire nel padel, valutazione club padel EBITDA, M&A padel Italia",
        "nav_franchises": "Franchising",
        "nav_val": "Valutazione",
        "nav_contact": "Contattare",
        "h1": "Il Network B2B Riservato per le Operazioni nel Padel",
        "roles": [
            ("cadena", "ESPANSIONE", "Sono una catena o operatore", "Cerco club avviati da acquisire o immobili idonei per nuove aperture.", "Indica ricerca"),
            ("dueno", "CESSIONE / SOCIO", "Sono proprietario di un club", "Valuto la vendita del club, l'ingresso di un socio o l'affiliazione a un brand.", "Parla in privato"),
            ("inmueble", "IMMOBILI & CAPANNONI", "Sono proprietario di un immobile", "Ho un capannone o terreno e cerco un operatore padel solvibile a lungo termine.", "Proponi spazio"),
            ("inversor", "CAPITALE", "Sono un investitore", "Dispongo di capitale per progetti chiavi in mano o franchising consolidati.", "Definisci investimento"),
        ],
        "examples_h": "Esempi di operazioni tipo",
        "examples_sub": "Mandati e asset rappresentativi gestiti privatamente off-market.",
        "examples": [
            ("Club Indoor 7 Campi (Madrid)", "Cessione M&A", "Madrid · Cessione 100%", "Club Padel Indoor 7 Campi", "Struttura avviata, 10 m altezza utile, lounge F&B e parcheggio. Uscita per pensionamento.", "Cerco qualcosa di simile"),
            ("Capannone 3.600 mq (Greater London)", "Contratto di Affitto", "Surrey (UK) · Affitto Commerciale", "Capannone 3.600 mq senza pilastri", "10,5 m sotto trave, luce libera. Proprietà cerca operatore padel solvibile su 15 anni.", "Ho un immobile simile"),
            ("Club 5 Campi (Milano)", "Socio di Capitale", "Milano · Socio / Capitale", "Club Indoor 5 Campi", "Occupazione >75%. Ricerca partner finanziario o catena in co-branding per aggiungere 3 campi.", "Cerco qualcosa di simile"),
        ],
        "steps_h": "Come funziona",
        "steps": [
            ("1. Ricerca o asset concreto", "Ci indichi i tuoi criteri di acquisizione, i dati del club o le specifiche del capannone. Zero esposizione pubblica di nomi o indirizzi."),
            ("2. Filtro e verifica privata", "Validiamo fattibilità tecnica, proprietà, durata dell'affitto e solidità finanziaria prima di avviare qualsiasi contatto."),
            ("3. Presentazione a doppio consenso", "Le identità vengono svelate solo quando entrambe le parti approvano esplicitamente il teaser cieco sotto NDA."),
        ],
        "faqs_h": "Domande frequenti sull'intermediazione padel",
        "faqs": [
            ("Perché operare in modo riservato e off-market?", "Pubblicare la vendita di un club di padel genera fuga di clienti verso i concorrenti, incertezza tra i maestri e offerte opportunistiche al ribasso. Con Padelgree gli asset vengono proposti solo tramite teaser cieco ad acquirenti qualificati sotto NDA."),
            ("Quali requisiti tecnici servono per un capannone padel?", "Altezza minima sotto trave da 8,5 m a 11 m, maglia strutturale priva di pilastri (11x21 m per campo), 1.800–4.500+ mq, platea in cemento armato e destinazione d'uso compatibile."),
            ("Come viene valutato un club di padel avviato?", "In Europa occidentale il benchmark M&A si attesta normalmente tra 3,5x e 5,5x l'EBITDA normalizzato, in base agli anni residui di affitto (idealmente 8–15+), occupazione nelle fasce orarie e stato dei campi."),
            ("Come contattare Javier Villoria?", "Direttamente su WhatsApp al +34 680 31 74 86 o via email a javier@padelgree.com. Ogni richiesta è gestita personalmente in totale riservatezza, con compenso solo a successo."),
        ],
        "footer_tagline": "Il Network B2B Riservato per le Operazioni nel Padel",
        "footer_solutions_label": "SOLUZIONI & STRUMENTI:",
        "footer_solutions": [
            ("sell", "Vendere Club"),
            ("buy", "Comprare Club"),
            ("warehouses", "Capannoni Padel"),
            ("invest", "Investire nel Padel"),
            ("calc_val", "Calcolatore Valutazione"),
            ("calc_wh", "Calcolatore Campi"),
            ("franchises", "165 Franchising"),
        ],
        "footer_research_label": "GUIDE & MERCATI:",
        "footer_research": [
            ("art_val", "Valutazione EBITDA"),
            ("art_sell", "Cessione Off-Market"),
            ("art_wh", "Altezza Capannoni"),
            ("art_unit", "Unit Economics 8 Campi"),
            ("art_dd", "Due Diligence M&A"),
            ("mkt_it", "Italia"),
            ("mkt_fr", "Francia"),
            ("mkt_uk", "Regno Unito"),
            ("mkt_de", "Germania"),
            ("mkt_no", "Paesi Nordici"),
            ("mkt_us", "Stati Uniti"),
        ],
        "modal_title": "Indica cosa stai cercando",
        "modal_sub": "Richiesta riservata esaminata personalmente da Javier Villoria.",
        "modal_role_label": "Profilo",
        "modal_roles": [
            ("cadena", "Catena o Operatore (Ricerca espansione)"),
            ("dueno", "Proprietario di Club (Vendita o socio)"),
            ("inmueble", "Proprietario di Capannone / Terreno"),
            ("inversor", "Investitore (Chiavi in mano o franchising)"),
            ("otro", "Altro"),
        ],
        "modal_name_label": "Nome",
        "modal_name_ph": "Il tuo nome",
        "modal_contact_label": "WhatsApp o Email",
        "modal_contact_ph": "+39 3... o email aziendale",
        "modal_loc_label": "Città / Paese target",
        "modal_loc_ph": "es. Milano, Roma, Parigi, Madrid...",
        "modal_det_label": "Dettagli",
        "modal_det_ph": "Numero campi, altezza utile, budget o tempistiche...",
        "modal_submit": "Invia richiesta privata via WhatsApp",
        "wa_prefix": "Ciao Javier, ti contatto da Padelgree (IT):",
        "wa_labels": {"profile": "Profilo", "name": "Nome", "contact": "Contatto", "location": "Località", "details": "Dettagli"},
        "ref_prefix": "Interesse per",
    },
}


def build_home(lang: str) -> None:
    write_page(f"{lang}/index.html", render_landing_home(lang, HOME_DATA[lang], SITE))


# ── 2. MONEY PAGES & MARKET HUBS ─────────────────────────────────────────────
def render_money_or_market(lang: str, route_key: str, cfg: dict) -> None:
    slug = ROUTES_4[route_key][lang].lstrip("/")
    canon = f"{SITE}/{slug}"
    home_lbl = "Accueil" if lang == "fr" else "Home"
    home_href = f"/{lang}/"
    crumbs = [(home_lbl, home_href), (cfg["crumb"], f"/{slug}")]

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
        {"@type": "WebPage", "@id": f"{canon}#webpage", "url": canon, "name": cfg["title"], "description": cfg["description"], "inLanguage": lang},
        {"@type": "Service", "name": cfg["h1"], "serviceType": cfg["tag"], "provider": {"@type": "Organization", "name": "Padelgree", "url": SITE}, "description": cfg["description"]},
        {"@type": "FAQPage", "mainEntity": faq_schema},
        {"@type": "BreadcrumbList", "itemListElement": schema_crumbs},
    ]

    head = build_head(lang=lang, title=cfg["title"], description=cfg["description"], canonical=canon, keywords=cfg.get("keywords", ""), schema_graph=graph, **hrefs(route_key))
    header = build_header(lang, alternates=ROUTES_4[route_key])
    footer = build_footer(lang)
    faqs_html = "\n".join(
        f'<div class="bg-white p-5 rounded-xl border border-slate-200"><h3 class="font-heading font-bold text-slate-950 text-sm mb-1.5">{escape(q)}</h3><p class="text-xs text-slate-600 leading-relaxed">{escape(a)}</p></div>'
        for q, a in cfg["faqs"]
    )
    faq_heading = "Questions Fréquentes" if lang == "fr" else "Domande Frequenti"
    rel_heading = "Outils & Guides Associés" if lang == "fr" else "Strumenti & Guide Correlate"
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
      <h2 class="font-heading font-black text-xl text-slate-950 mb-4">{faq_heading}</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">{faqs_html}</div>
    </div>
    <div class="mt-10 pt-6 border-t border-slate-200">
      <h2 class="font-heading font-black text-sm uppercase tracking-wider text-slate-400 mb-3">{rel_heading}</h2>
      <div class="flex flex-wrap gap-2.5">{related_links}</div>
    </div>
    {cta_box(lang, cfg["cta_title"], cfg["cta_desc"], cfg["wa"])}
  </main>"""
    write_page(f"{slug}index.html", head + "\n" + header + "\n" + body + "\n" + footer)


MONEY_PAGES = {
    ("fr", "sell"): {
        "crumb": "Vendre un Club",
        "tag": "M&A · CESSIONS OFF-MARKET",
        "title": "Vendre un Club de Padel Off-Market | Padelgree",
        "description": "Cédez votre club de padel en toute confidentialité à des chaînes et fonds qualifiés. Teaser aveugle, NDA mutuel et honoraires au succès.",
        "keywords": "vendre club de padel, cession club padel, valorisation club padel, broker padel",
        "h1": "Vendre Votre Club de Padel en Toute Confidentialité (100 % Off-Market)",
        "intro": "Publier une annonce publique fragilise votre équipe et vos joueurs. Padelgree connecte votre club uniquement avec des acquéreurs solvables sous NDA.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Protocole en 3 Étapes</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>1. Teaser Aveugle (Sans Nom ni Adresse)</strong> : Présentation des métriques clés (terrains, hauteur, EBITDA, durée du bail) sans exposer votre marque.</li>
        <li><strong>2. Qualification des Acquéreurs</strong> : Vérification des fonds propres et de la stratégie d'expansion avant toute mise en relation.</li>
        <li><strong>3. NDA &amp; Négociation Directe</strong> : Signature d'accord de confidentialité et transfert en 3,5x–5,5x EBITDA normalisé.</li>
      </ul>""",
        "faqs": [
            ("Quels sont les honoraires de Padelgree ?", "Zéro frais fixes ni mandat payant d'avance. Rémunération uniquement au succès lors de la signature finale."),
            ("Combien vaut mon club aujourd'hui ?", "Les clubs indoor bien gérés avec bail long se valorisent entre 3,5x et 5,5x l'EBITDA, avec un plancher sur la valeur des actifs."),
        ],
        "related": [("Calculateur de Valorisation", "/fr/calculateur-valorisation-club-padel/"), ("Guide Off-Market", "/fr/blog/vendre-club-padel-off-market-confidentiel/")],
        "cta_title": "Évaluer la cession de votre club en privé",
        "cta_desc": "Échange confidentiel direct avec Javier Villoria sur vos métriques et acheteurs potentiels.",
        "wa": "Bonjour Javier, je souhaite étudier la vente confidentielle d'un club de padel.",
    },
    ("fr", "buy"): {
        "crumb": "Acheter un Club",
        "tag": "M&A · ACQUISITIONS",
        "title": "Acheter un Club de Padel en Europe | Padelgree",
        "description": "Accédez à des opportunités de rachat de clubs de padel rentables hors marché en France, Espagne, Italie et Europe.",
        "keywords": "acheter club de padel, reprendre un club de padel, acquisition padel Europe",
        "h1": "Acheter un Club de Padel Rentable Hors Marché",
        "intro": "Évitez les actifs surexposés et accédez à des clubs en activité présentant un historique de fréquentation vérifié et des baux longs.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Critères d'Origination Padelgree</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Capacité &amp; Bâtiment</strong> : Clubs de 4 à 14+ terrains, hauteur libre ≥8,5 m et baux commerciaux 3/6/9 ou 10+ ans.</li>
        <li><strong>Données POS &amp; SaaS</strong> : Historique d'occupation, panier moyen, école de padel et marge bar/pro-shop auditables.</li>
      </ul>""",
        "faqs": [
            ("Quel ticket minimum faut-il prévoir ?", "Les opérations débutent généralement autour de 350 k€ pour des clubs de 4–5 terrains et dépassent 1,5 M€ pour les flagships."),
            ("Comment recevoir les dossiers ?", "Indiquez votre zone géographique et capacité financière ; nous vous envoyons les teasers correspondants."),
        ],
        "related": [("Checklist Due Diligence", "/fr/blog/due-diligence-achat-club-padel-checklist/"), ("Répertoire Chaînes", "/fr/franchises-padel/")],
        "cta_title": "Recevoir des opportunités d'acquisition ciblées",
        "cta_desc": "Précisez votre zone cible (France, Benelux, Espagne, Italie) pour recevoir nos prochains teasers.",
        "wa": "Bonjour Javier, je cherche à acheter un club de padel et souhaite recevoir vos opportunités.",
    },
    ("fr", "warehouses"): {
        "crumb": "Bâtiments Padel",
        "tag": "IMMOBILIER LOGISTIQUE & COMMERCIAL",
        "title": "Louer un Bâtiment pour Padel | Padelgree",
        "description": "Transformez votre entrepôt ou local industriel (≥8,5 m sous poutre) en club de padel avec des opérateurs solvables et baux 10–15 ans.",
        "keywords": "bâtiment pour padel, entrepôt padel hauteur, louer local padel France",
        "h1": "Louer Votre Bâtiment à un Opérateur de Padel Solvable",
        "intro": "Les chaînes de padel recherchent des entrepôts de 1 500 à 4 500 m² avec grande hauteur libre et offrent des baux fermes de longue durée.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Prérequis Techniques du Local</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Hauteur Libre</strong> : Minimum 8,0 m sous poutre (idéal 8,5 m – 10,5 m) pour le jeu en lob et le confort acoustique.</li>
        <li><strong>Trame de Poteaux</strong> : Mailles compatibles avec des terrains de 20×10 m + dégagements (environ 22×11,5 m par terrain).</li>
        <li><strong>Stabilité du Bail</strong> : Engagement classique de 9 à 15 ans avec investissement locataire lourd dans la dalle et les structures.</li>
      </ul>""",
        "faqs": [
            ("Quelle surface minimale pour 5 à 6 terrains ?", "Comptez environ 1 600 à 2 000 m² au sol, vestiaires et accueil inclus."),
            ("Qui finance les travaux d'aménagement ?", "L'opérateur de padel finance généralement les terrains, l'éclairage LED et les vestiaires en échange d'une franchise de loyer initiale."),
        ],
        "related": [("Calculateur Terrains / Bâtiment", "/fr/calculateur-terrains-entrepot/"), ("Critères Techniques", "/fr/blog/criteres-techniques-batiment-padel-hauteur/")],
        "cta_title": "Tester l'éligibilité de votre bâtiment",
        "cta_desc": "Envoyez-nous la surface, la hauteur libre et la ville pour croiser avec nos opérateurs actifs.",
        "wa": "Bonjour Javier, j'ai un bâtiment disponible pour un projet de padel et souhaite vérifier sa faisabilité.",
    },
    ("fr", "invest"): {
        "crumb": "Investir",
        "tag": "CAPITAL & EXPANSION",
        "title": "Investir dans le Padel en Europe | Padelgree",
        "description": "Déployez du capital dans des clubs de padel indoor rentables : co-investissement, création clé en main et consolidation multi-sites.",
        "keywords": "investir dans le padel, rentabilité club de padel, financement club padel",
        "h1": "Investir dans le Padel avec des Opérateurs Éprouvés",
        "intro": "Le padel indoor combine des marges d'exploitation élevées (EBITDA 30–42 %) et un retour sur investissement rapide (24–38 mois) sur les bons emplacements.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">3 Voies d'Allocation de Capital</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Rachat d'Actifs Existant</strong> : Trésorerie immédiate et réduction du risque permis/travaux.</li>
        <li><strong>Co-investissement sur Nouveaux Projets</strong> : Association avec des opérateurs expérimentés sécurisant le bail et l'exploitation.</li>
        <li><strong>Consolidation Multi-Clubs</strong> : Arbitrage de multiples entre clubs isolés (3,5x) et portefeuilles structurés (6x+).</li>
      </ul>""",
        "faqs": [
            ("Quel est le retour sur investissement moyen ?", "Sur un club indoor bien dimensionné (6–10 terrains), le payback observé se situe généralement entre 2,5 et 3,5 ans."),
            ("Padelgree gère-t-il les clubs ?", "Non, nous connectons capitaux, immeubles et opérateurs qualifiés en toute indépendance."),
        ],
        "related": [("Unit Economics 8 Terrains", "/fr/blog/cout-construction-club-padel-indoor-rentabilite/"), ("Répertoire Franchises", "/fr/franchises-padel/")],
        "cta_title": "Discuter de votre thèse d'investissement padel",
        "cta_desc": "Accédez aux dossiers de co-investissement et d'expansion en Europe.",
        "wa": "Bonjour Javier, je souhaite investir dans des projets ou clubs de padel.",
    },
    ("it", "sell"): {
        "crumb": "Vendere Club",
        "tag": "M&A · CESSIONI OFF-MARKET",
        "title": "Vendere un Club di Padel Off-Market | Padelgree",
        "description": "Cedi il tuo club di padel in totale riservatezza a catene e fondi qualificati. Teaser cieco, NDA reciproco e compenso solo a successo.",
        "keywords": "vendere club padel, cessione circolo padel, valutazione club padel, broker padel Italia",
        "h1": "Vendere il Tuo Club di Padel in Totale Riservatezza (Off-Market)",
        "intro": "Pubblicare un annuncio pubblico espone lo staff e i giocatori alla concorrenza. Padelgree presenta il tuo club solo ad acquirenti verificati sotto NDA.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Protocollo Riservato in 3 Fasi</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>1. Teaser Cieco</strong> : Scheda operativa anonima (numero campi, altezza, EBITDA, durata locazione) senza nome né indirizzo.</li>
        <li><strong>2. Verifica Acquirenti</strong> : Controllo della capacità finanziaria e della coerenza industriale prima del contatto.</li>
        <li><strong>3. NDA &amp; Chiusura</strong> : Negoziazione diretta protetta su multipli reali di mercato (3,5x–5,5x EBITDA normalizzato).</li>
      </ul>""",
        "faqs": [
            ("Quanto costa il servizio di Padelgree?", "Nessun costo fisso né mandato a pagamento anticipato. Compenso esclusivamente a chiusura avvenuta."),
            ("Come viene valutato un circolo?", "I club indoor con contratto di affitto lungo trattano tra 3,5x e 5,5x l'EBITDA, con pavimento dato dal valore degli impianti."),
        ],
        "related": [("Calcolatore Valutazione", "/it/calcolatore-valutazione-club-padel/"), ("Guida Off-Market", "/it/blog/vendere-club-padel-off-market-riservato/")],
        "cta_title": "Valuta la cessione riservata del tuo club",
        "cta_desc": "Confronto diretto e confidenziale con Javier Villoria su numeri e potenziali acquirenti.",
        "wa": "Ciao Javier, vorrei valutare la vendita riservata del mio club di padel.",
    },
    ("it", "buy"): {
        "crumb": "Comprare Club",
        "tag": "M&A · ACQUISIZIONI",
        "title": "Comprare un Club di Padel in Europa | Padelgree",
        "description": "Accedi ad acquisizioni riservate di circoli padel avviati e redditizi in Italia, Spagna, Francia ed Europa.",
        "keywords": "comprare club padel, acquisire circolo padel, vendita impianti padel Italia",
        "h1": "Comprare un Club di Padel Avviato Fuori Mercato",
        "intro": "Evita asset sovraesposti sui portali e valuta circoli operativi con storico di prenotazioni verificabile e contratti di locazione solidi.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Standard di Origination Padelgree</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Struttura &amp; Campi</strong> : Impianti da 4 a 14+ campi, altezza utile ≥8,5 m e contratti 6+6 o 10–15 anni.</li>
        <li><strong>Metriche Verificabili</strong> : Dati gestionali, occupazione nelle fasce di punta, scuola padel e marginalità bar/pro-shop.</li>
      </ul>""",
        "faqs": [
            ("Qual è l'investimento minimo?", "Le operazioni partono mediamente da 350 k€ per club da 4–5 campi e superano 1,5 M€ per centri flagship."),
            ("Come ricevo i dossier?", "Comunica area geografica e budget indicativo per ricevere i teaser in linea con il tuo mandato."),
        ],
        "related": [("Checklist Due Diligence", "/it/blog/due-diligence-acquisto-club-padel-checklist/"), ("Directory Franchising", "/it/franchising-padel/")],
        "cta_title": "Ricevi opportunità di acquisizione mirate",
        "cta_desc": "Indica regione e dimensione target per accedere ai prossimi dossier riservati.",
        "wa": "Ciao Javier, cerco un club di padel da acquisire e vorrei ricevere i vostri dossier.",
    },
    ("it", "warehouses"): {
        "crumb": "Capannoni Padel",
        "tag": "REAL ESTATE INDUSTRIALE",
        "title": "Affittare un Capannone per Padel | Padelgree",
        "description": "Metti a reddito il tuo capannone industriale (≥8,5 m sotto trave) con operatori padel solvibili e contratti a lungo termine.",
        "keywords": "capannone per padel, altezza capannone padel, affittare capannone padel Italia",
        "h1": "Affittare il Tuo Capannone a un Operatore Padel Solvibile",
        "intro": "Le catene in espansione cercano capannoni da 1.500 a 4.500 m² con ampia altezza libera, offrendo contratti stabili di 10–15 anni.",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">Requisiti Tecnici dell'Immobile</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Altezza Sotto Trave</strong> : Minimo 8,0 m (ottimale 8,5 m – 10,5 m) per consentire il gioco aereo senza ostacoli.</li>
        <li><strong>Maglia Strutturale</strong> : Passo pilastri compatibile con moduli da 22×11,5 m per campo panoramico.</li>
        <li><strong>Contratti Lunghi</strong> : Locazioni pluriennali a fronte di importanti investimenti dell'operatore in pavimentazione e campi.</li>
      </ul>""",
        "faqs": [
            ("Quanti metri quadri servono per 5–6 campi?", "Servono indicativamente da 1.600 a 2.000 m² coperti, inclusi spogliatoi e reception."),
            ("Chi sostiene i costi di allestimento?", "L'operatore padel finanzia campi, LED e finiture interne, spesso a fronte di un periodo iniziale di avviamento."),
        ],
        "related": [("Calcolatore Campi Capannone", "/it/calcolatore-campi-capannone/"), ("Requisiti Tecnici", "/it/blog/requisiti-tecnici-capannoni-padel-altezza/")],
        "cta_title": "Verifica l'idoneità del tuo capannone",
        "cta_desc": "Invia superficie, altezza sotto trave e comune per incrociare la richiesta con i nostri operatori.",
        "wa": "Ciao Javier, ho un capannone adatto al padel e vorrei verificarne la fattibilità.",
    },
    ("it", "invest"): {
        "crumb": "Investire",
        "tag": "CAPITALI & SVILUPPO",
        "title": "Investire nel Padel in Europa | Padelgree",
        "description": "Alloca capitale in club di padel indoor ad alta redditività: co-investimenti, nuovi sviluppi e consolidamento multi-sede.",
        "keywords": "investire nel padel, redditività club padel, ROI campi padel Italia",
        "h1": "Investire nel Padel al Fianco di Operatori Esperti",
        "intro": "Il padel indoor ben posizionato genera margini operativi solidi (EBITDA 30–42 %) e tempi di rientro competitivi (24–38 mesi).",
        "body_html": """
      <h2 class="font-heading font-black text-xl text-slate-950">3 Strategie di Investimento</h2>
      <ul class="list-disc pl-5 space-y-2 text-slate-700">
        <li><strong>Acquisizione di Club Avviati</strong> : Flussi di cassa immediati senza rischio di cantiere né permessi.</li>
        <li><strong>Co-investimento su Nuove Aperture</strong> : Partnership con catene strutturate che portano gestione e know-how.</li>
        <li><strong>Roll-up Multi-Club</strong> : Espansione per aggregare singoli impianti (3,5x) in portafogli istituzionali (6x+).</li>
      </ul>""",
        "faqs": [
            ("Qual è il payback medio?", "Su un centro indoor da 6–10 campi in posizione urbana adeguata, il rientro medio è tra 2,5 e 3,5 anni."),
            ("Padelgree gestisce direttamente i circoli?", "No, operiamo come advisor indipendente tra investitori, proprietari immobiliari e operatori."),
        ],
        "related": [("Unit Economics 8 Campi", "/it/blog/costo-costruzione-club-padel-indoor-unit-economics/"), ("Directory Franchising", "/it/franchising-padel/")],
        "cta_title": "Analizza le opportunità di investimento",
        "cta_desc": "Ricevi dossier di co-investimento e sviluppo nel mercato italiano ed europeo.",
        "wa": "Ciao Javier, sono interessato a investire in club o progetti di padel.",
    },
}

MARKETS_DATA = [
    ("mkt_fr", "fr", "France", "MARCHÉ FRANCE", "M&A & Expansion Padel en France | Padelgree",
     "Opportunités off-market en France : cession de clubs, recherche de bâtiments ≥8,5 m (Île-de-France, Lyon, Marseille, Bordeaux) et investisseurs.",
     "Expansion et Cession de Clubs de Padel en France",
     "La France connaît une forte demande d'infrastructures indoor mais un goulot d'étranglement foncier sur les bâtiments industriels de grande hauteur."),
    ("mkt_it", "fr", "Italie", "MARCHÉ ITALIE", "M&A & Clubs de Padel en Italie | Padelgree",
     "Consolidation du marché italien du padel : rachat de clubs rentables à Rome, Milan, Turin et couverture indoor des sites existants.",
     "Consolidation et Cession de Clubs de Padel en Italie",
     "Deuxième marché mondial en nombre de terrains, l'Italie entre dans une phase de professionnalisation et de consolidation entre opérateurs structurés."),
    ("mkt_de", "fr", "Allemagne", "MARCHÉ ALLEMAGNE", "Expansion Padel en Allemagne | Padelgree",
     "Déploiement de clubs indoor en Allemagne (Munich, Berlin, Hambourg, Rhin-Ruhr) : locaux commerciaux et partenaires de capital.",
     "Déploiement de Clubs Padel Indoor en Allemagne",
     "Avec un fort pouvoir d'achat et une pénétration encore faible, l'Allemagne offre des rendements attractifs pour les projets indoor conformes."),
    ("mkt_no", "fr", "Pays Nordiques", "MARCHÉ NORDIQUE", "M&A Padel Suède & Nordiques | Padelgree",
     "Restructuration et reprises d'actifs padel en Suède, Norvège, Finlande et Danemark à des multiples décotés.",
     "Reprises et Consolidation Padel dans les Pays Nordiques",
     "Le marché nordique offre des opportunités de rachat d'installations récentes avec loyers renégociés et exploitation optimisée."),
    ("mkt_uk", "fr", "Royaume-Uni", "MARCHÉ ROYAUME-UNI", "Expansion Padel au Royaume-Uni | Padelgree",
     "Bâtiments industriels au Royaume-Uni (Londres, Manchester, Birmingham), changement d'usage D2/E(d) et opérateurs britanniques.",
     "Expansion Padel et Locaux au Royaume-Uni",
     "Le Royaume-Uni affiche l'un des meilleurs revenus par terrain d'Europe grâce à des tarifs horaires élevés et une offre encore limitée."),
    ("mkt_us", "fr", "États-Unis", "MARCHÉ ÉTATS-UNIS", "Expansion Padel aux États-Unis | Padelgree",
     "Développement de clubs de padel en Floride, Texas, New York et Californie : immobilier, JV et opérateurs.",
     "Expansion Padel et Investissements aux États-Unis",
     "Le marché américain accélère avec des clubs flagship à forte composante sociale et des tickets moyens élevés."),
    ("mkt_it", "it", "Italia", "MERCATO ITALIA", "M&A & Sviluppo Padel in Italia | Padelgree",
     "Operazioni off-market in Italia: cessione di circoli avviati, capannoni indoor a Milano, Roma, Torino e consolidamento tra catene.",
     "Consolidamento e Compravendita Club Padel in Italia",
     "L'Italia è il secondo mercato mondiale per numero di campi e vive oggi una fase di aggregazione verso circoli indoor strutturati e catene multi-sede."),
    ("mkt_fr", "it", "Francia", "MERCATO FRANCIA", "Espansione Padel in Francia | Padelgree",
     "Opportunità di espansione padel in Francia: ricerca capannoni ≥8,5 m a Parigi, Lione, Marsiglia e partnership locali.",
     "Espansione e Immobili Padel in Francia",
     "La Francia presenta una forte domanda non soddisfatta di campi indoor nei grandi poli urbani, con ottime prospettive di crescita."),
    ("mkt_de", "it", "Germania", "MERCATO GERMANIA", "Sviluppo Padel in Germania | Padelgree",
     "Apertura di club padel indoor in Germania (Monaco, Berlino, Amburgo): immobili logistici e partner finanziari.",
     "Sviluppo Club Padel Indoor in Germania",
     "La Germania combina alta capacità di spesa e bassa densità di campi, rendendo l'indoor un investimento ad alto potenziale."),
    ("mkt_no", "it", "Paesi Nordici", "MERCATO NORDICO", "M&A Padel Svezia & Nordici | Padelgree",
     "Acquisizioni e ristrutturazioni di impianti padel in Svezia, Norvegia e Danimarca a valutazioni interessanti.",
     "Acquisizioni Padel nei Paesi Nordici",
     "Il mercato nordico offre impianti di alta qualità acquisibili a multipli contenuti con canoni di locazione rinegoziati."),
    ("mkt_uk", "it", "Regno Unito", "MERCATO REGNO UNITO", "Sviluppo Padel nel Regno Unito | Padelgree",
     "Capannoni industriali nel Regno Unito (Londra, Manchester, Birmingham) e collaborazione con operatori britannici.",
     "Espansione Padel nel Regno Unito",
     "Il Regno Unito registra tra i ricavi per campo più alti d'Europa grazie a tariffe orarie elevate e forte domanda urbana."),
    ("mkt_us", "it", "Stati Uniti", "MERCATO STATI UNITI", "Espansione Padel negli Stati Uniti | Padelgree",
     "Progetti padel in Florida, Texas, New York e California: immobili commerciali, joint venture e capitali.",
     "Espansione Padel negli Stati Uniti",
     "Il mercato statunitense cresce rapidamente con club flagship ad alto scontrino medio e forte componente community."),
]


def build_money_and_markets() -> None:
    for (lang, rkey), cfg in MONEY_PAGES.items():
        render_money_or_market(lang, rkey, cfg)
    for rkey, lang, crumb, tag, title, desc, h1, intro in MARKETS_DATA:
        body_html = (
            f'<p>{escape(intro)}</p>'
            f'<p>{"Padelgree intervient en toute confidentialité auprès des propriétaires de clubs, foncières et chaînes en expansion." if lang == "fr" else "Padelgree opera in totale riservatezza al fianco di proprietari di circoli, operatori immobiliari e catene in espansione."}</p>'
        )
        cfg = {
            "crumb": crumb,
            "tag": tag,
            "title": title,
            "description": desc,
            "keywords": f"padel {crumb.lower()}, club padel {crumb.lower()}, padelgree",
            "h1": h1,
            "intro": intro,
            "body_html": body_html,
            "faqs": [
                ("Comment Padelgree opère-t-il sur ce marché ?" if lang == "fr" else "Come opera Padelgree su questo mercato?",
                 "Mises en relation directes off-market sous NDA avec honoraires uniquement au succès." if lang == "fr" else "Connessioni dirette off-market sotto NDA con compenso solo al closing."),
            ],
            "related": [
                ("Répertoire Chaînes" if lang == "fr" else "Directory Catene", ROUTES_4["franchises"][lang]),
                ("Calculateur Valorisation" if lang == "fr" else "Calcolatore Valutazione", ROUTES_4["calc_val"][lang]),
            ],
            "cta_title": f"Opérer sur le marché : {crumb}" if lang == "fr" else f"Operare sul mercato: {crumb}",
            "cta_desc": "Contact direct avec Javier Villoria." if lang == "fr" else "Contatto diretto con Javier Villoria.",
            "wa": f"{'Bonjour' if lang == 'fr' else 'Ciao'} Javier, je/ti contatto su Padelgree per il mercato {crumb}.",
        }
        render_money_or_market(lang, rkey, cfg)


# ── 3. CALCULATORS ───────────────────────────────────────────────────────────
def build_calculators() -> None:
    for lang in ("fr", "it"):
        is_fr = lang == "fr"
        # Valuation Calculator
        slug_v = ROUTES_4["calc_val"][lang].lstrip("/")
        canon_v = f"{SITE}/{slug_v}"
        title_v = "Calculateur Valorisation Club Padel | Padelgree" if is_fr else "Calcolatore Valutazione Club Padel | Padelgree"
        desc_v = (
            "Estimez gratuitement la valeur M&A de votre club de padel selon l'EBITDA, la durée du bail, le nombre de terrains et l'état des pistes."
            if is_fr else
            "Stima gratis il valore M&A del tuo club di padel in base a EBITDA, durata affitto, numero campi e stato delle strutture."
        )
        h1_v = "Calculateur de Valorisation de Club de Padel" if is_fr else "Calcolatore di Valutazione Club di Padel"
        head_v = build_head(lang=lang, title=title_v, description=desc_v, canonical=canon_v, **hrefs("calc_val"))
        header_v = build_header(lang, alternates=ROUTES_4["calc_val"])
        footer_v = build_footer(lang)
        body_v = f"""  <main class="w-full max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">
      <a href="/{lang}/" class="hover:text-slate-950 transition">{"Accueil" if is_fr else "Home"}</a><span>/</span>
      <span class="text-slate-900 font-bold">{"Calculateur Valorisation" if is_fr else "Calcolatore Valutazione"}</span>
    </nav>
    <div class="mb-8">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{"OUTIL GRATUIT M&A" if is_fr else "STRUMENTO GRATUITO M&A"}</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{h1_v}</h1>
      <p class="text-base text-slate-600 font-normal leading-relaxed">{desc_v}</p>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <div class="lg:col-span-7 bg-white border border-slate-300 rounded-2xl p-6 space-y-4">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="vc-courts" class="block text-xs font-bold text-slate-700 mb-1.5">{"Nombre de terrains" if is_fr else "Numero di campi"}</label>
            <input id="vc-courts" type="number" min="1" max="30" value="8" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950">
          </div>
          <div>
            <label for="vc-type" class="block text-xs font-bold text-slate-700 mb-1.5">{"Type de structure" if is_fr else "Tipologia impianto"}</label>
            <select id="vc-type" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="indoor">{"100 % Indoor (Bâtiment)" if is_fr else "100% Indoor (Capannone)"}</option>
              <option value="semi">{"Semi-couvert" if is_fr else "Copertura tensostruttura"}</option>
              <option value="outdoor">{"Outdoor" if is_fr else "Outdoor"}</option>
            </select>
          </div>
        </div>
        <div>
          <label for="vc-ebitda" class="block text-xs font-bold text-slate-700 mb-1.5">{"EBITDA annuel normalisé (€)" if is_fr else "EBITDA annuo normalizzato (€)"}</label>
          <input id="vc-ebitda" type="number" min="0" step="5000" value="180000" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950">
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="vc-lease" class="block text-xs font-bold text-slate-700 mb-1.5">{"Durée restante du bail" if is_fr else "Durata residua affitto"}</label>
            <select id="vc-lease" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="short">{"< 5 ans" if is_fr else "< 5 anni"}</option>
              <option value="mid" selected>{"5 à 9 ans" if is_fr else "5 - 9 anni"}</option>
              <option value="long">{"10+ ans" if is_fr else "10+ anni"}</option>
              <option value="freehold">{"Murs en propriété" if is_fr else "Immobile di proprietà"}</option>
            </select>
          </div>
          <div>
            <label for="vc-cond" class="block text-xs font-bold text-slate-700 mb-1.5">{"État des terrains" if is_fr else "Stato dei campi"}</label>
            <select id="vc-cond" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="new">{"Neufs (<2 ans)" if is_fr else "Nuovi (<2 anni)"}</option>
              <option value="good" selected>{"Bon état (2-5 ans)" if is_fr else "Buono stato (2-5 anni)"}</option>
              <option value="aged">{"Gazon/LED à rénover" if is_fr else "Da rinnovare (>5 anni)"}</option>
            </select>
          </div>
        </div>
      </div>
      <div class="lg:col-span-5 bg-slate-950 text-white rounded-2xl p-6 space-y-5 border border-slate-900">
        <div>
          <span class="text-[11px] font-mono uppercase tracking-widest text-slate-400 block mb-1">{"VALORISATION ESTIMÉE" if is_fr else "VALUTAZIONE STIMATA"}</span>
          <div id="vc-range" class="font-heading font-black text-2xl sm:text-3xl text-white tracking-tight">—</div>
        </div>
        <div class="grid grid-cols-2 gap-3 pt-4 border-t border-slate-800 text-xs">
          <div><span class="text-slate-400 block mb-0.5">{"Multiple" if is_fr else "Multiplo"}</span><span id="vc-mult" class="font-mono font-bold text-base text-white">—</span></div>
          <div><span class="text-slate-400 block mb-0.5">{"Plancher Actifs" if is_fr else "Valore Impianti"}</span><span id="vc-floor" class="font-mono font-bold text-base text-white">—</span></div>
        </div>
        <a id="vc-wa" href="https://wa.me/34680317486" target="_blank" rel="noopener" class="block w-full text-center px-5 py-3 rounded-full bg-white hover:bg-slate-200 text-slate-950 font-heading font-bold text-xs uppercase tracking-wider transition">
          {"Recevoir une analyse confidentielle" if is_fr else "Ricevi analisi riservata"} →
        </a>
      </div>
    </div>
  </main>
  <script>
    function fmtEur(n){{return Math.round(n).toLocaleString('fr-FR')+' €';}}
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
      document.getElementById('vc-wa').href='https://wa.me/34680317486?text='+encodeURIComponent(`Padelgree ({lang}): ${{c}} courts | EBITDA ${{e}}€ | Est ${{fmtEur(vLo)}}-${{fmtEur(vHi)}}`);
    }}
    ['vc-courts','vc-type','vc-ebitda','vc-lease','vc-cond'].forEach(id=>{{
      document.getElementById(id).addEventListener('input',recalcVal);
      document.getElementById(id).addEventListener('change',recalcVal);
    }});
    recalcVal();
  </script>"""
        write_page(f"{slug_v}index.html", head_v + "\n" + header_v + "\n" + body_v + "\n" + footer_v)

        # Warehouse Court Calculator
        slug_w = ROUTES_4["calc_wh"][lang].lstrip("/")
        canon_w = f"{SITE}/{slug_w}"
        title_w = "Calculateur Terrains Padel par Bâtiment | Padelgree" if is_fr else "Calcolatore Campi Padel per Capannone | Padelgree"
        desc_w = (
            "Calculez combien de terrains de padel rentrent dans votre bâtiment, la hauteur libre requise et le loyer cible."
            if is_fr else
            "Calcola quanti campi da padel entrano nel tuo capannone, l'altezza minima richiesta e il canone sostenibile."
        )
        h1_w = "Calculateur de Terrains par Bâtiment" if is_fr else "Calcolatore Campi per Capannone"
        head_w = build_head(lang=lang, title=title_w, description=desc_w, canonical=canon_w, **hrefs("calc_wh"))
        header_w = build_header(lang, alternates=ROUTES_4["calc_wh"])
        footer_w = build_footer(lang)
        body_w = f"""  <main class="w-full max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">
      <a href="/{lang}/" class="hover:text-slate-950 transition">{"Accueil" if is_fr else "Home"}</a><span>/</span>
      <span class="text-slate-900 font-bold">{"Calculateur Bâtiment" if is_fr else "Calcolatore Capannone"}</span>
    </nav>
    <div class="mb-8">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{"FAISABILITÉ IMMOBILIÈRE" if is_fr else "FATTIBILITÀ IMMOBILIARE"}</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{h1_w}</h1>
      <p class="text-base text-slate-600 font-normal leading-relaxed">{desc_w}</p>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <div class="lg:col-span-7 bg-white border border-slate-300 rounded-2xl p-6 space-y-4">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div><label for="wc-len" class="block text-xs font-bold text-slate-700 mb-1.5">{"Longueur (m)" if is_fr else "Lunghezza (m)"}</label><input id="wc-len" type="number" min="20" max="200" value="60" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950"></div>
          <div><label for="wc-wid" class="block text-xs font-bold text-slate-700 mb-1.5">{"Largeur (m)" if is_fr else "Larghezza (m)"}</label><input id="wc-wid" type="number" min="12" max="150" value="46" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950"></div>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div><label for="wc-h" class="block text-xs font-bold text-slate-700 mb-1.5">{"Hauteur libre (m)" if is_fr else "Altezza sotto trave (m)"}</label><input id="wc-h" type="number" step="0.5" min="5" max="20" value="9.5" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-bold text-slate-950"></div>
          <div><label for="wc-market" class="block text-xs font-bold text-slate-700 mb-1.5">{"Zone" if is_fr else "Zona"}</label>
            <select id="wc-market" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 text-sm font-medium text-slate-950">
              <option value="eu_high">{"Paris / Milan / Londres / Munich" if is_fr else "Milano / Roma / Parigi / Londra"}</option>
              <option value="es_prime">{"Grandes métropoles régionales" if is_fr else "Grandi città regionali"}</option>
            </select>
          </div>
        </div>
      </div>
      <div class="lg:col-span-5 bg-slate-950 text-white rounded-2xl p-6 space-y-5">
        <div class="grid grid-cols-2 gap-3">
          <div><span class="text-[11px] font-mono uppercase tracking-widest text-slate-400 block mb-1">{"Terrains Max" if is_fr else "Campi Max"}</span><div id="wc-courts" class="font-heading font-black text-3xl text-white">—</div></div>
          <div><span class="text-[11px] font-mono uppercase tracking-widest text-slate-400 block mb-1">{"Surface" if is_fr else "Superficie"}</span><div id="wc-sqm" class="font-heading font-black text-2xl text-white pt-1">—</div></div>
        </div>
        <div class="pt-4 border-t border-slate-800 space-y-2 text-xs">
          <div class="flex justify-between"><span class="text-slate-400">{"Hauteur :" if is_fr else "Altezza:"}</span><span id="wc-hstatus" class="font-bold text-white">—</span></div>
          <div class="flex justify-between"><span class="text-slate-400">{"Loyer cible :" if is_fr else "Canone stimato:"}</span><span id="wc-rent" class="font-mono font-bold text-white">—</span></div>
        </div>
        <a id="wc-wa" href="https://wa.me/34680317486" target="_blank" rel="noopener" class="block w-full text-center px-5 py-3 rounded-full bg-white hover:bg-slate-200 text-slate-950 font-heading font-bold text-xs uppercase tracking-wider transition">
          {"Proposer ce local aux opérateurs" if is_fr else "Proponi immobile agli operatori"} →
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
      const isFr={'true' if is_fr else 'false'};
      let hm=H<8?(isFr?'Insuffisante (<8m)':'Insufficiente (<8m)'):H<8.5?(isFr?'Minimum (8,0-8,5m)':'Minimo (8,0-8,5m)'):H<10?(isFr?'Optimale (8,5-10m)':'Ottimale (8,5-10m)'):(isFr?'Compétition (10m+)':'Tornei FIP (10m+)');
      const r=m==='eu_high'?[7,11]:[4.5,6.8];
      document.getElementById('wc-courts').innerText=c+(isFr?' terrains':' campi');
      document.getElementById('wc-sqm').innerText=sqm.toLocaleString('fr-FR')+' m²';
      document.getElementById('wc-hstatus').innerText=hm;
      document.getElementById('wc-rent').innerText=Math.round(sqm*r[0]).toLocaleString('fr-FR')+' – '+Math.round(sqm*r[1]).toLocaleString('fr-FR')+' €/mois';
      document.getElementById('wc-wa').href='https://wa.me/34680317486?text='+encodeURIComponent(`Padelgree ({lang}): ${{sqm}}m² (${{L}}x${{W}}m) H=${{H}}m -> ${{c}}`);
    }}
    ['wc-len','wc-wid','wc-h','wc-market'].forEach(id=>{{
      document.getElementById(id).addEventListener('input',recalcWarehouse);
      document.getElementById(id).addEventListener('change',recalcWarehouse);
    }});
    recalcWarehouse();
  </script>"""
        write_page(f"{slug_w}index.html", head_w + "\n" + header_w + "\n" + body_w + "\n" + footer_w)


# ── 4. BLOG HUB + 5 ARTICLES PER LANG ────────────────────────────────────────
BLOG_DATA = {
    "fr": [
        ("art_val", "M&A & VALORISATION", "6 min", "Valorisation d'un Club de Padel : Multiples EBITDA & Baux",
         "Comment les chaînes et fonds valorisent un club de padel en Europe : multiples 3,5x–5,5x EBITDA, durée du bail et plancher d'actifs.",
         "<p>Les clubs indoor sous bail commercial se négocient généralement entre <strong>3,5x et 5,5x l'EBITDA normalisé</strong> selon la durée restante du bail (idéalement 10–15 ans), le taux d'occupation en heures creuses et l'état des terrains panoramiques.</p>"),
        ("art_sell", "CESSION CONFIDENTIELLE", "5 min", "Pourquoi Vendre Votre Club de Padel 100 % Off-Market ?",
         "Évitez la fuite des adhérents et des coachs grâce au protocole de teaser aveugle et NDA mutuel de Padelgree.",
         "<p>Une annonce publique alerte immédiatement la concurrence locale et fragilise la fidélité des joueurs. Le processus off-market par teaser anonyme et preuve de fonds préalable protège intégralement la valeur de votre club.</p>"),
        ("art_wh", "IMMOBILIER & NORMES", "7 min", "Critères Techniques d'un Bâtiment Padel : Hauteur & Dalle",
         "Checklist complète pour locaux padel indoor : 8,5 m à 10,5 m de hauteur libre, trame 22×11,5 m, dalle béton et acoustique.",
         "<p>La hauteur libre sous poutre (≥8,5 m recommandés) et une trame de poteaux permettant d'implanter des modules de 22×11,5 m sans perte d'espace déterminent directement la rentabilité du projet.</p>"),
        ("art_unit", "UNIT ECONOMICS", "6 min", "Coût et Rentabilité d'un Club de Padel Indoor (8 Terrains)",
         "Analyse Capex, Opex, marge EBITDA (30–42 %) et temps de retour sur investissement pour un club indoor de 8 terrains.",
         "<p>Un club indoor de 8 terrains requiert environ 2 200 à 2 600 m² et génère, à 65–75 % d'occupation globale, un EBITDA annuel compris entre 180 k€ et 320 k€ selon le marché local et la marge F&amp;B.</p>"),
        ("art_dd", "DUE DILIGENCE", "6 min", "Checklist Due Diligence pour Acheter un Club de Padel",
         "Points juridiques, financiers et techniques à auditer avant de racheter un club de padel en Europe.",
         "<p>Avant tout closing, il convient de vérifier l'historique réel du logiciel de réservation (Playtomic, Gestion Sports, etc.), les clauses de cession du bail commercial, la conformité acoustique/ERP et l'âge du gazon synthétique.</p>"),
    ],
    "it": [
        ("art_val", "M&A & VALUTAZIONE", "6 min", "Valutazione Club di Padel: Multipli EBITDA e Affitti",
         "Come catene e fondi valutano un circolo padel in Europa: multipli 3,5x–5,5x EBITDA, durata locazione e valore impianti.",
         "<p>I club indoor in locazione trattano mediamente tra <strong>3,5x e 5,5x l'EBITDA normalizzato</strong> in funzione della durata residua del contratto (ideale 10–15 anni), della saturazione oraria e dello stato dei campi.</p>"),
        ("art_sell", "CESSIONE RISERVATA", "5 min", "Perché Vendere il Tuo Club di Padel 100% Off-Market",
         "Proteggi iscritti e maestri evitando annunci pubblici grazie al protocollo con teaser cieco e NDA reciproco.",
         "<p>Un annuncio pubblico genera incertezza tra soci e istruttori. Il processo riservato tramite teaser anonimo e pre-qualifica finanziaria tutela il valore aziendale fino al closing.</p>"),
        ("art_wh", "IMMOBILI & NORME", "7 min", "Requisiti Tecnici Capannoni Padel: Altezza e Soletta",
         "Checklist tecnica per padel indoor: altezza utile 8,5–10,5 m, maglia 22×11,5 m, portata soletta e acustica.",
         "<p>L'altezza libera sotto trave (≥8,5 m consigliati) e una maglia strutturale compatibile con moduli da 22×11,5 m sono i due fattori decisivi per la fattibilità tecnica di un impianto indoor.</p>"),
        ("art_unit", "UNIT ECONOMICS", "6 min", "Costo e Redditività di un Club Padel Indoor (8 Campi)",
         "Analisi Capex, Opex, margine EBITDA (30–42%) e payback period per un circolo indoor da 8 campi.",
         "<p>Un centro indoor da 8 campi richiede 2.200–2.600 m² coperti e, con un'occupazione media del 65–75%, genera un EBITDA annuo tra 180 k€ e 320 k€ includendo area ristoro e pro-shop.</p>"),
        ("art_dd", "DUE DILIGENCE", "6 min", "Checklist Due Diligence per Comprare un Club di Padel",
         "Verifiche legali, contabili e tecniche indispensabili prima di acquisire un circolo padel in Italia o Europa.",
         "<p>Prima del rogito è fondamentale verificare i log reali del gestionale prenotazioni, la cedibilità del contratto di locazione, le autorizzazioni comunali e lo stato di usura di manto e illuminazione.</p>"),
    ],
}


def build_blogs() -> None:
    for lang, articles in BLOG_DATA.items():
        is_fr = lang == "fr"
        cards = []
        for rkey, tag, read_t, title, desc, body_extra in articles:
            slug = ROUTES_4[rkey][lang].lstrip("/")
            canon = f"{SITE}/{slug}"
            head = build_head(lang=lang, title=f"{title} | Padelgree", description=desc, canonical=canon, og_type="article", **hrefs(rkey))
            header = build_header(lang, alternates=ROUTES_4[rkey])
            footer = build_footer(lang)
            body = f"""  <main class="w-full max-w-3xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <nav class="flex items-center gap-2 text-xs text-slate-400 mb-6 font-mono">
      <a href="/{lang}/" class="hover:text-slate-950 transition">{"Accueil" if is_fr else "Home"}</a><span>/</span>
      <a href="/{lang}/blog/" class="hover:text-slate-950 transition">Blog</a><span>/</span>
      <span class="text-slate-900 font-bold truncate">{escape(tag)}</span>
    </nav>
    <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{escape(tag)} · {escape(read_t)}</span>
    <h1 class="font-heading font-black text-3xl sm:text-4xl text-slate-950 tracking-tight leading-tight mb-4">{escape(title)}</h1>
    <p class="text-base text-slate-600 leading-relaxed mb-8">{escape(desc)}</p>
    <div class="prose max-w-none text-slate-800 text-sm sm:text-base leading-relaxed space-y-4">{body_extra}</div>
    {cta_box(lang, "Parler de votre projet" if is_fr else "Parla del tuo progetto", "Échange confidentiel direct avec Javier Villoria." if is_fr else "Confronto riservato con Javier Villoria.", f"{'Bonjour' if is_fr else 'Ciao'} Javier, je/ti contatto da Padelgree Blog.")}
  </main>"""
            write_page(f"{slug}index.html", head + "\n" + header + "\n" + body + "\n" + footer)
            cards.append(
                f'<a href="/{slug}" class="block bg-white border border-slate-200 hover:border-slate-950 rounded-2xl p-6 transition">'
                f'<span class="text-[11px] font-mono font-bold text-slate-400 uppercase">{escape(tag)} · {escape(read_t)}</span>'
                f'<h2 class="font-heading font-black text-lg text-slate-950 mt-1 mb-2">{escape(title)}</h2>'
                f'<p class="text-xs text-slate-600 leading-relaxed">{escape(desc)}</p>'
                f'</a>'
            )

        hub_slug = ROUTES_4["blog"][lang].lstrip("/")
        hub_title = "Blog M&A & Immobilier Padel | Padelgree" if is_fr else "Blog M&A & Real Estate Padel | Padelgree"
        hub_desc = "Guides techniques sur la valorisation, la cession off-market et l'immobilier padel en Europe." if is_fr else "Guide tecniche su valutazione, cessione off-market e capannoni per padel in Europa."
        head_h = build_head(lang=lang, title=hub_title, description=hub_desc, canonical=f"{SITE}/{hub_slug}", **hrefs("blog"))
        header_h = build_header(lang, alternates=ROUTES_4["blog"])
        footer_h = build_footer(lang)
        body_h = f"""  <main class="w-full max-w-5xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1">
    <h1 class="font-heading font-black text-3xl sm:text-4xl text-slate-950 mb-3">{"Guides Techniques Padel (FR)" if is_fr else "Guide Tecniche Padel (IT)"}</h1>
    <p class="text-base text-slate-600 mb-8">{escape(hub_desc)}</p>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-5">{"".join(cards)}</div>
  </main>"""
        write_page(f"{hub_slug}index.html", head_h + "\n" + header_h + "\n" + body_h + "\n" + footer_h)


def main() -> None:
    build_home("fr")
    build_home("it")
    build_money_and_markets()
    build_calculators()
    build_blogs()
    print("Built FR + IT pages for Padelgree (homes, money pages, markets, calculators, blogs)")


if __name__ == "__main__":
    main()
