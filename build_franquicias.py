#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Directorio de franquicias y cadenas de pádel de Padelgree (ES, EN, FR, IT).

Trasladado desde coolpadelstudios.com el 01/12/2026. Las URLs antiguas de
coolpadelstudios.com/franquicias-padel/... redirigen aquí.

Genera:
  /franquicias-padel/            /franquicias-padel/{id}/
  /en/padel-franchises/          /en/padel-franchises/{id}/
  /fr/franchises-padel/          /fr/franchises-padel/{id}/
  /it/franchising-padel/         /it/franchising-padel/{id}/

Textos 100 % estáticos (diccionarios en este archivo y en franquicias_i18n.py).
Cortafuegos: ni una mención a cámaras, llaveros ni Save my Play.

Uso: python build_franquicias.py   (después: python optimize_and_build.py o, como mínimo,
compile_static_css + build_pure_sitemap + inject_analytics)
"""
from __future__ import annotations

import json
import shutil
import sys
import urllib.parse
from collections import Counter
from html import escape
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from dataset_franquicias import FRANQUICIAS  # noqa: E402
from franquicias_i18n import COUNTRY_NAMES, MODELO_NAMES, PHRASE_MAPS  # noqa: E402

SITE = "https://padelgree.com"
LANGS = ("es", "en", "fr", "it", "de")
HUB_PATH = {
    "es": "/franquicias-padel/",
    "en": "/en/padel-franchises/",
    "fr": "/fr/franchises-padel/",
    "it": "/it/franchising-padel/",
    "de": "/de/padel-franchises/",
}
OG_LOCALE = {"es": "es_ES", "en": "en_US", "fr": "fr_FR", "it": "it_IT", "de": "de_DE"}
WA = "34680317486"

MODELO_NAMES = dict(MODELO_NAMES)
MODELO_NAMES.update({
    "Boutique & Ultra-Lujo": {"en": "Boutique & Ultra-Luxury", "fr": "Boutique & Ultra-Luxe", "it": "Boutique & Ultra-Lusso", "de": "Boutique & Ultra-Luxus"},
    "Red Corporativa Propia": {"en": "Corporate-Owned Network", "fr": "Réseau Corporatif Propre", "it": "Rete Aziendale Diretta", "de": "Eigenbetriebenes Netzwerk"},
    "Academia & Pro-Shop": {"en": "Academy & Pro-Shop", "fr": "Académie & Pro-Shop", "it": "Accademia & Pro-Shop", "de": "Akademie & Pro-Shop"},
    "Franquicia Llave en Mano": {"en": "Turnkey Franchise", "fr": "Franchise Clé en Main", "it": "Franchising Chiavi in Mano", "de": "Schlüsselfertiges Franchise"},
    "Club 100% Automatizado 24/7": {"en": "24/7 Fully Automated Club", "fr": "Club 100 % Automatisé 24/7", "it": "Club 100% Automatizzato 24/7", "de": "100 % Automatisierter 24/7-Club"},
})

T = {
    "es": {
        "home": "Inicio", "dir": "Franquicias de pádel",
        "contact": "Contactar",
        "hq": "Sede principal", "founders": "Promotores", "clubs": "Clubes / sedes", "courts": "Pistas",
        "software": "Software de reservas", "inv": "Inversión media", "model": "Modelo",
        "official": "Web oficial", "summary": "Resumen del operador",
        "sedes": "Sedes y complejos de referencia", "sedes_in": "Instalaciones en {ciudad}, {pais}",
        "sedes_extra": "+ {cnt} centros adicionales en la red.",
        "exp": "Modelo de expansión", "contract": "Tipo de contrato", "profile": "Perfil de club o nave",
        "fees": "Canon y royalties", "diff": "Diferencial competitivo",
        "tech": "Instalaciones", "t_courts": "Pistas y cubiertas", "t_soft": "Software y app",
        "t_auto": "Domótica y accesos", "t_rec": "Grabación y retransmisión", "t_hosp": "Hostelería y pro-shop",
        "peers": "Otras cadenas y franquicias de pádel", "peers_all": "Ver las {n} franquicias →",
        "faq": "Preguntas frecuentes",
        "q1": "¿Cuántos centros y pistas opera {nombre}?",
        "a1": "{nombre} cuenta con {num_clubs} y un parque estimado de {num_pistas} en {pais}.",
        "q2": "¿Qué software de reservas utiliza {nombre}?",
        "a2": "{nombre} gestiona sus pistas con {software}.",
        "q3": "¿Cómo presentar un club o una nave a {nombre}?",
        "a3": "Su perfil de expansión es: {perfil}. Si tu club o tu nave encaja, Padelgree prepara una presentación confidencial, sin anunciarlo en portales públicos.",
        "cta_h": "¿Tienes un club o una nave que encaje con {nombre}?",
        "cta_b": "Padelgree conecta de forma confidencial a dueños de clubes, propietarios de naves e inversores con cadenas en expansión. Cuéntanos tu caso y vemos si hay encaje.",
        "cta_wa": "Hola Javier, he visto la ficha de {nombre} en el directorio de franquicias de Padelgree y quiero comentarte un caso.",
        "wa_btn": "Hablar con Javier por WhatsApp",
        "services": "Servicios Padelgree",
        "updated": "Datos revisados en 2026. Fuente: webs oficiales y prensa sectorial.",
        "title": "{nombre} ({pais}) | Franquicia de Pádel",
        "title_short": "{nombre} ({pais}) | Pádel",
        "desc": "{nombre} ({pais}): {num_clubs}, {num_pistas}, reservas en {software}, modelo {modelo} e inversión para abrir un club de pádel.",
        # hub
        "hub_title": "Franquicias y Cadenas de Pádel ({n} Operadores) | Padelgree",
        "hub_desc": "Directorio y comparador de {n} cadenas y franquicias de pádel: requisitos de nave, inversión, royalties, software y modelos para inversores.",
        "hub_kicker": "Directorio 2026",
        "hub_h1": "Franquicias y cadenas de pádel",
        "hub_intro": "{n} operadores de {c} países. Sede, número de clubes y pistas, software, modelo de expansión e inversión media de cada uno. Útil si vas a vender tu club, alquilar una nave o invertir junto a una cadena.",
        "stat_ops": "operadores", "stat_countries": "países", "stat_fr": "franquicias y llave en mano",
        "search": "Buscar por nombre, ciudad o software", "all_countries": "Todos los países",
        "no_results": "Ningún operador coincide con la búsqueda.",
        "hub_cta_h": "¿Quieres vender tu club a una cadena o abrir con una franquicia?",
        "hub_cta_b": "Conocemos los criterios de compra y apertura de las principales cadenas. Te decimos con quién tiene sentido hablar y preparamos la presentación de forma confidencial.",
        "hub_cta_wa": "Hola Javier, he visto el directorio de franquicias de pádel de Padelgree y quiero comentarte un caso.",
        "hub_faq": [
            ("¿Cuántas franquicias y cadenas de pádel hay en el directorio?",
             "El directorio recoge {n} operadores de {c} países, con datos de sedes, pistas, software y modelo de expansión."),
            ("¿Qué país tiene más cadenas de pádel?",
             "{top_country} lidera el directorio con {top_n} operadores, seguido de {second_country} con {second_n}."),
            ("¿Cómo vender un club de pádel a una cadena?",
             "Las cadenas compran clubes que encajan con su perfil de pistas, ubicación y contrato de alquiler. Padelgree prepara un teaser anónimo y lo presenta solo a los operadores que encajan, sin publicarlo en portales."),
        ],
    },
    "en": {
        "home": "Home", "dir": "Padel franchises",
        "contact": "Contact",
        "hq": "Headquarters", "founders": "Founders", "clubs": "Clubs / sites", "courts": "Courts",
        "software": "Booking software", "inv": "Average investment", "model": "Model",
        "official": "Official website", "summary": "Operator overview",
        "sedes": "Flagship sites and complexes", "sedes_in": "Facilities in {ciudad}, {pais}",
        "sedes_extra": "+ {cnt} more sites in the network.",
        "exp": "Expansion model", "contract": "Contract type", "profile": "Ideal club or building",
        "fees": "Fees and royalties", "diff": "Competitive edge",
        "tech": "Facilities", "t_courts": "Courts and roofing", "t_soft": "Software and app",
        "t_auto": "Automation and access", "t_rec": "Recording and streaming", "t_hosp": "Hospitality and pro-shop",
        "peers": "Other padel club networks and franchises", "peers_all": "See all {n} franchises →",
        "faq": "Frequently asked questions",
        "q1": "How many sites and courts does {nombre} operate?",
        "a1": "{nombre} runs {num_clubs} with an estimated {num_pistas} in {pais}.",
        "q2": "Which booking software does {nombre} use?",
        "a2": "{nombre} manages its courts with {software}.",
        "q3": "How can I present a club or building to {nombre}?",
        "a3": "Their expansion profile: {perfil}. If your club or building fits, Padelgree prepares a confidential introduction, with no public listing.",
        "cta_h": "Do you own a club or building that fits {nombre}?",
        "cta_b": "Padelgree confidentially connects club owners, landlords and investors with expanding padel operators. Tell us about your case and we will check the fit.",
        "cta_wa": "Hi Javier, I saw {nombre} in the Padelgree franchise directory and would like to discuss a case.",
        "wa_btn": "Talk to Javier on WhatsApp",
        "services": "Padelgree services",
        "updated": "Data reviewed in 2026. Sources: official websites and trade press.",
        "title": "{nombre} ({pais}) | Padel Club Network & Franchise",
        "title_short": "{nombre} ({pais}) | Padel Network",
        "desc": "{nombre} ({pais}): {num_clubs}, {num_pistas}, booking with {software}, {modelo} model and investment to open a padel club.",
        "hub_title": "Padel Club Networks & Franchises Directory ({n} Operators)",
        "hub_desc": "Directory and side-by-side comparison of {n} padel club networks and franchises: facility criteria, investment, royalties and booking software.",
        "hub_kicker": "2026 Directory",
        "hub_h1": "Padel franchises and club networks",
        "hub_intro": "{n} operators across {c} countries. Headquarters, clubs and courts, software, expansion model and average investment for each one. Useful if you plan to sell your club, lease a building or invest alongside an operator.",
        "stat_ops": "operators", "stat_countries": "countries", "stat_fr": "franchises and turnkey",
        "search": "Search by name, city or software", "all_countries": "All countries",
        "no_results": "No operator matches your search.",
        "hub_cta_h": "Selling your club to an operator or opening with a franchise?",
        "hub_cta_b": "We know what the main padel operators look for when they buy or open clubs. We tell you who is worth talking to and handle the introduction confidentially.",
        "hub_cta_wa": "Hi Javier, I saw the Padelgree padel franchise directory and would like to discuss a case.",
        "hub_faq": [
            ("How many padel franchises and club networks are listed?",
             "The directory lists {n} operators across {c} countries, with data on sites, courts, software and expansion model."),
            ("Which country has the most padel club networks?",
             "{top_country} leads the directory with {top_n} operators, followed by {second_country} with {second_n}."),
            ("How do I sell a padel club to an operator?",
             "Operators buy clubs that match their court count, location and lease profile. Padelgree prepares an anonymous teaser and shows it only to operators that fit, with no public listing."),
        ],
    },
    "fr": {
        "home": "Accueil", "dir": "Franchises de padel",
        "contact": "Contact",
        "hq": "Siège", "founders": "Fondateurs", "clubs": "Clubs / sites", "courts": "Pistes",
        "software": "Logiciel de réservation", "inv": "Investissement moyen", "model": "Modèle",
        "official": "Site officiel", "summary": "Présentation de l'opérateur",
        "sedes": "Sites et complexes de référence", "sedes_in": "Installations à {ciudad}, {pais}",
        "sedes_extra": "+ {cnt} autres sites dans le réseau.",
        "exp": "Modèle d'expansion", "contract": "Type de contrat", "profile": "Club ou bâtiment idéal",
        "fees": "Droit d'entrée et royalties", "diff": "Avantage concurrentiel",
        "tech": "Installations", "t_courts": "Pistes et couvertures", "t_soft": "Logiciel et app",
        "t_auto": "Domotique et accès", "t_rec": "Captation et diffusion", "t_hosp": "Restauration et pro-shop",
        "peers": "Autres réseaux et franchises de padel", "peers_all": "Voir les {n} franchises →",
        "faq": "Questions fréquentes",
        "q1": "Combien de sites et de pistes exploite {nombre} ?",
        "a1": "{nombre} compte {num_clubs} et environ {num_pistas} en {pais}.",
        "q2": "Quel logiciel de réservation utilise {nombre} ?",
        "a2": "{nombre} gère ses pistes avec {software}.",
        "q3": "Comment présenter un club ou un bâtiment à {nombre} ?",
        "a3": "Son profil d'expansion : {perfil}. Si votre club ou votre bâtiment correspond, Padelgree prépare une mise en relation confidentielle, sans annonce publique.",
        "cta_h": "Votre club ou votre bâtiment correspond-il à {nombre} ?",
        "cta_b": "Padelgree met en relation, en toute confidentialité, propriétaires de clubs, bailleurs et investisseurs avec des réseaux de padel en expansion. Expliquez-nous votre cas et nous étudions l'adéquation.",
        "cta_wa": "Bonjour Javier, j'ai vu la fiche de {nombre} dans l'annuaire des franchises Padelgree et je souhaite vous parler d'un projet.",
        "wa_btn": "Parler à Javier sur WhatsApp",
        "services": "Services Padelgree (en anglais)",
        "updated": "Données vérifiées en 2026. Sources : sites officiels et presse spécialisée.",
        "title": "{nombre} ({pais}) | Réseau & Franchise de Padel",
        "title_short": "{nombre} ({pais}) | Padel Réseau",
        "desc": "{nombre} ({pais}) : {num_clubs}, {num_pistas}, réservations sur {software}, modèle {modelo} et investissement pour ouvrir un club de padel.",
        "hub_title": "Annuaire des Franchises et Réseaux de Padel ({n} Opérateurs)",
        "hub_desc": "Annuaire et comparateur de {n} réseaux et franchises de padel : critères d'implantation, investissement, royalties et logiciels de réservation.",
        "hub_kicker": "Annuaire 2026",
        "hub_h1": "Franchises et réseaux de clubs de padel",
        "hub_intro": "{n} opérateurs dans {c} pays. Siège, nombre de clubs et de pistes, logiciel, modèle d'expansion et investissement moyen de chacun. Utile pour vendre votre club, louer un bâtiment ou investir aux côtés d'un réseau.",
        "stat_ops": "opérateurs", "stat_countries": "pays", "stat_fr": "franchises et clé en main",
        "search": "Rechercher par nom, ville ou logiciel", "all_countries": "Tous les pays",
        "no_results": "Aucun opérateur ne correspond à la recherche.",
        "hub_cta_h": "Vendre votre club à un réseau ou ouvrir en franchise ?",
        "hub_cta_b": "Nous connaissons les critères d'achat et d'ouverture des principaux réseaux de padel. Nous vous disons avec qui il est utile de parler et préparons la mise en relation en toute confidentialité.",
        "hub_cta_wa": "Bonjour Javier, j'ai vu l'annuaire des franchises de padel Padelgree et je souhaite vous parler d'un projet.",
        "hub_faq": [
            ("Combien de franchises et réseaux de padel compte l'annuaire ?",
             "L'annuaire recense {n} opérateurs dans {c} pays, avec sites, pistes, logiciel et modèle d'expansion."),
            ("Quel pays compte le plus de réseaux de padel ?",
             "{top_country} arrive en tête avec {top_n} opérateurs, suivi de {second_country} avec {second_n}."),
            ("Comment vendre un club de padel à un réseau ?",
             "Les réseaux rachètent des clubs adaptés à leur nombre de pistes, leur localisation et leur bail. Padelgree prépare un teaser anonyme et ne le présente qu'aux opérateurs pertinents, sans annonce publique."),
        ],
    },
    "it": {
        "home": "Home", "dir": "Franchising padel",
        "contact": "Contatti",
        "hq": "Sede centrale", "founders": "Fondatori", "clubs": "Club / sedi", "courts": "Campi",
        "software": "Software di prenotazione", "inv": "Investimento medio", "model": "Modello",
        "official": "Sito ufficiale", "summary": "Profilo dell'operatore",
        "sedes": "Sedi e centri di riferimento", "sedes_in": "Strutture a {ciudad}, {pais}",
        "sedes_extra": "+ {cnt} altre sedi nella rete.",
        "exp": "Modello di espansione", "contract": "Tipo di contratto", "profile": "Club o capannone ideale",
        "fees": "Fee d'ingresso e royalties", "diff": "Vantaggio competitivo",
        "tech": "Strutture", "t_courts": "Campi e coperture", "t_soft": "Software e app",
        "t_auto": "Domotica e accessi", "t_rec": "Riprese e streaming", "t_hosp": "Ristorazione e pro-shop",
        "peers": "Altre catene e franchising di padel", "peers_all": "Vedi tutti i {n} franchising →",
        "faq": "Domande frequenti",
        "q1": "Quante sedi e campi gestisce {nombre}?",
        "a1": "{nombre} conta {num_clubs} e circa {num_pistas} in {pais}.",
        "q2": "Quale software di prenotazione usa {nombre}?",
        "a2": "{nombre} gestisce i suoi campi con {software}.",
        "q3": "Come presentare un club o un capannone a {nombre}?",
        "a3": "Il suo profilo di espansione: {perfil}. Se il tuo club o capannone è in linea, Padelgree prepara una presentazione riservata, senza annunci pubblici.",
        "cta_h": "Hai un club o un capannone adatto a {nombre}?",
        "cta_b": "Padelgree mette in contatto in modo riservato proprietari di club, proprietari di immobili e investitori con catene di padel in espansione. Raccontaci il tuo caso e valutiamo se c'è sintonia.",
        "cta_wa": "Ciao Javier, ho visto la scheda di {nombre} nella directory franchising di Padelgree e vorrei parlarti di un progetto.",
        "wa_btn": "Parla con Javier su WhatsApp",
        "services": "Servizi Padelgree (in inglese)",
        "updated": "Dati verificati nel 2026. Fonti: siti ufficiali e stampa di settore.",
        "title": "{nombre} ({pais}) | Rete & Franchigia di Padel",
        "title_short": "{nombre} ({pais}) | Padel Rete",
        "desc": "{nombre} ({pais}): {num_clubs}, {num_pistas}, prenotazioni con {software}, modello {modelo} e investimento per aprire un club di padel.",
        "hub_title": "Directory delle Franchigie e Catene di Padel ({n} Operatori)",
        "hub_desc": "Directory e confronto di {n} catene e franchigie di padel: requisiti delle strutture, investimenti, royalties e software gestionali.",
        "hub_kicker": "Directory 2026",
        "hub_h1": "Franchising e catene di club di padel",
        "hub_intro": "{n} operatori in {c} paesi. Sede, numero di club e campi, software, modello di espansione e investimento medio di ciascuno. Utile se vuoi vendere il tuo club, affittare un capannone o investire con una catena.",
        "stat_ops": "operatori", "stat_countries": "paesi", "stat_fr": "franchising e chiavi in mano",
        "search": "Cerca per nome, città o software", "all_countries": "Tutti i paesi",
        "no_results": "Nessun operatore corrisponde alla ricerca.",
        "hub_cta_h": "Vuoi vendere il tuo club a una catena o aprire in franchising?",
        "hub_cta_b": "Conosciamo i criteri di acquisto e apertura delle principali catene di padel. Ti diciamo con chi ha senso parlare e prepariamo la presentazione in modo riservato.",
        "hub_cta_wa": "Ciao Javier, ho visto la directory franchising padel di Padelgree e vorrei parlarti di un progetto.",
        "hub_faq": [
            ("Quanti franchising e catene di padel ci sono nella directory?",
             "La directory raccoglie {n} operatori in {c} paesi, con dati su sedi, campi, software e modello di espansione."),
            ("Quale paese ha più catene di padel?",
             "{top_country} guida la directory con {top_n} operatori, seguito da {second_country} con {second_n}."),
            ("Come vendere un club di padel a una catena?",
             "Le catene acquistano club in linea con il loro numero di campi, posizione e contratto d'affitto. Padelgree prepara un teaser anonimo e lo presenta solo agli operatori adatti, senza annunci pubblici."),
        ],
    },
    "de": {
        "home": "Start", "dir": "Padel-Franchises",
        "contact": "Kontakt",
        "hq": "Hauptsitz", "founders": "Gründer", "clubs": "Clubs / Standorte", "courts": "Courts",
        "software": "Buchungssoftware", "inv": "Durchschn. Investment", "model": "Modell",
        "official": "Offizielle Website", "summary": "Betreiberprofil",
        "sedes": "Referenzstandorte & Anlagen", "sedes_in": "Standorte in {ciudad}, {pais}",
        "sedes_extra": "+ {cnt} weitere Standorte im Netzwerk.",
        "exp": "Expansionsmodell", "contract": "Vertragsart", "profile": "Idealer Club oder Halle",
        "fees": "Eintrittsgebühr & Royalties", "diff": "Wettbewerbsvorteil",
        "tech": "Anlagen & Ausstattung", "t_courts": "Courts & Überdachung", "t_soft": "Software & App",
        "t_auto": "Automatisierung & Zutritt", "t_rec": "Kamera & Streaming", "t_hosp": "Gastronomie & Pro-Shop",
        "peers": "Weitere Padel-Ketten & Franchises", "peers_all": "Alle {n} Franchises ansehen →",
        "faq": "Häufige Fragen",
        "q1": "Wie viele Standorte und Courts betreibt {nombre}?",
        "a1": "{nombre} betreibt {num_clubs} mit geschätzt {num_pistas} in {pais}.",
        "q2": "Welche Buchungssoftware nutzt {nombre}?",
        "a2": "{nombre} verwaltet die Buchungen über {software}.",
        "q3": "Wie kann man {nombre} einen Club oder eine Halle vorstellen?",
        "a3": "Expansionsprofil: {perfil}. Passt Ihr Club oder Ihre Halle, bereitet Padelgree eine vertrauliche Vorstellung ohne öffentliche Inserate vor.",
        "cta_h": "Passt Ihr Club oder Ihre Halle zu {nombre}?",
        "cta_b": "Padelgree verbindet Clubeigentümer, Hallenbesitzer und Investoren diskret mit expandierenden Padel-Ketten. Schildern Sie uns Ihr Objekt für einen Abgleich.",
        "cta_wa": "Hallo Javier, ich habe {nombre} im Padelgree-Franchise-Verzeichnis gesehen und möchte einen Fall besprechen.",
        "wa_btn": "Mit Javier auf WhatsApp sprechen",
        "services": "Padelgree Services",
        "updated": "Daten geprüft 2026. Quellen: offizielle Websites und Fachpresse.",
        "title": "{nombre} ({pais}) | Padel-Kette & Franchise",
        "title_short": "{nombre} ({pais}) | Padel-Kette",
        "desc": "{nombre} ({pais}): {num_clubs}, {num_pistas}, Buchung über {software}, Modell {modelo} und Investment für einen Padel-Club.",
        "hub_title": "Verzeichnis der Padel-Ketten & Franchises ({n} Betreiber)",
        "hub_desc": "Verzeichnis und Vergleich von {n} Padel-Ketten und Franchises: Hallenanforderungen, Investment, Royalties und Buchungssoftware.",
        "hub_kicker": "Verzeichnis 2026",
        "hub_h1": "Padel-Franchises und Club-Ketten",
        "hub_intro": "{n} Betreiber in {c} Ländern. Hauptsitz, Clubs und Courts, Software, Expansionsmodell und durchschnittliches Investment. Ideal für Clubverkauf, Hallenvermietung oder Co-Investment.",
        "stat_ops": "Betreiber", "stat_countries": "Länder", "stat_fr": "Franchise & Turnkey",
        "search": "Nach Name, Stadt oder Software suchen", "all_countries": "Alle Länder",
        "no_results": "Kein Betreiber entspricht der Suche.",
        "hub_cta_h": "Club an eine Kette verkaufen oder im Franchise eröffnen?",
        "hub_cta_b": "Wir kennen die Einkaufs- und Standortkriterien der führenden Padel-Ketten, zeigen passende Partner und bereiten die vertrauliche Ansprache vor.",
        "hub_cta_wa": "Hallo Javier, ich habe das Padelgree Padel-Franchise-Verzeichnis gesehen und möchte ein Projekt besprechen.",
        "hub_faq": [
            ("Wie viele Padel-Franchises und Ketten sind im Verzeichnis?",
             "Das Verzeichnis umfasst {n} Betreiber aus {c} Ländern mit Daten zu Standorten, Courts, Software und Expansionsmodell."),
            ("Welches Land hat die meisten Padel-Ketten?",
             "{top_country} führt mit {top_n} Betreibern, gefolgt von {second_country} mit {second_n}."),
            ("Wie verkauft man einen Padel-Club an eine Kette?",
             "Ketten kaufen Clubs passend zu Court-Anzahl, Lage und Mietvertrag. Padelgree erstellt einen anonymen Teaser und spricht nur passende Betreiber vertraulich an."),
        ],
    },
}

SERVICES = {
    "es": [("/vender-club-padel/", "Vender club"), ("/comprar-club-padel/", "Comprar club"),
           ("/naves-para-padel/", "Naves para pádel"), ("/invertir-en-padel/", "Invertir en pádel"),
           ("/calculadora-valoracion-club-padel/", "Calculadora de valoración")],
    "en": [("/en/sell-padel-club/", "Sell a club"), ("/en/buy-padel-club/", "Buy a club"),
           ("/en/padel-warehouses/", "Padel warehouses"), ("/en/invest-in-padel/", "Invest in padel"),
           ("/en/padel-club-valuation-calculator/", "Valuation calculator")],
}
SERVICES["fr"] = [("/fr/vendre-club-padel/", "Vendre un club"), ("/fr/acheter-club-padel/", "Acheter un club"),
                  ("/fr/entrepots-padel/", "Bâtiments pour padel"), ("/fr/investir-dans-le-padel/", "Investir dans le padel"),
                  ("/fr/calculateur-valorisation-club-padel/", "Calculateur de valorisation")]
SERVICES["it"] = [("/it/vendere-club-padel/", "Vendere un club"), ("/it/comprare-club-padel/", "Comprare un club"),
                  ("/it/capannoni-padel/", "Capannoni per padel"), ("/it/investire-nel-padel/", "Investire nel padel"),
                  ("/it/calcolatore-valutazione-club-padel/", "Calcolatore di valutazione")]
SERVICES["de"] = [("/de/padel-club-verkaufen/", "Club verkaufen"), ("/de/padel-club-kaufen/", "Club kaufen"),
                  ("/de/padel-hallen/", "Padel-Hallen"), ("/de/in-padel-investieren/", "In Padel investieren"),
                  ("/de/padel-club-bewertungsrechner/", "Bewertungsrechner")]

HOME = {"es": "/", "en": "/en/", "fr": "/fr/", "it": "/it/", "de": "/de/"}
BLOG = {"es": "/blog/", "en": "/en/blog/", "fr": "/fr/blog/", "it": "/it/blog/", "de": "/de/blog/"}
LANG_LABEL = {"es": "ES", "en": "EN", "fr": "FR", "it": "IT", "de": "DE"}


def loc_country(pais: str, lang: str) -> str:
    return pais if lang == "es" else COUNTRY_NAMES.get(pais, {}).get(lang, pais)


def loc_modelo(modelo: str, lang: str) -> str:
    return modelo if lang == "es" else MODELO_NAMES.get(modelo, {}).get(lang, modelo)


def loc_phrase(text: str, lang: str) -> str:
    if not text or lang == "es":
        return text or ""
    return PHRASE_MAPS.get(lang, {}).get(text, text)


def clean(text: str) -> str:
    """Cortafuegos Padelgree / Save my Play: descarta textos que mencionen cámaras propias."""
    if not text:
        return ""
    low = text.lower()
    if "save my play" in low or "savemyplay" in low or "coolpadel" in low:
        return ""
    return text


def ficha_url(fid: str, lang: str) -> str:
    return f"{HUB_PATH[lang]}{fid}/"


def wa_link(msg: str) -> str:
    return f"https://wa.me/{WA}?text={urllib.parse.quote(msg)}"


def head(*, lang: str, title: str, desc: str, canonical: str, alternates: dict, schema: dict) -> str:
    alt = "\n".join(
        f'  <link rel="alternate" hreflang="{lg}" href="{SITE}{alternates[lg]}">' for lg in LANGS
    )
    og_img = f"{SITE}/assets/og/padelgree-{'es' if lang == 'es' else 'en'}.png"
    return f"""<!DOCTYPE html>
