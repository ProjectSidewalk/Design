"""Builds the seasonal concept board: standalone SVGs + index.html from a template."""
import json, math, re, sys, pathlib

SRC = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Animation/RotatingWheel/v4/ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg')
OUT = pathlib.Path('/Users/jonfroehlich/Git/SidewalkDesign/Seasonal')
HERE = pathlib.Path(__file__).parent
VB = '-80 -250 1456 1456'
NAVY, MINT, SAND, CORAL = '#2d2a3f', '#78c8aa', '#fad68a', '#ea734d'
LABEL = dict(CurbRamp='#90C31F', NoCurbRamp='#E679B6', Obstacle='#78B0EA', SurfaceProblem='#F68D3E',
             NoSidewalk='#BE87D8', Crosswalk='#FABF1C', Signal='#63C0AB')
CX = CY = 648
HEAD = 'translate(949.36 135.23) rotate(-14) scale(1.3)'
FUR = 'fill="#fff" stroke="#c5cedd" stroke-width="7"'

txt = SRC.read_text().split('id="Old"')[0]
ds = re.findall(r'<path[^>]*?\sd="([^"]+)"', txt)
assert len(ds) == 7, len(ds)
S1, S2, S3, BODY, HEADP, W1, W2 = ds

def sector(a0, a1, r0=262, r1=508):
    """Annulus sector between screen angles a0 > a1 (degrees, y down), around the wheel centre."""
    p = lambda r, a: f'{CX + r*math.cos(math.radians(a)):.1f},{CY + r*math.sin(math.radians(a)):.1f}'
    big = 1 if abs(a0 - a1) > 180 else 0
    return (f'M{p(r0,a0)} L{p(r1,a0)} A{r1},{r1} 0 {big} 0 {p(r1,a1)} L{p(r0,a1)} A{r0},{r0} 0 {big} 1 {p(r0,a0)} Z')

def fan(colors, start=180, span=135, gap=2.2, stroke=None):
    step = span / len(colors); out = []
    for i, c in enumerate(colors):
        a0 = start - i*step - gap/2; a1 = start - (i+1)*step + gap/2
        st = f' stroke="{stroke}" stroke-width="3"' if stroke and c.lower() == '#e9e9e9' else ''
        out.append(f'<path class="seg" style="--i:{i}" fill="{c}"{st} d="{sector(a0, a1)}"/>')
    return ''.join(out)

def star(x, y, s, c):
    return f'<path fill="{c}" d="M{x},{y-s} Q{x},{y} {x+s},{y} Q{x},{y} {x},{y+s} Q{x},{y} {x-s},{y} Q{x},{y} {x},{y-s} Z"/>'

