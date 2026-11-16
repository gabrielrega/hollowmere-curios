"""Build the hosted index.html from the game source.

Usage: python3 tools/build.py            (from the repo root)

The source in src/ is written for the claude.ai artifact viewer, which wraps
it in a document skeleton. This script adds that skeleton plus the meta tags a
public web host needs (icon, description, link previews).
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src' / 'hollowmere-curios.html'
OUT = ROOT / 'index.html'
SITE = 'https://gabrielrega.github.io/hollowmere-curios/'
DESC = ("A cozy fantasy shopkeeping game for your phone: haggle with adventurers, "
        "read the tavern gossip and keep the Merchants' Guild off your back.")
ICON = ("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>"
        "<rect x='3' y='3' width='58' height='58' rx='12' fill='%231f3a32' stroke='%23e3b55e' stroke-width='4'/>"
        "<text x='32' y='46' font-family='Georgia,serif' font-size='38' text-anchor='middle' fill='%23e3b55e'>H</text></svg>")

src = SRC.read_text()
i = src.index('<style>')
head, rest = src[:i], src[i:]
j = rest.index('</style>') + len('</style>')
style, body = rest[:j], rest[j:]
# The artifact viewer supplies these base rules; a plain host does not.
style = style.replace('html,body{height:100%}',
    ':root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}\n'
    'html,body{height:100%}\n[hidden]{display:none!important}\n*,*::before,*::after{box-sizing:border-box}', 1)

OUT.write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#111919">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta property="og:type" content="website">
<meta property="og:title" content="Hollowmere Curios">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}">
<link rel="icon" href="{ICON}">
{head.strip()}
{style}
</head>
<body>
{body.strip()}
</body>
</html>
''')
print(f'wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)')