<html lang="{lang}" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <meta name="author" content="Javier Villoria">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">

  <link rel="icon" type="image/svg+xml" href="{SITE}/favicon.svg">
  <link rel="apple-touch-icon" href="{SITE}/favicon.svg">

  <link rel="canonical" href="{canonical}">
{alt}
  <link rel="alternate" hreflang="x-default" href="{SITE}{alternates['es']}">

  <link rel="alternate" type="text/markdown" href="{SITE}/llms.txt" title="LLMs.txt">
  <link rel="alternate" type="text/markdown" href="{SITE}/llms-full.txt" title="LLMs-Full.txt">

  <meta property="og:type" content="website">
  <meta property="og:locale" content="{OG_LOCALE[lang]}">
  <meta property="og:site_name" content="Padelgree">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(desc)}">
  <meta name="twitter:image" content="{og_img}">
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/padelgree.min.css">
</head>"""


def header(lang: str, alternates: dict) -> str:
    t = T[lang]
    pills = "".join(
        f'<a href="{alternates[lg]}" hreflang="{lg}" class="px-1.5 sm:px-2 py-0.5 sm:py-1 rounded-full text-[10px] sm:text-[11px] font-bold transition '
        + ("bg-slate-950 text-white" if lg == lang else "text-slate-600 hover:text-slate-950")
        + f'">{LANG_LABEL[lg]}</a>'
        for lg in LANGS
    )
    return f"""<body class="bg-white text-slate-900 font-sans font-medium antialiased selection:bg-slate-900 selection:text-white min-h-screen flex flex-col justify-between">
  <header class="fixed top-0 left-0 w-full z-50 bg-white/95 backdrop-blur-md border-b border-slate-200">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-14 sm:h-16 flex items-center justify-between gap-2">
      <a href="{HOME[lang]}" class="flex items-center">
        <span class="font-heading font-black text-lg sm:text-2xl tracking-wider text-slate-950">PADELGREE</span>
      </a>
      <div class="flex items-center gap-1.5 sm:gap-4">
        <a href="{BLOG[lang]}" class="hidden sm:inline-block text-xs font-heading font-bold text-slate-700 hover:text-slate-950 tracking-wider uppercase transition">Blog</a>
        <nav class="flex items-center gap-0.5 rounded-full border border-slate-300 p-0.5" aria-label="Language">{pills}</nav>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="hidden sm:inline-block px-3.5 py-1.5 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-heading font-bold text-xs uppercase tracking-wider transition">{t['contact']}</a>
      </div>
    </div>
  </header>
  <div class="h-14 sm:h-16 w-full" aria-hidden="true"></div>"""


def footer(lang: str) -> str:
    t = T[lang]
    links = [(HOME[lang], t["home"])] + SERVICES[lang] + [(HUB_PATH[lang], t["dir"]), (BLOG[lang], "Blog")]
    links_html = "<span>·</span>".join(
        f'<a href="{href}" class="hover:text-slate-950 transition">{escape(label)}</a>' for href, label in links
    )
    return f"""  <footer class="w-full border-t border-slate-200 bg-white py-8 mt-12">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
      <span class="font-heading font-bold text-slate-950">PADELGREE · The Confidential B2B Network for Padel Deals</span>
      <div class="flex flex-wrap items-center justify-center gap-x-2.5 gap-y-1">
        {links_html}
      </div>
    </div>
  </footer>
  <script src="https://unpkg.com/lucide@0.468.0/dist/umd/lucide.min.js" defer></script>
  <script>document.addEventListener('DOMContentLoaded', () => {{ if (window.lucide) lucide.createIcons(); }});</script>
