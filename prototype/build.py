"""Build the Zanglust prototype pages from src/*.html with one shared shell.

Each src file starts with three comment lines:
  <!-- title: ... -->
  <!-- desc: ... -->
  <!-- nav: <key of the active menu item, or nothing> -->
followed by the content of <main>.

Run:  python3 build.py
Writes one .html per src file next to this script, plus:
- zanglust-prototype.html: a single file with every page, the styles and the
  photos inside, that opens by double-clicking (pages switch with #page links);
- artifact/: the same single page with the photos and the heading font as files
  beside it, for a private claude.ai link the board can open.
"""
import base64
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
TICKETS = "https://shop.stamhoofd.be/sprong-nieuwjaarsconcert"

NAV = [
    ("concerten", "concerten.html", "Concerten"),
    ("over", "over.html", "Over Zanglust"),
    ("meedoen", "meedoen.html", "Meedoen"),
    ("steun", "steun.html", "Steun"),
    ("kijk", "kijk-en-luister.html", "Kijk en luister"),
    ("contact", "contact.html", "Contact"),
    ("leden", "index.html#leden", "Leden"),
]

HEAD = """<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://api.fontshare.com/v2/css?f[]=boska@500&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">Naar de inhoud</a>
"""


def nav(active):
    def links():
        out = []
        for key, href, label in NAV:
            cur = ' aria-current="page"' if key == active else ""
            out.append(f'        <a href="{href}"{cur}>{label}</a>')
        return "\n".join(out)

    return f"""
<header class="nav">
  <div class="container nav__inner">
    <a class="wordmark" href="index.html" aria-label="Zanglust, naar de start">Zanglust</a>
    <nav class="nav__links" aria-label="Hoofdmenu">
{links()}
    </nav>
    <a class="btn btn--primary nav__cta" href="{TICKETS}">Tickets</a>
    <details class="nav__menu">
      <summary>Menu</summary>
      <nav aria-label="Menu op kleine schermen">
{links()}
      </nav>
    </details>
  </div>
</header>
"""


FOOTER = """
<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <p class="footer__close">Tot in de zaal.</p>
      <p class="jubilee"><span class="jubilee__num">100</span><span class="jubilee__txt">jaar Zanglust<br>1927 tot 2027</span></p>
    </div>
    <div class="footer__cols">
      <address>Koninklijk Koor &amp; Orkest Zanglust vzw<br>Luxemburglaan 19, 8700 Tielt<br><a href="mailto:info@zanglust.be">info@zanglust.be</a><br>Tickets en info: <a href="tel:+3251699234">051 69 92 34</a></address>
      <ul>
        <li><a href="concerten.html">Concerten</a></li>
        <li><a href="geschiedenis.html">Honderd jaar geschiedenis</a></li>
        <li><a href="steun.html">Steun Zanglust</a></li>
        <li><a href="kijk-en-luister.html">Kijk en luister</a></li>
        <li><a href="contact.html">Contact en nieuwsbrief</a></li>
        <li><a href="https://zanglust.be/wp-content/uploads/2026/10/Zanglust-Privacyverklaring-V2.0-2027-10-27.pdf">Privacyverklaring</a></li>
        <li><a href="https://www.zanglust.be/cookieverklaring">Cookieverklaring</a></li>
      </ul>
      <p class="footer__legal">Ondernemingsnummer 0556 992 905</p>
    </div>
    <p class="footer__credits" data-credits>Foto’s: Zanglust, <span class="fill" data-fill="fotograaf">naam fotograaf volgt</span>. Affiche Sprong: Zanglust. Tijdelijk beeld bij de lentevoorstelling: <a href="https://commons.wikimedia.org/wiki/File:Don_Quijote_in_Teatro_Teresa_Carre%C3%B1o.jpg">Wilfredor</a> (CC0), Wikimedia Commons.</p>
  </div>
</footer>
"""

