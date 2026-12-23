"""Builds the Mazcore Games website in place.  Usage: python build.py

Page shell, navigation and game pages live here. The text of the legal pages lives in the
HTML files themselves (between <article> and </article>): edit it there, then rebuild.
"""
import io, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://mazcore-games.web.app/"
PLAY_TERRA = "https://play.google.com/store/apps/details?id=com.mzinteractive.terrashift"
MAIL_HOUR = "fusioncrafts0@gmail.com"
MAIL_TERRA = "skylion2053@gmail.com"

NAV = [("index.html", "Home"), ("the-last-hour.html", "The Last Hour"), ("terrashift.html", "TerraShift"),
       ("privacy-policies.html", "Privacy Policies"), ("contact.html", "Contact")]


def read(name):
    with io.open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


def write(name, text):
    with io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def article(name):
    return re.search(r"<article[^>]*>(.*)</article>", read(name), re.S).group(1).strip()


def page(name, title, desc, body, theme="", section=None, share="assets/brand/share.jpg"):
    section = section or name
    nav = "".join(
        f'<a href="{u}"' + (' aria-current="page"' if u == section else "") + f">{t}</a>" for u, t in NAV)
    url = SITE + ("" if name == "index.html" else name)
    body_class = f' class="{theme}"' if theme else ""
    write(name, f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a0a0b">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mazcore Games">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{share}">
<link rel="icon" type="image/png" sizes="48x48" href="assets/brand/icon-48.png">
<link rel="apple-touch-icon" href="assets/brand/icon-180.png">
<link rel="stylesheet" href="style.css?v=3">
<script src="embed.js"></script>
</head>
<body{body_class}>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap">
<a class="brand" href="index.html"><img src="assets/logo.webp" width="720" height="139" alt="Mazcore Games"></a>
<nav aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<p>&copy; 2026 Mazcore Games</p>
<nav aria-label="Footer">{"".join(f'<a href="{u}">{t}</a>' for u, t in NAV)}</nav>
</div></footer>
</body>
</html>
""")


def play_button(url, game):
    return (f'<a class="btn play" href="{url}" rel="noopener" aria-label="Get {game} on Google Play">'
            '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l15 9-15 9z"/></svg>'
            '<span><small>Get it on</small>Google Play</span></a>')


def shots(folder, items, width, height):
    cells = "".join(
        f'<li><a href="assets/{folder}/{f}"><img src="assets/{folder}/{f}" width="{width}" height="{height}" '
        f'loading="lazy" decoding="async" alt="{alt}"></a><p>{alt}</p></li>' for f, alt in items)
    return f'<ul class="shots {folder}">{cells}</ul>'


def features(items):
    return '<ul class="features">' + "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in items) + "</ul>"


HOUR_PITCH = ("A first-person survival horror game for Android. Alone in an abandoned hospital, restore the power, "
              "solve what stands in your way and get out before your last hour ends.")
TERRA_PITCH = ("A 3D island puzzle game where every step changes the world. Guide TERRA, a small hovering robot, "
               "and reshape the land to restore broken floating islands.")

# ---------------------------------------------------------------- home
page("index.html", "Mazcore Games | Independent game studio",
     "Mazcore Games is an independent game studio, maker of the horror game The Last Hour and the puzzle game TerraShift.",
     f"""<section class="studio-hero">
<img src="assets/brand/hero.webp" width="1600" height="900" alt="Mazcore Games" fetchpriority="high">
</section>
<section class="wrap intro">
<h1>Independent games by Mazcore Games</h1>
<p>Mazcore Games is the studio of developer Maaz Ahmad. We make games for Android: from the dark halls of a survival horror hospital to the calm floating islands of a puzzle world.</p>
</section>
<section class="wrap" aria-labelledby="games">
<h2 id="games">Featured games</h2>
<div class="games">
<article-card class="game terra">
<a href="terrashift.html"><img src="assets/terrashift/feature.webp" width="1024" height="500" alt="TerraShift: Every Step Changes the World"></a>
<div class="body">
<p class="tag">3D puzzle &middot; Available now</p>
<h3>TerraShift</h3>
<p>{TERRA_PITCH}</p>
<p class="actions">{play_button(PLAY_TERRA, "TerraShift")}<a class="btn ghost" href="terrashift.html">About TerraShift</a></p>
</div>
</article-card>
<article-card class="game hour">
<a href="the-last-hour.html"><img src="assets/last-hour/card.webp" width="1024" height="500" alt="The Last Hour: the hospital entrance at night"></a>
<div class="body">
<p class="tag">Survival horror &middot; In development</p>
<h3>The Last Hour</h3>
<p>{HOUR_PITCH}</p>
<p class="actions"><a class="btn" href="the-last-hour.html">About The Last Hour</a></p>
</div>
</article-card>
</div>
</section>""".replace("<article-card ", "<div ").replace("</article-card>", "</div>"))

# ---------------------------------------------------------------- The Last Hour
HOUR_SHOTS = [("exterior-gate.webp", "The exterior gate"), ("courtyard-entrance.webp", "Courtyard entrance"),
              ("main-hall.webp", "The main hall"), ("corridor.webp", "Hospital corridor"),
              ("service-stairs.webp", "Service stairs"), ("generator-room.webp", "Generator"),
              ("subject-04.webp", "Subject 04"), ("crowbar-puzzle.webp", "The barricaded door")]

page("the-last-hour.html", "The Last Hour | Mazcore Games", "The Last Hour: " + HOUR_PITCH,
     f"""<section class="game-hero hour-hero">
<div class="wrap">
<p class="tag">A Mazcore Games horror game</p>
<h1><img src="assets/game-artwork/the-last-hour.webp" width="1022" height="302" alt="The Last Hour"></h1>
<p class="pitch">{HOUR_PITCH}</p>
<p class="status">In development &middot; Android &middot; Not yet available to download</p>
</div>
</section>
<section class="wrap">
<h2>One night. Five lives.</h2>
<p class="lead">The night begins at 12:00 AM. Every time Subject 04 catches you, an hour passes. At 4:00 AM you are living your last hour. At 5:00 AM it is over.</p>
<h2>Features</h2>
{features([
    ("Survive the hunter", "Subject 04 roams the hospital. Watch, listen and stay out of reach."),
    ("Hide", "Slip into a metal locker and wait in the dark."),
    ("Restore the power", "Track down what the generator needs and bring the hospital back to life."),
    ("Break through", "Find the crowbar and pry open the barricaded way forward."),
    ("Watch your step", "Broken glass and paint cans can give you away."),
    ("Three difficulties", "Easy, Medium and Hard, with your best completion times saved."),
    ("Made for phones", "Touch controls with an editable button layout."),
    ("Comfort options", "Audio, graphics and control settings, plus reduced flickering."),
])}
<h2>Screenshots</h2>
{shots("last-hour", HOUR_SHOTS, 960, 540)}
<h2>Download</h2>
<p>The Last Hour is still in development. A download link will appear here when the game is released.</p>
<h2>Content warning</h2>
<p>The game contains horror themes, sudden loud sounds, jump scares, blood and flickering light. If you are sensitive to flashing light or have a history of seizures, consult a doctor before playing.</p>
<p class="links"><a href="privacy-policy.html">Privacy Policy</a><a href="terms-of-use.html">Terms of Use</a><a href="licenses.html">Third-Party Licenses</a><a href="contact.html">Support</a></p>
</section>""", theme="theme-hour", share="assets/last-hour/share.jpg")

# ---------------------------------------------------------------- TerraShift
TERRA_SHOTS = [("01-main-menu.webp", "Main menu"), ("02-world-select.webp", "World select"),
               ("03-level-select.webp", "Level select"), ("04-tutorial.webp", "Tutorial"),
               ("05-cyber-gates.webp", "Cyber City gates"), ("06-volcanic.webp", "Volcanic Core"),
               ("07-cosmic.webp", "Cosmic world"), ("08-victory.webp", "Level complete"),
               ("09-collection.webp", "Robot collection"), ("10-frozen.webp", "Frozen world"),
               ("11-daily-challenge.webp", "Daily Challenge"), ("12-how-to-play.webp", "How to play")]

page("terrashift.html", "TerraShift: Terrain Puzzle | Mazcore Games", "TerraShift: " + TERRA_PITCH,
     f"""<section class="game-hero terra-hero">
<div class="wrap">
<h1><img src="assets/terrashift/feature.webp" width="1024" height="500" alt="TerraShift: Every Step Changes the World" fetchpriority="high"></h1>
<p class="pitch">{TERRA_PITCH}</p>
<p class="actions">{play_button(PLAY_TERRA, "TerraShift")}</p>
<p class="status">Android &middot; Free to play &middot; Contains ads &middot; No in-app purchases</p>
</div>
</section>
<section class="wrap">
<div class="about"><img src="assets/terrashift/icon.webp" width="192" height="192" alt="TerraShift app icon">
<div><h2>Move the land itself</h2>
<p>The world has shattered into floating islands. TERRA, a small hovering robot explorer, wakes with a strange gift: whenever it moves, the land moves with it. Restore the broken islands, light the ancient rings and uncover the origin of the disaster.</p>
<p>Step onto a tile and it gives one unit of terrain to the tile you just left. Total terrain never changes; you only move it around. Raise and lower platforms to their exact target heights, then reach the portal.</p></div></div>
<h2>Features</h2>
{features([
    ("100 puzzles, 10 worlds", "From the Floating Ruins and Emerald Forest to the Volcanic Core, Cyber City and the End of the World."),
    ("Solver-verified", "Every level is checked by a built-in puzzle solver, so every puzzle is solvable."),
    ("Layered mechanics", "Reverse platforms, teleporters, crumbling sandstone, lava and energy gates, introduced one at a time."),
    ("Play your way", "Unlimited undo, instant restart and smart hints. No timers, no lives."),
    ("Daily Challenge", "A new island every day, the same puzzle for every player."),
    ("Endless Mode", "Freshly generated, solver-verified puzzles in four difficulties."),
    ("Meet TERRA", "A 3D hovering robot with 12 cosmetic looks, unlocked with crystals earned by playing."),
    ("Accessible, offline", "Reduced motion, high contrast, height numbers and a direction pad. Playable offline."),
])}
<h2>Screenshots</h2>
{shots("terrashift", TERRA_SHOTS, 540, 960)}
<h2>Download</h2>
<p class="actions">{play_button(PLAY_TERRA, "TerraShift")}</p>
<p class="links"><a href="terrashift-privacy-policy.html">Privacy Policy</a><a href="contact.html">Support</a></p>
</section>""", theme="theme-terra", share="assets/terrashift/share.jpg")

# ---------------------------------------------------------------- privacy policies
page("privacy-policies.html", "Privacy Policies | Mazcore Games",
     "Privacy policies for The Last Hour and TerraShift.",
     """<section class="wrap">
<h1>Privacy Policies</h1>
<p>Each game has its own privacy policy.</p>
<div class="cards">
<a href="privacy-policy.html"><h2>The Last Hour</h2><p>Privacy Policy for the survival horror game.</p></a>
<a href="terrashift-privacy-policy.html"><h2>TerraShift</h2><p>Privacy Policy for the terrain puzzle game.</p></a>
</div>
</section>""")

for name, title, desc, theme in [
        ("privacy-policy.html", "Privacy Policy - The Last Hour", "Privacy Policy for The Last Hour.", "theme-hour"),
        ("terrashift-privacy-policy.html", "Privacy Policy - TerraShift", "Privacy Policy for TerraShift.", "theme-terra"),
        ("terms-of-use.html", "Terms of Use - The Last Hour", "Terms of Use for The Last Hour.", "theme-hour"),
        ("licenses.html", "Third-Party Licenses - The Last Hour", "Asset and software acknowledgments for The Last Hour.", "theme-hour")]:
    section = "privacy-policies.html" if "privacy" in name else "the-last-hour.html"
    page(name, title + " | Mazcore Games", desc,
         f'<article class="wrap legal">\n{article(name)}\n</article>', theme=theme, section=section)

# ---------------------------------------------------------------- contact
page("contact.html", "Contact and Support | Mazcore Games", "Developer contact and support for Mazcore Games.",
     f"""<section class="wrap">
<h1>Contact and Support</h1>
<p>Mazcore Games is the studio of developer Maaz Ahmad. Write to the address for your game.</p>
<div class="cards">
<a href="mailto:{MAIL_HOUR}"><h2>The Last Hour and studio enquiries</h2><p>{MAIL_HOUR}</p></a>
<a href="mailto:{MAIL_TERRA}"><h2>TerraShift support</h2><p>{MAIL_TERRA}</p></a>
</div>
<h2>When you report a problem</h2>
<ul><li>the game and your device model</li><li>your Android version</li><li>the level or difficulty and where you were in the game</li><li>what happened and what you expected</li></ul>
</section>""")

page("404.html", "Page not found | Mazcore Games", "Page not found.",
     """<section class="wrap"><h1>Page not found</h1><p><a href="/">Back to the Mazcore Games home page</a></p></section>""")
# 404.html is served from any depth, so its links must be absolute.
write("404.html", re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', r'\1="/', read("404.html")))

# ---------------------------------------------------------------- search engines
PAGES = ["", "the-last-hour.html", "terrashift.html", "privacy-policies.html", "privacy-policy.html",
         "terrashift-privacy-policy.html", "terms-of-use.html", "licenses.html", "contact.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for p in PAGES) + "</urlset>\n")
# AdMob's crawlers are named explicitly so app-ads.txt stays reachable even if "*" is ever restricted.
write("robots.txt", "".join(f"User-agent: {a}\nAllow: /app-ads.txt\nAllow: /\n\n"
                            for a in ("Google-adstxt", "Mediapartners-Google", "*"))
      + f"Sitemap: {SITE}sitemap.xml\n")