</body>
</html>
"""


def cta(lang: str, heading: str, body: str, wa_msg: str) -> str:
    t = T[lang]
    return f"""    <section class="mt-12 bg-slate-50 border border-slate-300 rounded-2xl p-6 sm:p-8">
      <h2 class="font-heading font-black text-lg sm:text-xl text-slate-950 mb-2">{escape(heading)}</h2>
      <p class="text-xs sm:text-sm text-slate-600 mb-5 leading-relaxed font-normal">{escape(body)}</p>
      <div class="flex flex-col sm:flex-row gap-3">
        <a href="{wa_link(wa_msg)}" target="_blank" rel="noopener" class="px-5 py-2.5 rounded-full bg-slate-950 hover:bg-slate-800 text-white font-heading font-bold text-xs uppercase tracking-wider text-center transition">{escape(t['wa_btn'])}</a>
        <a href="mailto:javier@padelgree.com" class="px-5 py-2.5 rounded-full border border-slate-300 hover:border-slate-950 text-slate-950 font-heading font-bold text-xs uppercase tracking-wider text-center transition">javier@padelgree.com</a>
      </div>
    </section>"""


def faq_html(lang: str, items: list[tuple[str, str]]) -> str:
    rows = "\n".join(
        f"""      <details class="group border-b border-slate-200 py-4">
        <summary class="cursor-pointer font-heading font-bold text-sm sm:text-base text-slate-950">{escape(q)}</summary>
        <p class="mt-2 text-sm text-slate-600 font-normal leading-relaxed">{escape(a)}</p>
      </details>"""
        for q, a in items
    )
    return f"""    <section class="mt-12">
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-2">{escape(T[lang]['faq'])}</h2>
{rows}
    </section>"""


def faq_schema(items):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }


def breadcrumb_schema(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)
        ],
    }


def dl_rows(rows):
    return "\n".join(
        f"""        <div class="py-3 grid grid-cols-1 sm:grid-cols-3 gap-1 sm:gap-4">
          <dt class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase">{escape(k)}</dt>
          <dd class="sm:col-span-2 text-sm text-slate-800">{escape(v)}</dd>
        </div>"""
        for k, v in rows if v
    )


def localized_texts(f: dict, lang: str) -> tuple[str, str]:
    if lang == "es":
        return clean(f.get("tagline", "")), clean(f.get("resumen", ""))
    nombre = f["nombre"]
    pais = loc_country(f["pais"], lang)
    modelo = loc_modelo(f.get("modelo", "Cadena Multiclub"), lang).lower()
    clubs, pistas, ciudad = f.get("num_clubs", ""), f.get("num_pistas", ""), f.get("ciudad_sede", "")
    soft = f.get("software", "").split("/")[0].strip()
    if lang == "en":
        return (f"{modelo.capitalize()} operating {clubs} and {pistas} in {pais}.",
                f"{nombre} is a padel club network headquartered in {ciudad} ({pais}). It runs {clubs} with roughly {pistas} and uses {soft} for player bookings.")
    if lang == "fr":
        return (f"{modelo.capitalize()} exploitant {clubs} et {pistas} en {pais}.",
                f"{nombre} est un réseau de padel basé à {ciudad} ({pais}). Il exploite {clubs} avec environ {pistas} et utilise {soft} pour les réservations.")
    if lang == "de":
        return (f"{modelo} mit {clubs} und {pistas} in {pais}.",
                f"{nombre} ist ein Padel-Betreiber mit Sitz in {ciudad} ({pais}). Das Netzwerk betreibt {clubs} mit rund {pistas} und nutzt {soft} für Platzbuchungen.")
    return (f"{modelo.capitalize()} con {clubs} e {pistas} in {pais}.",
            f"{nombre} è una rete di padel con sede a {ciudad} ({pais}). Gestisce {clubs} con circa {pistas} e usa {soft} per le prenotazioni.")


def build_ficha(f: dict, lang: str) -> str:
    t = T[lang]
    fid, nombre = f["id"], f["nombre"]
    pais = loc_country(f["pais"], lang)
    modelo = loc_modelo(f.get("modelo", "Cadena Multiclub"), lang)
    clubs, pistas = f.get("num_clubs", ""), f.get("num_pistas", "")
    software = f.get("software", "")
    soft_short = software.split("/")[0].strip()
    ciudad = f.get("ciudad_sede", "")
    tech, exp = f.get("tecnologia_pistas", {}), f.get("modelo_expansion", {})
    perfil = loc_phrase(exp.get("perfil_club", ""), lang)
    tagline, resumen = localized_texts(f, lang)

    alternates = {lg: ficha_url(fid, lg) for lg in LANGS}
    canonical = SITE + alternates[lang]

    title = t["title"].format(nombre=nombre, pais=pais)
    if len(title) > 60:
        title = t["title_short"].format(nombre=nombre, pais=pais)
    if len(title) > 60:
        title = t["title_short"].format(nombre=nombre, pais=pais).replace(f" ({pais})", "")
    if len(title) > 60:
        title = title[:57].rstrip() + "..."
    desc = t["desc"].format(nombre=nombre, pais=pais, num_clubs=clubs, num_pistas=pistas, software=soft_short, modelo=modelo)
    if len(desc) > 155:
        desc = desc[:152].rsplit(" ", 1)[0] + "..."

    faqs = [
        (t["q1"].format(nombre=nombre), t["a1"].format(nombre=nombre, num_clubs=clubs, num_pistas=pistas, pais=pais)),
        (t["q2"].format(nombre=nombre), t["a2"].format(nombre=nombre, software=software)),
    ]
    if perfil:
        faqs.append((t["q3"].format(nombre=nombre), t["a3"].format(perfil=perfil)))

    org = {
        "@type": "SportsOrganization",
        "@id": canonical + "#organization",
        "name": nombre,
        "description": resumen or tagline,
        "url": f.get("web") or canonical,
        "address": {"@type": "PostalAddress", "addressLocality": ciudad, "addressCountry": f.get("pais_codigo", "")},
    }
    schema = {"@context": "https://schema.org", "@graph": [
        org,
        breadcrumb_schema([(t["home"], SITE + HOME[lang]), (t["dir"], SITE + HUB_PATH[lang]), (nombre, canonical)]),
        faq_schema(faqs),
    ]}

    # Sedes
    sub_clubs, sedes = f.get("sub_clubs") or [], f.get("sedes_principales") or []
    items = []
    entries = [(sc.get("nombre", ""), " · ".join(x for x in (sc.get("ciudad", ""), sc.get("pistas", "")) if x)) for sc in sub_clubs] \
        or [(s, "") for s in sedes]
    for name, sub in entries[:12]:
        q = urllib.parse.quote(f"{name} {sub} padel".strip())
        sub_html = f'<span class="block text-xs text-slate-500 font-normal">{escape(sub)}</span>' if sub else ""
        items.append(f"""        <li class="py-2.5 flex items-center justify-between gap-3">
          <span class="min-w-0"><span class="block text-sm text-slate-900 font-bold">{escape(name)}</span>{sub_html}</span>
          <a href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener nofollow" class="shrink-0 text-xs font-bold text-slate-500 hover:text-slate-950 underline underline-offset-2">Maps ↗</a>
        </li>""")
    if len(entries) > 12:
        items.append(f'        <li class="py-2.5 text-xs text-slate-500">{escape(t["sedes_extra"].format(cnt=len(entries) - 12))}</li>')
    if not items:
        items.append(f'        <li class="py-2.5 text-sm text-slate-700">{escape(t["sedes_in"].format(ciudad=ciudad, pais=pais))}</li>')
    sedes_html = "\n".join(items)

    exp_rows = dl_rows([
        (t["model"], modelo),
        (t["contract"], loc_phrase(exp.get("tipo_contrato", ""), lang)),
        (t["profile"], perfil),
        (t["fees"], loc_phrase(exp.get("canon_royalties", ""), lang)),
        (t["inv"], loc_phrase(exp.get("inversion_media", ""), lang)),
        (t["diff"], clean(loc_phrase(f.get("diferencial", ""), lang))),
    ])
    tech_rows = dl_rows([
        (t["t_courts"], loc_phrase(tech.get("pistas", ""), lang)),
        (t["t_soft"], loc_phrase(tech.get("software", ""), lang)),
        (t["t_auto"], loc_phrase(tech.get("domotica", ""), lang)),
        (t["t_rec"], clean(loc_phrase(tech.get("grabacion", ""), lang))),
        (t["t_hosp"], loc_phrase(tech.get("restauracion", ""), lang)),
    ])

    metrics = [(t["hq"], ciudad), (t["clubs"], clubs), (t["courts"], pistas), (t["software"], soft_short)]
    metrics_html = "\n".join(
        f"""        <div class="border border-slate-200 rounded-xl p-4">
          <span class="text-[10px] font-mono font-bold tracking-widest text-slate-400 uppercase block mb-1">{escape(k)}</span>
          <span class="text-sm font-heading font-bold text-slate-950 leading-snug block">{escape(v or '—')}</span>
        </div>"""
        for k, v in metrics
    )

    # Relacionadas: mismo país primero
    same = [x for x in FRANQUICIAS if x["id"] != fid and x["pais"] == f["pais"]]
    other = [x for x in FRANQUICIAS if x["id"] != fid and x["pais"] != f["pais"]]
    idx = next((i for i, x in enumerate(FRANQUICIAS) if x["id"] == fid), 0)
    pool = same + other
    peers = same[:6] if len(same) >= 6 else same + [other[(idx + k) % len(other)] for k in range(6 - len(same))]
    peers_html = "\n".join(
        f"""        <a href="{ficha_url(p['id'], lang)}" class="block border border-slate-200 hover:border-slate-950 rounded-xl p-4 transition">
          <span class="block font-heading font-bold text-sm text-slate-950">{escape(p.get('bandera', ''))} {escape(p['nombre'])}</span>
          <span class="block text-xs text-slate-500 font-normal mt-1">{escape(p.get('ciudad_sede', ''))} ({escape(loc_country(p['pais'], lang))}) · {escape(p.get('num_clubs', ''))}</span>
        </a>"""
        for p in peers if pool
    )

    services_html = "".join(
        f'<a href="{href}" class="px-4 py-2 rounded-xl border border-slate-200 hover:border-slate-950 bg-white text-xs font-bold text-slate-900 transition">{escape(label)}</a>'
        for href, label in SERVICES[lang]
    )

    web = f.get("web", "")
    web_btn = (
        f'<a href="{escape(web)}" target="_blank" rel="noopener nofollow" class="inline-block px-4 py-2 rounded-full border border-slate-300 hover:border-slate-950 text-xs font-bold text-slate-900 transition">{escape(t["official"])} ↗</a>'
        if web else ""
    )

    body = f"""
  <main class="max-w-4xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1 w-full">
    <nav class="flex flex-wrap items-center gap-2 text-xs text-slate-400 mb-6 font-mono" aria-label="Breadcrumb">
      <a href="{HOME[lang]}" class="hover:text-slate-950">{escape(t['home'])}</a><span>/</span>
      <a href="{HUB_PATH[lang]}" class="hover:text-slate-950">{escape(t['dir'])}</a><span>/</span>
      <span class="text-slate-900 font-bold truncate">{escape(nombre)}</span>
    </nav>

    <header class="mb-8">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{escape(f.get('bandera', ''))} {escape(pais)} · {escape(modelo)}</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{escape(nombre)}</h1>
      <p class="text-base sm:text-lg text-slate-600 font-normal leading-relaxed">{escape(tagline)}</p>
    </header>

    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-8">
{metrics_html}
    </div>

    <section class="mb-10">
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-3">{escape(t['summary'])}</h2>
      <p class="text-sm sm:text-base text-slate-700 font-normal leading-relaxed mb-4">{escape(resumen)}</p>
      <p class="text-xs text-slate-500 mb-4">{escape(t['founders'])}: <strong class="text-slate-800">{escape(f.get('fundadores', ''))}</strong></p>
      {web_btn}
    </section>

    <section class="mb-10">
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-3">{escape(t['exp'])}</h2>
      <dl class="divide-y divide-slate-100 border-y border-slate-200">
{exp_rows}
      </dl>
    </section>

    <section class="mb-10">
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-3">{escape(t['sedes'])}</h2>
      <ul class="divide-y divide-slate-100 border-y border-slate-200">
{sedes_html}
      </ul>
    </section>

    <section class="mb-10">
      <h2 class="font-heading font-black text-xl sm:text-2xl text-slate-950 mb-3">{escape(t['tech'])}</h2>
      <dl class="divide-y divide-slate-100 border-y border-slate-200">
{tech_rows}
      </dl>
    </section>