SCRIPT = """
<script>window.hallmarkSlots = (m) => { for (const [k, v] of Object.entries(m)) { const s = document.querySelector(`[data-slot="${k}"]`); if (!s) continue; const im = new Image(); im.src = typeof v === 'string' ? v : v.src; im.alt = (typeof v === 'object' && v.alt) || s.dataset.alt || ''; s.querySelectorAll(':scope > img').forEach((o) => o.remove()); s.prepend(im); } };
document.querySelectorAll('[data-slot] img').forEach((i) => { if (i.complete && !i.naturalWidth) i.remove(); else i.addEventListener('error', () => i.remove(), { once: true }); });
document.querySelectorAll('form[data-endpoint]').forEach((form) => {
  const help = form.querySelector('[aria-live]');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const bad = [...form.querySelectorAll('input, textarea')].filter((f) => { const ok = f.checkValidity(); f.toggleAttribute('aria-invalid', !ok); if (!ok) f.setAttribute('aria-describedby', help.id); return !ok; });
    if (bad.length) { help.textContent = 'Vul je naam, een geldig e-mailadres (naam@voorbeeld.be) en je bericht in.'; bad[0].focus(); return; }
    if (!form.dataset.endpoint) { help.textContent = 'Er is niets verstuurd: dit formulier is nog niet gekoppeld. Mail ons intussen op info@zanglust.be.'; return; }
    fetch(form.dataset.endpoint, { method: 'POST', body: new FormData(form) })
      .then((r) => { help.textContent = r.ok ? 'Bedankt, je bericht is verstuurd. We antwoorden op ' + form.email.value.trim() + '.' : 'Dat lukte niet. Probeer het over een minuut opnieuw.'; })
      .catch(() => { help.textContent = 'Dat lukte niet. Probeer het over een minuut opnieuw.'; });
  });
});</script>
</body>
</html>
"""

# In the single file every page sits in its own <div data-page>; this shows one at a time.
ROUTER = """
<script>(() => {
  const pages = [...document.querySelectorAll('[data-page]')];
  const show = () => {
    const [name, frag] = decodeURIComponent(location.hash.slice(1)).split('--');
    const page = pages.find((p) => p.dataset.page === name) || pages[0];
    pages.forEach((p) => { p.hidden = p !== page; });
    document.querySelectorAll('.nav a').forEach((a) => { if (page.dataset.navHref && a.getAttribute('href') === page.dataset.navHref) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    const menu = document.querySelector('.nav__menu'); if (menu) menu.open = false;
    document.title = page.dataset.title;
    const target = frag && page.querySelector('#' + CSS.escape(frag));
    if (target) target.scrollIntoView(); else window.scrollTo(0, 0);
  };
  addEventListener('hashchange', show);
  show();
})();</script>
"""


SPONSORS = [
    ("vulkoprin", "Vulkoprin"),
    ("temmerman", "Temmerman"),
    ("versele-bosbouw", "Versele Bosbouw"),
    ("houten-terrassen", "Houten Terrassen"),
    ("arbotiek", "Arbotiek"),
    ("proatwork", "ProAtWork"),
    ("meibloem", "Meibloem"),
    ("lafaut-immogroep", "Lafaut Immogroep"),
    ("me-to-you", "Me To You"),
    ("paul-eelbode", "Paul Eelbode"),
]


def sponsors(heading="Met de steun van", link=True):
    tiles = "\n".join(
        f'      <li><figure class="sponsor" data-slot="sponsor-{key}" data-alt="Logo van {name}">{name}</figure></li>'
        for key, name in SPONSORS
    )
    more = '\n      <a class="link" href="steun.html#sponsor-worden">Sponsor worden</a>' if link else ""
    return f"""<section class="sponsors" id="sponsors">
  <div class="container">
    <div class="split-head">
      <h2>{heading}</h2>{more}
    </div>
    <ul class="sponsors__grid">
{tiles}
    </ul>
  </div>
</section>"""


def form(prefix):
    return f"""<form class="form well" data-endpoint="" novalidate>
      <div class="field"><label for="{prefix}-name">Naam</label><input id="{prefix}-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="{prefix}-email">E-mailadres</label><input id="{prefix}-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="{prefix}-topic">Waarover gaat het?</label>
        <select id="{prefix}-topic" name="topic">
          <option>Lid worden of eens meerepeteren</option>
          <option>Tickets en concerten</option>
          <option>Sponsoring en samenwerking</option>
          <option>Iets anders</option>
        </select></div>
      <div class="field"><label for="{prefix}-msg">Je bericht</label><textarea id="{prefix}-msg" name="message" rows="5" required></textarea></div>
      <button class="btn btn--ghost" type="submit">Verstuur je bericht</button>
      <p class="form__help" id="{prefix}-help" aria-live="polite"></p>
    </form>"""


