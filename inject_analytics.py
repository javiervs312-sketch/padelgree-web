#!/usr/bin/env python3
"""
Inserta (o actualiza) la etiqueta de Google Analytics 4 de padelgree.com en todas las paginas HTML.
Propiedad GA4 propia "Padelgree" (separada de CoolPadel). Idempotente: se puede ejecutar siempre.

Ademas del page_view, envia el evento 'generate_lead' al pulsar WhatsApp, email o telefono.

Uso: python inject_analytics.py
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
GA_ID = "G-GSVLZCNDME"

START = "<!-- GA4 padelgree:start -->"
END = "<!-- GA4 padelgree:end -->"
SNIPPET = f"""  {START}
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{GA_ID}');
    document.addEventListener('click', function (e) {{
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      var h = a.getAttribute('href') || '';
      var m = /wa\\.me|whatsapp/i.test(h) ? 'whatsapp' : /^mailto:/i.test(h) ? 'email' : /^tel:/i.test(h) ? 'phone' : '';
      if (m) gtag('event', 'generate_lead', {{ method: m, page_path: location.pathname }});
    }});
  </script>
  {END}
"""


def inject(html: str) -> str:
    html = re.sub(re.escape("  " + START) + r".*?" + re.escape(END) + r"\n", "", html, flags=re.S)
    return re.sub(r"(<head[^>]*>\n?)", lambda m: m.group(1) + SNIPPET, html, count=1)


def main():
    n = 0
    for f in sorted(ROOT.rglob("*.html")):
        if any(p.startswith((".", "_")) or p == "node_modules" for p in f.relative_to(ROOT).parts):
            continue
        old = f.read_text(encoding="utf-8")
        new = inject(old)
        if new != old:
            f.write_text(new, encoding="utf-8", newline="")
            n += 1
    print(f"GA4 {GA_ID}: {n} paginas actualizadas")


if __name__ == "__main__":
    main()