HATS = {
 'santa': f'''<g transform="{HEAD}">
<path fill="#d62f2f" d="M84,-30 C80,-120 40,-190 -20,-188 C-80,-186 -130,-150 -152,-98 L-126,-86 C-114,-118 -95,-134 -70,-138 C-82,-105 -86,-65 -84,-30 Z"/>
<path fill="#b32222" d="M-70,-138 C-82,-105 -86,-65 -84,-30 L-58,-34 C-62,-70 -60,-106 -48,-140 Z" opacity=".55"/>
<path fill="none" stroke="#c5cedd" stroke-width="54" stroke-linecap="round" d="M-86,-24 Q0,-72 86,-24"/>
<path fill="none" stroke="#fff" stroke-width="42" stroke-linecap="round" d="M-86,-24 Q0,-72 86,-24"/>
<circle cx="-146" cy="-86" r="31" {FUR}/></g>''',
 'beanie': f'''<g transform="{HEAD}">
<path fill="#78B0EA" d="M-88,-22 C-92,-112 -50,-152 0,-152 C50,-152 92,-112 88,-22 Z"/>
<path fill="none" stroke="#5a93d1" stroke-width="10" stroke-linecap="round" d="M-40,-140 L-48,-60 M0,-150 L0,-66 M40,-140 L48,-60"/>
<path fill="none" stroke="#3f74b0" stroke-width="46" stroke-linecap="round" d="M-86,-24 Q0,-70 86,-24"/>
<circle cx="0" cy="-166" r="30" {FUR}/></g>''',
 'witch': f'''<g transform="{HEAD}">
<path fill="#5b3a8c" d="M-80,-56 Q-30,-170 45,-268 Q40,-226 64,-206 Q72,-120 80,-56 Z"/>
<path fill="#F68D3E" d="M-74,-70 Q0,-50 79,-70 L76,-104 Q0,-84 -60,-102 Z"/>
<rect x="-14" y="-98" width="34" height="36" rx="4" fill="none" stroke="#FABF1C" stroke-width="9" transform="rotate(3)"/>
<ellipse cx="0" cy="-52" rx="156" ry="27" fill="#5b3a8c"/>
<ellipse cx="0" cy="-58" rx="150" ry="18" fill="#6c479f"/>
<path fill="#5b3a8c" d="M-78,-58 Q0,-40 79,-58 L76,-72 Q0,-52 -74,-72 Z"/></g>''',
 'party': f'''<g transform="{HEAD}">
<path fill="#E679B6" d="M-66,-58 L0,-252 L66,-58 Q0,-36 -66,-58 Z"/>
<circle cx="0" cy="-125" r="11" fill="#FABF1C"/><circle cx="-24" cy="-84" r="10" fill="#78B0EA"/>
<circle cx="26" cy="-80" r="10" fill="#63C0AB"/><circle cx="6" cy="-176" r="9" fill="#78B0EA"/>
<circle cx="-12" cy="-150" r="7" fill="#fff"/><circle cx="18" cy="-118" r="6" fill="#fff"/>
<path fill="none" stroke="#FABF1C" stroke-width="16" stroke-linecap="round" d="M-64,-56 Q0,-34 64,-56"/>
<circle cx="0" cy="-256" r="24" fill="#FABF1C"/></g>''',
}
HUBS = {
 'pumpkin': '''<g><ellipse cx="648" cy="652" rx="91" ry="80" fill="#F68D3E"/>
<ellipse cx="648" cy="652" rx="46" ry="80" fill="none" stroke="#d9701f" stroke-width="5"/>
<path stroke="#d9701f" stroke-width="5" d="M648,572 V732"/>
<path fill="#5d8f2f" d="M640,576 q2,-24 22,-30 l8,12 q-12,5 -12,18 z"/>
<path fill="#2d2a3f" d="M606,636 L624,608 L640,638 Z M656,638 L672,608 L690,636 Z M600,668 Q648,716 696,668 L680,676 L670,664 L659,682 L648,668 L637,682 L626,664 L616,676 Z"/></g>''',
 'year': '''<g><text x="648" y="650" text-anchor="middle" dominant-baseline="central" font-family="'Bricolage Grotesque','Arial Black',Arial,sans-serif" font-weight="800" font-size="104" fill="#2d2a3f">’27</text></g>''',
}
EXTRAS = {
 'sprout': '''<g><path fill="none" stroke="#3f9b5f" stroke-width="15" stroke-linecap="round" d="M250,668 C250,630 254,600 262,556"/>
<path fill="#90C31F" d="M260,590 C216,586 186,550 190,506 C232,512 262,544 260,590 Z"/>
<path fill="#63C0AB" d="M262,562 C302,552 338,516 332,468 C290,478 260,516 262,562 Z"/></g>''',
 'lantern': '''<g><path fill="none" stroke="#2d2a3f" stroke-width="7" stroke-linecap="round" d="M506,284 L455,302"/>
<ellipse cx="455" cy="360" rx="44" ry="50" fill="#d7352b"/>
<ellipse cx="455" cy="360" rx="20" ry="50" fill="none" stroke="#a81f22" stroke-width="5"/>
<rect x="433" y="302" width="44" height="12" rx="3" fill="#f2b632"/><rect x="433" y="406" width="44" height="12" rx="3" fill="#f2b632"/>
<path stroke="#f2b632" stroke-width="7" stroke-linecap="round" d="M455,420 V446"/></g>''',
 'sparkles': '<g>' + star(300, 190, 46, '#FABF1C') + star(430, 60, 28, '#E679B6') + star(1150, 330, 34, '#78B0EA') + '</g>',
}

# id: (label, group, palette(3)|None, sectors|None, hat, hub, extras, particles, alt, file)
V = {
 'none':      ('No decoration', 'Default', None, None, None, None, [], None, 'Project Sidewalk logo, undecorated', None),
 'santa':     ('Santa hat + snow', 'Christmas', None, None, 'santa', None, [], 'snow', 'Project Sidewalk logo with the wheelchair rider wearing a red Santa hat', 'logo-christmas-santa-hat'),
 'beanie':    ('Knit beanie + snow', 'Christmas', None, None, 'beanie', None, [], 'snow', 'Project Sidewalk logo with the rider wearing a blue knit bobble hat', 'logo-winter-knit-beanie'),
 'witch':     ('Witch hat + bats', 'Halloween', None, None, 'witch', None, [], 'bats', 'Project Sidewalk logo with the rider wearing a purple witch hat', 'logo-halloween-witch-hat'),
 'pumpkin':   ('Pumpkin hub', 'Halloween', None, None, None, 'pumpkin', [], 'bats', 'Project Sidewalk logo with a jack-o-lantern in the wheel hub', 'logo-halloween-pumpkin-hub'),
 'hpalette':  ('Palette swap + bats', 'Halloween', ['#7a4ba8', '#90C31F', '#F68D3E'], None, None, None, [], 'bats', 'Project Sidewalk logo with purple, green and orange sidewalk segments', 'logo-halloween-palette'),
 'party':     ('Party hat + confetti', 'New Year', None, None, 'party', None, [], 'confetti', 'Project Sidewalk logo with the rider wearing a pink party hat', 'logo-newyear-party-hat'),
 'fireworks': ('Fireworks', 'New Year', None, None, None, None, [], 'fireworks', 'Project Sidewalk logo with fireworks behind it', None),
 'year':      ('Year in the hub', 'New Year', None, None, None, 'year', ['sparkles'], None, 'Project Sidewalk logo with the new year, 27, in the wheel hub and sparkles', 'logo-newyear-year-hub'),
 'gaad':      ('Full circle', 'GAAD', None, ('ring', list(LABEL.values())), None, None, [], None, 'Project Sidewalk logo with the sidewalk fan extended to a full ring in the seven label colors', 'logo-gaad-full-circle'),
 'idpd':      ('Purple sidewalk', 'IDPD', ['#6f3fa0', '#9b5fc0', '#BE87D8'], None, None, None, [], None, 'Project Sidewalk logo with purple sidewalk segments', 'logo-idpd-purple'),
 'santaidpd': ('Santa hat + purple sidewalk', 'IDPD', ['#6f3fa0', '#9b5fc0', '#BE87D8'], None, 'santa', None, [], 'snow', 'Project Sidewalk logo with a Santa hat and purple sidewalk segments', None),
 'pride':     ('Disability Pride fan', 'Disability Pride', None, ('fan', ['#CF7280', '#EEDF77', '#E9E9E9', '#7AC1E0', '#3AAF7D']), None, None, [], None, 'Project Sidewalk logo with five sidewalk segments in the Disability Pride flag colors', 'logo-disability-pride'),
 'earth':     ('Sprout in the sidewalk', 'Earth Day', ['#3f9b5f', '#90C31F', '#63C0AB'], None, None, None, ['sprout'], None, 'Project Sidewalk logo with green sidewalk segments and a sprout growing from the sidewalk', 'logo-earth-day-sprout'),
 'lunar':     ('Red lantern', 'Lunar New Year', ['#c8312b', '#f2b632', '#9e1f23'], None, None, None, ['lantern'], None, 'Project Sidewalk logo with red and gold sidewalk segments and a red lantern hanging from the rider’s hand', 'logo-lunar-new-year-lantern'),
 'milestone': ('Label-color confetti', 'City milestone', None, None, None, None, [], 'confetti', 'Project Sidewalk logo with confetti in the label colors', None),
}