PARTIALS = {
    "sponsors": lambda: sponsors(),
    "sponsors-steun": lambda: sponsors("Zij steunen Zanglust al", link=False),
    "form-home": lambda: form("c"),
    "form-contact": lambda: form("k"),
}


BANNER = """<p class="proto-banner">Ontwerpvoorstel voor de nieuwe website van Zanglust, december 2026. Dit is niet de officiële site: concerten, tickets en info staan op <a href="https://www.zanglust.be/">zanglust.be</a>.</p>
"""

BOSKA = """@font-face { font-family: "Boska"; src: url("fonts/boska-500.woff2") format("woff2"); font-weight: 500; font-style: normal; font-display: swap; }
"""

SEARCH = """<meta name="claude:search" content="Ontwerpvoorstel voor een nieuwe website van een koor en symfonisch orkest uit Tielt dat honderd jaar bestaat. Je bladert door een homepage met een concertaffiche en pagina's over concerten, geschiedenis, dirigent, meedoen, steun met sponsortegels, archief en contact. Donkere concertzaal-stijl met crèmekleurige serifkoppen en goud accent; een prototype van een verenigingswebsite.">
"""


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta = dict(re.findall(r"<!-- (\w+): (.*?) -->", text[:600]))
    body = re.sub(r"\A(\s*<!-- \w+: .*? -->\s*)+", "", text)
    body = re.sub(r"<!-- include: ([\w-]+) -->", lambda m: PARTIALS[m.group(1)](), body)
    return meta, body


def page_html(meta, body):
    return (
        HEAD.format(title=meta["title"], desc=meta["desc"])
        + nav(meta.get("nav", "").strip())
        + '\n<main id="main">\n'
        + body.strip()
        + "\n</main>\n"
        + FOOTER
        + SCRIPT
    )


def inline_css():
    css = (ROOT / "site.css").read_text(encoding="utf-8")
    for name in ("tokens.css", "base.css"):
        css = css.replace(f'@import url("./{name}");', (ROOT / name).read_text(encoding="utf-8"))
    return css


def inline_images(html, cache={}):
    def repl(m):
        rel = m.group(1)
        if rel not in cache:
            cache[rel] = base64.b64encode((ROOT / "img" / rel).read_bytes()).decode()
        return f'src="data:image/jpeg;base64,{cache[rel]}"'

    return re.sub(r'src="img/([a-z0-9/-]+\.jpg)"', repl, html)


def bundle_links(html, name):
    # page.html#frag -> #page--frag, page.html -> #page, #frag -> #name--frag
    def repl(m):
        href = m.group(1)
        if href.startswith("#"):
            return f'href="#{name}--{href[1:]}"'
        page, _, frag = href.partition("#")
        key = page[:-5]
        return f'href="#{key}--{frag}"' if frag else f'href="#{key}"'

    return re.sub(r'href="((?:[a-z-]+\.html)?(?:#[a-z0-9-]*)?)"', lambda m: repl(m) if m.group(1) else m.group(0), html)


def main():
    pages = []
    for path in sorted(SRC.glob("*.html")):
        meta, body = parse(path)
        name = path.stem
        (ROOT / f"{name}.html").write_text(page_html(meta, body), encoding="utf-8")
        pages.append((name, meta, body))
    pages.sort(key=lambda p: p[0] != "index")

    # single file: shared shell once, each page's nav and main in its own block
    blocks = []
    for name, meta, body in pages:
        inner = f'\n<main id="main-{name}">\n' + body.strip() + "\n</main>\n"
        inner = bundle_links(inner, name)
        title = meta["title"].replace('"', "&quot;")
        active = meta.get("nav", "").strip()
        nav_href = next((bundle_links(f'href="{h}"', name)[6:-1] for k, h, _ in NAV if k == active), "")
        blocks.append(f'<div data-page="{name}" data-title="{title}" data-nav-href="{nav_href}">{inner}</div>')
    for key, label in VARIANTS:
        write_variant(pages, blocks, key, label)
    print("built", ", ".join(p[0] for p in pages), "zanglust-prototype.html, artifact/ and varianten/")