{cta(lang, t['cta_h'].format(nombre=nombre), t['cta_b'], t['cta_wa'].format(nombre=nombre))}

{faq_html(lang, faqs)}

    <section class="mt-12">
      <div class="flex items-end justify-between gap-4 mb-4">
        <h2 class="font-heading font-black text-lg sm:text-xl text-slate-950">{escape(t['peers'])}</h2>
        <a href="{HUB_PATH[lang]}" class="shrink-0 text-xs font-bold text-slate-600 hover:text-slate-950">{escape(t['peers_all'].format(n=len(FRANQUICIAS)))}</a>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
{peers_html}
      </div>
    </section>

    <section class="mt-10 pt-8 border-t border-slate-200">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-3">{escape(t['services'])}</span>
      <div class="flex flex-wrap gap-2.5">{services_html}</div>
      <p class="mt-6 text-xs text-slate-400">{escape(t['updated'])}</p>
    </section>
  </main>
"""
    return head(lang=lang, title=title, desc=desc, canonical=canonical, alternates=alternates, schema=schema) \
        + "\n" + header(lang, alternates) + body + footer(lang)


def build_hub(lang: str) -> str:
    t = T[lang]
    n = len(FRANQUICIAS)
    by_country = Counter(f["pais"] for f in FRANQUICIAS)
    ranked = by_country.most_common()
    c = len(by_country)
    n_fr = sum(1 for f in FRANQUICIAS if f.get("tipo_categoria") in ("franquicia",) or "Franquicia" in f.get("modelo", ""))
    alternates = dict(HUB_PATH)
    canonical = SITE + HUB_PATH[lang]
    title = t["hub_title"].format(n=n)
    desc = t["hub_desc"].format(n=n)

    faqs = [
        (q.format(n=n, c=c), a.format(n=n, c=c,
                                      top_country=loc_country(ranked[0][0], lang), top_n=ranked[0][1],
                                      second_country=loc_country(ranked[1][0], lang), second_n=ranked[1][1]))
        for q, a in t["hub_faq"]
    ]

    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": canonical + "#page", "name": title, "description": desc, "url": canonical,
         "inLanguage": lang,
         "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": f["nombre"], "url": SITE + ficha_url(f["id"], lang)}
             for i, f in enumerate(FRANQUICIAS)]}},
        breadcrumb_schema([(t["home"], SITE + HOME[lang]), (t["dir"], canonical)]),
        faq_schema(faqs),
    ]}

    options = "".join(
        f'<option value="{escape(p)}">{escape(loc_country(p, lang))} ({k})</option>' for p, k in ranked
    )

    groups = []
    for pais, k in ranked:
        cards = []
        for f in sorted((x for x in FRANQUICIAS if x["pais"] == pais), key=lambda x: x["nombre"].lower()):
            soft = f.get("software", "").split("/")[0].strip()
            search = " ".join([f["nombre"], f.get("ciudad_sede", ""), soft, loc_country(pais, lang)]).lower()
            cards.append(f"""          <a href="{ficha_url(f['id'], lang)}" data-q="{escape(search)}" class="fr-card block border border-slate-200 hover:border-slate-950 rounded-xl p-4 transition">
            <span class="block font-heading font-bold text-sm text-slate-950">{escape(f['nombre'])}</span>
            <span class="block text-xs text-slate-500 font-normal mt-1">{escape(f.get('ciudad_sede', ''))}</span>
            <span class="block text-xs text-slate-700 mt-2">{escape(f.get('num_clubs', ''))} · {escape(f.get('num_pistas', ''))} · {escape(soft)}</span>
          </a>""")
        groups.append(f"""      <section class="fr-group mb-10" data-country="{escape(pais)}">
        <h2 class="font-heading font-black text-lg sm:text-xl text-slate-950 mb-3">{escape(by_flag(pais))} {escape(loc_country(pais, lang))} <span class="text-slate-400 font-bold text-sm">({k})</span></h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
{chr(10).join(cards)}
        </div>
      </section>""")

    stats = [(n, t["stat_ops"]), (c, t["stat_countries"]), (n_fr, t["stat_fr"])]
    stats_html = "".join(
        f'<div class="border border-slate-200 rounded-xl p-4"><span class="block font-heading font-black text-2xl sm:text-3xl text-slate-950">{v}</span><span class="block text-xs text-slate-500 mt-1">{escape(lbl)}</span></div>'
        for v, lbl in stats
    )

    body = f"""
  <main class="max-w-6xl mx-auto px-4 sm:px-6 py-10 sm:py-14 flex-1 w-full">
    <nav class="flex flex-wrap items-center gap-2 text-xs text-slate-400 mb-6 font-mono" aria-label="Breadcrumb">
      <a href="{HOME[lang]}" class="hover:text-slate-950">{escape(t['home'])}</a><span>/</span>
      <span class="text-slate-900 font-bold">{escape(t['dir'])}</span>
    </nav>
    <header class="mb-8 max-w-3xl">
      <span class="text-xs font-mono font-bold tracking-widest text-slate-400 uppercase block mb-2">{escape(t['hub_kicker'])}</span>
      <h1 class="font-heading font-black text-3xl sm:text-4xl lg:text-5xl text-slate-950 tracking-tight leading-tight mb-4">{escape(t['hub_h1'])}</h1>
      <p class="text-base sm:text-lg text-slate-600 font-normal leading-relaxed">{escape(t['hub_intro'].format(n=n, c=c))}</p>
    </header>

    <div class="grid grid-cols-3 gap-3 mb-8 max-w-3xl">{stats_html}</div>

    <div class="flex flex-col sm:flex-row gap-3 mb-8">
      <input id="fr-search" type="search" placeholder="{escape(t['search'])}" aria-label="{escape(t['search'])}" class="flex-1 px-4 py-2.5 rounded-xl border border-slate-300 focus:border-slate-950 focus:outline-none text-sm">
      <select id="fr-country" aria-label="{escape(t['all_countries'])}" class="px-4 py-2.5 rounded-xl border border-slate-300 focus:border-slate-950 focus:outline-none text-sm bg-white">
        <option value="">{escape(t['all_countries'])}</option>{options}
      </select>
    </div>
    <p id="fr-empty" class="hidden text-sm text-slate-500 mb-8">{escape(t['no_results'])}</p>