def compose(vid, inline):
    label, group, pal, sectors, hat, hub, extras, particles, alt, fn = V[vid]
    o = []
    if sectors:
        kind, cols = sectors
        o.append(fan(cols, span=360, gap=2.6) if kind == 'ring' else fan(cols, stroke='#bdbdbd'))
    else:
        cols = pal or [MINT, SAND, CORAL]
        for i, (d, c) in enumerate(zip((S1, S2, S3), cols)):
            o.append(f'<path fill="{c}" d="{d}"/>' if inline else f'<use href="#ps-s{i+1}" fill="{c}" class="seg" style="--i:{2-i}"/>')
    if inline:
        o.append(f'<path fill="{NAVY}" d="{BODY}"/><path fill="{NAVY}" d="{HEADP}"/><g fill="{NAVY}"><path d="{W1}"/><path d="{W2}"/></g>')
    else:
        o.append(f'<g fill="{NAVY}"><use href="#ps-body"/><use href="#ps-head"/><g class="wheel"><use href="#ps-w1"/><use href="#ps-w2"/></g></g>')
    if hub: o.append(HUBS[hub])
    for e in extras: o.append(EXTRAS[e])
    if hat: o.append(f'<g class="hat">{HATS[hat]}</g>')
    return ''.join(o).replace('\n', '')

def standalone(inner, title):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Project Sidewalk seasonal concept (ideation, not final art). '
            f'Same coordinate space as ProjectSidewalkLogo_NoText_WheelchairCircleCentered.svg (0 0 1296 1296), '
            f'with the viewBox extended upward so hats are not clipped. -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" role="img"><title>{title}</title>{inner}</svg>\n')

written = []
if '--write' in sys.argv:
    OUT.mkdir(exist_ok=True)
    def w(name, inner, title):
        p = OUT / f'{name}.svg'
        assert not p.exists() or '--force' in sys.argv, p
        p.write_text(standalone(inner, title)); written.append(str(p))
    for vid, v in V.items():
        if v[9]: w(v[9], compose(vid, True), v[8])
    for k, s in HATS.items(): w(f'overlay-hat-{k}', s.replace('\n', ''), f'Overlay only: {k} hat, positioned on the rider’s head')
    for k, s in HUBS.items(): w(f'overlay-hub-{k}', s.replace('\n', ''), f'Overlay only: {k} for the wheel hub')
    for k in ('sprout', 'lantern'): w(f'overlay-{k}', EXTRAS[k].replace('\n', ''), f'Overlay only: {k}')

defs = ''.join(f'<path id="{i}" d="{d}"/>' for i, d in
               (('ps-s1', S1), ('ps-s2', S2), ('ps-s3', S3), ('ps-body', BODY), ('ps-head', HEADP), ('ps-w1', W1), ('ps-w2', W2)))
data = {vid: dict(label=v[0], group=v[1], particles=v[7], alt=v[8], svg=compose(vid, False)) for vid, v in V.items()}
html = (HERE / 'template.html').read_text()
html = html.replace('__DEFS__', defs).replace('__VB__', VB).replace('__DATA__', json.dumps(data, ensure_ascii=False))
(HERE / 'index.html').write_text(html)
print(len(html), *written, sep='\n')