VARIANTS = [
    (None, None),
    ("smaragd", "Smaragd"),
    ("vermiljoen", "Vermiljoen"),
    ("moerbei", "Moerbei"),
]


LESSENAAR = """<figure class="lessenaar">
      <div class="lessenaar__plate">
        <span class="lessenaar__read" id="lessenaar-read" aria-hidden="true">rest</span>
        <div id="lessenaar-stage"></div>
      </div>
      <figcaption>Ga met je muis of vinger over de lessenaar en blader door de partituur</figcaption>
    </figure>"""

# the page side of a Hairline figure: what bench.html does, without the bench's controls
HAIRLINE_MOUNT = """window.hairline = (figure) => {
  const stage = document.getElementById('lessenaar-stage'), out = document.getElementById('lessenaar-read');
  if (!stage) return;
  HL.inject(document);
  stage.setAttribute('data-hairline', figure.name);
  stage.setAttribute('role', 'img');
  stage.setAttribute('aria-label', 'Een muzieklessenaar met een open partituur. Beweeg erover en de bladzijden slaan om.');
  const svg = HL.mk('svg', { viewBox: '0 0 400 320', 'aria-hidden': 'true' }, stage);
  const read = { set textContent(v) { out.textContent = v == null || v === 'rest' ? '' : String(v); }, get textContent() { return out.textContent; } };
  figure.mount({ stage, svg, read }, figure.range[1]);
};
"""


def hairline_script():
    skill = ROOT.parent / ".claude" / "skills" / "hairline-create"
    kernel = (skill / "kernel.js").read_text(encoding="utf-8")
    figure = (ROOT / "hairline" / "lessenaar.js").read_text(encoding="utf-8")
    return "\n<script>\n" + kernel + "\n" + HAIRLINE_MOUNT + figure + "\n</script>\n"


def write_variant(pages, blocks, key, label):
    home = pages[0][1]
    if key:
        # the variants carry the Lessenaar figure where the base shows the strings photograph
        blocks = [re.sub(r'<figure class="photo" data-slot="repetitie".*?</figure>', LESSENAAR, b, count=1, flags=re.S) for b in blocks]
    css = inline_css()
    banner = BANNER
    if key:
        css += "\n" + (ROOT / "themes" / "schwung.css").read_text(encoding="utf-8")
        css += "\n" + (ROOT / "themes" / f"{key}.css").read_text(encoding="utf-8")
        banner = BANNER.replace("december 2026.", f"december 2026, kleurvariant {label}.")
    single = (
        HEAD.format(title=home["title"], desc=home["desc"])
        .replace('<link rel="stylesheet" href="site.css">', "<style>\n" + css + "\n</style>")
        .replace('href="#main"', 'href="#index--main-index"')
        .replace("<body>\n", "<body>\n" + banner)
        + bundle_links(nav(""), "index")
        + "\n".join(blocks)
        + bundle_links(FOOTER, "index")
        + ROUTER
        + (hairline_script() if key else "")
        + SCRIPT
    )
    if key:
        (ROOT / "varianten").mkdir(exist_ok=True)
        single_path = ROOT / "varianten" / f"zanglust-{key}.html"
        out = ROOT / "varianten" / key
    else:
        single_path = ROOT / "zanglust-prototype.html"
        out = ROOT / "artifact"
    single_path.write_text(inline_images(single), encoding="utf-8")

    # artifact: Fontshare is not reachable from a claude.ai page, so Boska ships as a file
    (out / "img" / "zanglust").mkdir(parents=True, exist_ok=True)
    (out / "fonts").mkdir(exist_ok=True)
    art = single.replace(
        '<link href="https://api.fontshare.com/v2/css?f[]=boska@500&display=swap" rel="stylesheet">\n', ""
    ).replace("/* chrome */", BOSKA + "/* chrome */", 1).replace(
        "</title>\n", "</title>\n" + SEARCH + '<meta name="robots" content="noindex">\n', 1
    )
    (out / "index.html").write_text(art, encoding="utf-8")
    for rel in sorted(set(re.findall(r'src="(img/[a-z0-9/-]+\.jpg)"', art))):
        (out / rel).write_bytes((ROOT / rel).read_bytes())
    (out / "fonts" / "boska-500.woff2").write_bytes((ROOT / "fonts" / "boska-500.woff2").read_bytes())


if __name__ == "__main__":
    main()