{chr(10).join(groups)}

    <div class="max-w-4xl">
{cta(lang, t['hub_cta_h'], t['hub_cta_b'], t['hub_cta_wa'])}

{faq_html(lang, faqs)}
    </div>
  </main>
  <script>
    (function () {{
      var q = document.getElementById('fr-search'), s = document.getElementById('fr-country'), e = document.getElementById('fr-empty');
      function run() {{
        var term = (q.value || '').toLowerCase().trim(), c = s.value, shown = 0;
        document.querySelectorAll('.fr-group').forEach(function (g) {{
          var okC = !c || g.getAttribute('data-country') === c, vis = 0;
          g.querySelectorAll('.fr-card').forEach(function (a) {{
            var ok = okC && (!term || a.getAttribute('data-q').indexOf(term) !== -1);
            a.style.display = ok ? '' : 'none'; if (ok) vis++;
          }});
          g.style.display = vis ? '' : 'none'; shown += vis;
        }});
        e.classList.toggle('hidden', shown > 0);
      }}
      q.addEventListener('input', run); s.addEventListener('change', run);
    }})();
  </script>
"""
    return head(lang=lang, title=title, desc=desc, canonical=canonical, alternates=alternates, schema=schema) \
        + "\n" + header(lang, alternates) + body + footer(lang)


_FLAGS = {f["pais"]: f.get("bandera", "") for f in FRANQUICIAS}


def by_flag(pais: str) -> str:
    return _FLAGS.get(pais, "")


# Fichas fusionadas con otra: la dirección antigua lleva a la que se quedó.
# CoolPadel también manda aquí las suyas (/franquicias-padel/<id>/), así que sin puente acaban en 404.
FUSIONADAS = {
    "padelshot-france": "padelshot",
    "taktika-padel-california": "taktika-padel",
    "park-padel-california": "park-padel",
}


def escribir_fusionadas():
    for lang in LANGS:
        for viejo, nuevo in FUSIONADAS.items():
            url = f"{SITE}{HUB_PATH[lang]}{nuevo}/"
            d = ROOT / HUB_PATH[lang].strip("/") / viejo
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(
                f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n  <meta charset="UTF-8">\n  <title>Padelgree</title>\n'
                f'  <link rel="canonical" href="{url}">\n  <meta http-equiv="refresh" content="0; url={url}">\n'
                f'  <script>location.replace("{url}");</script>\n</head>\n<body>\n  <p><a href="{url}">{url}</a></p>\n</body>\n</html>\n',
                encoding="utf-8")


def main():
    total = 0
    for lang in LANGS:
        hub_dir = ROOT / HUB_PATH[lang].strip("/")
        if hub_dir.exists():
            shutil.rmtree(hub_dir)
        hub_dir.mkdir(parents=True)
        (hub_dir / "index.html").write_text(build_hub(lang), encoding="utf-8")
        total += 1
        for f in FRANQUICIAS:
            d = hub_dir / f["id"]
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(build_ficha(f, lang), encoding="utf-8")
            total += 1
    escribir_fusionadas()
    print(f"Franquicias Padelgree: {total} páginas ({len(FRANQUICIAS)} fichas x {len(LANGS)} idiomas + {len(LANGS)} hubs)")


if __name__ == "__main__":
    main()
