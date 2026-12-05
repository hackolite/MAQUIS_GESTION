"""Illustrations vectorielles (SVG) de la couverture et des ouvertures.

Scène : Maman Akossiwa, en pagne wax et foulard, devant son maquis
« Chez Maman Akossiwa » au coucher du soleil, son cahier à la main.
Les SVG sont rendus en PNG haute définition avec CairoSVG.
"""

import math

import cairosvg

INDIGO = "#1E3A6E"
BLEU = "#1F5FA8"
TERRE = "#C9542F"
ORANGE = "#E8792B"
OR = "#F2B33D"
VERT = "#2E8B57"
CREME = "#FFF3DC"
PEAU = "#8B5A3C"
PEAU_OMBRE = "#6E4329"
BRUN = "#3A2418"

# Bande kente : suite de blocs (couleur de fond, motif).
KENTE = [
    (OR, "losange"),
    (VERT, "barres"),
    (TERRE, "zigzag"),
    (INDIGO, "carres"),
    (OR, "barres"),
    (TERRE, "losange"),
    (VERT, "zigzag"),
    (INDIGO, "barres"),
]


def _bloc_kente(x, h, l, fond, motif):
    s = [f'<rect x="{x:.2f}" y="0" width="{l + 0.5:.2f}" height="{h}" fill="{fond}"/>']
    contraste = "#1B1B1B" if fond == OR else OR
    if motif == "losange":
        cx, cy = x + l / 2, h / 2
        s.append(
            f'<polygon points="{cx:.2f},{h * 0.15:.2f} {x + l * 0.85:.2f},{cy:.2f} '
            f'{cx:.2f},{h * 0.85:.2f} {x + l * 0.15:.2f},{cy:.2f}" fill="{contraste}"/>'
        )
        s.append(
            f'<polygon points="{cx:.2f},{h * 0.35:.2f} {x + l * 0.65:.2f},{cy:.2f} '
            f'{cx:.2f},{h * 0.65:.2f} {x + l * 0.35:.2f},{cy:.2f}" fill="{fond}"/>'
        )
    elif motif == "barres":
        for i in range(4):
            s.append(
                f'<rect x="{x + l * (0.12 + i * 0.22):.2f}" y="{h * 0.12:.2f}" '
                f'width="{l * 0.1:.2f}" height="{h * 0.76:.2f}" fill="{contraste}"/>'
            )
    elif motif == "zigzag":
        pts = []
        for i in range(7):
            pts.append(f"{x + l * i / 6:.2f},{h * (0.3 if i % 2 else 0.7):.2f}")
        s.append(
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="{contraste}" '
            f'stroke-width="{h * 0.14:.2f}" stroke-linejoin="miter"/>'
        )
    elif motif == "carres":
        c = h * 0.22
        for i in range(2):
            for j in range(2):
                s.append(
                    f'<rect x="{x + l * 0.22 + i * l * 0.34:.2f}" '
                    f'y="{h * 0.2 + j * h * 0.38:.2f}" width="{c:.2f}" height="{c:.2f}" '
                    f'fill="{contraste}"/>'
                )
    return "".join(s)


def bande_kente(largeur, hauteur, decalage=0):
    """Bande horizontale de motifs kente, en unités utilisateur SVG."""
    l = hauteur * 1.6
    morceaux = []
    i, x = decalage, 0.0
    while x < largeur:
        fond, motif = KENTE[i % len(KENTE)]
        morceaux.append(_bloc_kente(x, hauteur, l, fond, motif))
        x += l
        i += 1
    liseres = (
        f'<rect x="0" y="0" width="{largeur}" height="{hauteur * 0.06:.2f}" fill="#1B1B1B"/>'
        f'<rect x="0" y="{hauteur * 0.94:.2f}" width="{largeur}" '
        f'height="{hauteur * 0.06:.2f}" fill="#1B1B1B"/>'
    )
    return "".join(morceaux) + liseres


def svg_kente(largeur, hauteur, decalage=0):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" '
        f'viewBox="0 0 {largeur} {hauteur}">{bande_kente(largeur, hauteur, decalage)}</svg>'
    )


DEFS = f"""
<defs>
  <linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFE3A3"/>
    <stop offset="0.55" stop-color="#FDB55E"/>
    <stop offset="1" stop-color="#F08A45"/>
  </linearGradient>
  <radialGradient id="halo">
    <stop offset="0" stop-color="#FFF6D6" stop-opacity="0.9"/>
    <stop offset="1" stop-color="#FFF6D6" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="lueur">
    <stop offset="0" stop-color="#FFE9A8" stop-opacity="0.9"/>
    <stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/>
  </radialGradient>
  <pattern id="wax-robe" width="64" height="64" patternUnits="userSpaceOnUse">
    <rect width="64" height="64" fill="{BLEU}"/>
    <circle cx="32" cy="32" r="21" fill="{ORANGE}"/>
    <circle cx="32" cy="32" r="14" fill="{OR}"/>
    <circle cx="32" cy="32" r="7" fill="{INDIGO}"/>
    <circle cx="0" cy="0" r="9" fill="{CREME}"/>
    <circle cx="64" cy="0" r="9" fill="{CREME}"/>
    <circle cx="0" cy="64" r="9" fill="{CREME}"/>
    <circle cx="64" cy="64" r="9" fill="{CREME}"/>
    <circle cx="0" cy="0" r="4" fill="{TERRE}"/>
    <circle cx="64" cy="0" r="4" fill="{TERRE}"/>
    <circle cx="0" cy="64" r="4" fill="{TERRE}"/>
    <circle cx="64" cy="64" r="4" fill="{TERRE}"/>
  </pattern>
  <pattern id="wax-foulard" width="40" height="40" patternUnits="userSpaceOnUse"
           patternTransform="rotate(25)">
    <rect width="40" height="40" fill="{ORANGE}"/>
    <path d="M0 20 Q10 8 20 20 T40 20" fill="none" stroke="{INDIGO}" stroke-width="5"/>
    <circle cx="10" cy="33" r="4" fill="{CREME}"/>
    <circle cx="30" cy="7" r="4" fill="{OR}"/>
  </pattern>
  <pattern id="wax-comptoir" width="60" height="60" patternUnits="userSpaceOnUse">
    <rect width="60" height="60" fill="{VERT}"/>
    <path d="M30 4 L56 30 L30 56 L4 30 Z" fill="{OR}"/>
    <path d="M30 16 L44 30 L30 44 L16 30 Z" fill="{TERRE}"/>
    <circle cx="30" cy="30" r="5" fill="{CREME}"/>
  </pattern>
  <pattern id="tole" width="22" height="20" patternUnits="userSpaceOnUse">
    <rect width="22" height="20" fill="#8C4A2B"/>
    <rect width="7" height="20" fill="#A35A35"/>
  </pattern>
</defs>
"""


def _palmier(x, y, echelle=1.0, sens=1):
    """Palmier dont le pied est en (x, y)."""
    s = [f'<g transform="translate({x} {y}) scale({echelle * sens} {echelle})">']
    s.append(
        '<path d="M-16 0 C-14 -150 -40 -300 -18 -430 L6 -430 C-12 -300 12 -150 16 0 Z" '
        'fill="#7B4A2A"/>'
    )
    for k in range(1, 14):
        yy = -k * 32
        xx = -2 - 12 * math.sin(k / 4.5)
        s.append(
            f'<path d="M{xx - 14:.1f} {yy} Q{xx:.1f} {yy + 8} {xx + 14:.1f} {yy}" '
            'stroke="#5A321B" stroke-width="4" fill="none"/>'
        )
    feuille = (
        "M0 0 C60 -50 150 -50 230 10 C190 0 160 -5 140 5 C120 -10 90 -12 70 2 "
        "C50 -10 30 -8 0 0 Z"
    )
    for angle, couleur in [
        (-150, "#2A6B3A"),
        (-115, "#3C8D4E"),
        (-60, "#2A6B3A"),
        (-25, "#3C8D4E"),
        (15, "#2A6B3A"),
        (160, "#3C8D4E"),
        (195, "#2A6B3A"),
        (-85, "#4FA35F"),
    ]:
        s.append(
            f'<path d="{feuille}" fill="{couleur}" '
            f'transform="translate(-6 -430) rotate({angle})"/>'
        )
    for cx, cy in [(-16, -418), (2, -412), (-8, -400)]:
        s.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="#6B3B1E"/>')
    s.append("</g>")
    return "".join(s)


def _bouteille(x, y, h, couleur, etiquette, capsule=OR):
    """Bouteille dont le fond est en (x, y), de hauteur h."""
    l = h * 0.3
    col = l * 0.38
    return (
        f'<g transform="translate({x} {y})">'
        f'<path d="M{-l / 2:.1f} 0 L{-l / 2:.1f} {-h * 0.55:.1f} '
        f"Q{-l / 2:.1f} {-h * 0.68:.1f} {-col / 2:.1f} {-h * 0.75:.1f} "
        f"L{-col / 2:.1f} {-h:.1f} L{col / 2:.1f} {-h:.1f} L{col / 2:.1f} {-h * 0.75:.1f} "
        f'Q{l / 2:.1f} {-h * 0.68:.1f} {l / 2:.1f} {-h * 0.55:.1f} L{l / 2:.1f} 0 Z" '
        f'fill="{couleur}"/>'
        f'<rect x="{-l / 2:.1f}" y="{-h * 0.42:.1f}" width="{l:.1f}" height="{h * 0.2:.1f}" '
        f'fill="{etiquette}"/>'
        f'<rect x="{-col / 2 - 1:.1f}" y="{-h - 4:.1f}" width="{col + 2:.1f}" height="6" '
        f'fill="{capsule}"/>'
        f'<rect x="{-l / 2 + 4:.1f}" y="{-h * 0.52:.1f}" width="4" height="{h * 0.45:.1f}" '
        'fill="#FFFFFF" opacity="0.35"/>'
        "</g>"
    )


def _chaise(x, y, couleur="#D93A2B", sens=1):
    """Chaise en plastique vue de côté ; pieds au sol en y."""
    fonce = "#A82A1F" if couleur == "#D93A2B" else "#1F4B8C"
    return (
        f'<g transform="translate({x} {y}) scale({sens} 1)">'
        f'<path d="M-40 -170 Q-45 -190 -25 -192 L-15 -192 Q0 -190 -5 -170 '
        f'L-8 -95 L-32 -95 Z" fill="{couleur}"/>'
        f'<rect x="-30" y="-178" width="16" height="6" rx="3" fill="{fonce}"/>'
        f'<rect x="-30" y="-158" width="16" height="6" rx="3" fill="{fonce}"/>'
        f'<path d="M-42 -100 L60 -100 Q66 -100 64 -88 L-40 -88 Z" fill="{couleur}"/>'
        f'<path d="M-38 -88 L-46 0 L-36 0 L-26 -88 Z" fill="{fonce}"/>'
        f'<path d="M50 -88 L62 0 L52 0 L40 -88 Z" fill="{fonce}"/>'
        "</g>"
    )


def _guirlande(x1, x2, y, creux):
    s = [
        f'<path d="M{x1} {y} Q{(x1 + x2) / 2} {y + 2 * creux} {x2} {y}" '
        'fill="none" stroke="#2B1A10" stroke-width="3"/>'
    ]
    couleurs = [OR, "#E84B3C", "#4FB3E8", "#7BD36B", "#FF9F43"]
    n = 11
    for i in range(1, n):
        t = i / n
        bx = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * (x1 + x2) / 2 + t**2 * x2
        by = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + 2 * creux) + t**2 * y
        c = couleurs[i % len(couleurs)]
        s.append(
            f'<circle cx="{bx:.1f}" cy="{by + 14:.1f}" r="26" fill="url(#lueur)"/>'
        )
        s.append(
            f'<ellipse cx="{bx:.1f}" cy="{by + 12:.1f}" rx="8" ry="11" fill="{c}"/>'
        )
        s.append(
            f'<rect x="{bx - 4:.1f}" y="{by - 1:.1f}" width="8" height="6" fill="#2B1A10"/>'
        )
    return "".join(s)


def _akossiwa(x, y, bras="cahier", echelle=1.0):
    """Maman Akossiwa en buste ; le centre de son visage est en (x, y).

    bras : « cahier » (elle écrit dans son cahier) ou « croises » (bras croisés).
    """
    mains = _bras_cahier() if bras == "cahier" else _bras_croises()
    return f"""
<g transform="translate({x} {y}) scale({echelle})">
  <!-- corps en pagne wax -->
  <path d="M-150 560 L-140 260 Q-130 150 0 125 Q130 150 140 260 L150 560 Z"
        fill="url(#wax-robe)"/>
  <path d="M-150 560 L-140 260 Q-130 150 0 125 Q130 150 140 260 L150 560 Z"
        fill="none" stroke="{INDIGO}" stroke-width="5"/>
  <!-- cou et encolure -->
  <path d="M-34 60 L-36 150 L36 150 L34 60 Z" fill="{PEAU}"/>
  <path d="M-34 70 Q0 112 34 70 L34 92 Q0 120 -34 92 Z" fill="{PEAU_OMBRE}"/>
  <path d="M-48 128 Q0 205 48 128 Z" fill="{PEAU}"/>
  <path d="M-52 126 Q0 212 52 126" fill="none" stroke="{OR}" stroke-width="7"/>
  <!-- collier de perles -->
  <path d="M-38 140 Q0 182 38 140" fill="none" stroke="{TERRE}" stroke-width="8"
        stroke-dasharray="1 11" stroke-linecap="round"/>
  <!-- oreilles et boucles -->
  <ellipse cx="-66" cy="8" rx="13" ry="20" fill="{PEAU_OMBRE}"/>
  <ellipse cx="66" cy="8" rx="13" ry="20" fill="{PEAU_OMBRE}"/>
  <circle cx="-68" cy="44" r="15" fill="none" stroke="{OR}" stroke-width="6"/>
  <circle cx="68" cy="44" r="15" fill="none" stroke="{OR}" stroke-width="6"/>
  <!-- visage -->
  <path d="M-66 -10 Q-68 70 -20 92 Q0 100 20 92 Q68 70 66 -10 Q60 -80 0 -82
           Q-60 -80 -66 -10 Z" fill="{PEAU}"/>
  <ellipse cx="-38" cy="38" rx="16" ry="10" fill="#D9785A" opacity="0.45"/>
  <ellipse cx="38" cy="38" rx="16" ry="10" fill="#D9785A" opacity="0.45"/>
  <path d="M-44 -14 Q-28 -24 -12 -16" fill="none" stroke="#24140C" stroke-width="5"
        stroke-linecap="round"/>
  <path d="M12 -16 Q28 -24 44 -14" fill="none" stroke="#24140C" stroke-width="5"
        stroke-linecap="round"/>
  <path d="M-42 10 Q-28 -4 -14 10" fill="none" stroke="#24140C" stroke-width="6"
        stroke-linecap="round"/>
  <path d="M14 10 Q28 -4 42 10" fill="none" stroke="#24140C" stroke-width="6"
        stroke-linecap="round"/>
  <path d="M-2 14 Q-10 38 -2 44 Q4 47 10 43" fill="none" stroke="{PEAU_OMBRE}"
        stroke-width="5" stroke-linecap="round"/>
  <path d="M-28 56 Q0 62 28 56 Q22 84 0 85 Q-22 84 -28 56 Z" fill="#7A2621"/>
  <path d="M-24 58 Q0 63 24 58 Q20 68 0 68 Q-20 68 -24 58 Z" fill="#FFFFFF"/>
  <!-- foulard -->
  <path d="M-76 -6 C-98 -90 -60 -150 0 -152 C64 -152 100 -90 76 -6
           C50 -40 -50 -40 -76 -6 Z" fill="url(#wax-foulard)"/>
  <path d="M-10 -140 C-70 -215 30 -238 40 -160 Z" fill="url(#wax-foulard)"/>
  <path d="M10 -146 C40 -230 130 -190 70 -128 Z" fill="url(#wax-foulard)"/>
  <path d="M-76 -6 C-50 -40 50 -40 76 -6" fill="none" stroke="{INDIGO}" stroke-width="7"/>
  <path d="M-80 -60 C-30 -80 40 -82 88 -58" fill="none" stroke="#B85A1A"
        stroke-width="5"/>
  <path d="M-10 -140 C-70 -215 30 -238 40 -160 M10 -146 C40 -230 130 -190 70 -128"
        fill="none" stroke="#B85A1A" stroke-width="5"/>
  {mains}
</g>
"""


def _bras_cahier():
    return f"""
  <path d="M-140 260 Q-160 380 -95 430 L-70 400 Q-110 360 -100 270 Z" fill="url(#wax-robe)"
        stroke="{INDIGO}" stroke-width="4"/>
  <path d="M140 260 Q165 380 95 430 L70 400 Q110 360 100 270 Z" fill="url(#wax-robe)"
        stroke="{INDIGO}" stroke-width="4"/>
  <g transform="rotate(-6)">
    <rect x="-112" y="300" width="224" height="150" rx="6" fill="#FFFFFF"
          stroke="{INDIGO}" stroke-width="5"/>
    <line x1="0" y1="300" x2="0" y2="450" stroke="{INDIGO}" stroke-width="4"/>
    <line x1="-92" y1="300" x2="-92" y2="450" stroke="#E84B3C" stroke-width="2.5"/>
    <line x1="20" y1="300" x2="20" y2="450" stroke="#E84B3C" stroke-width="2.5"/>
    <g stroke="#9FC3EA" stroke-width="2.5">
      <line x1="-108" y1="330" x2="-4" y2="330"/><line x1="4" y1="330" x2="108" y2="330"/>
      <line x1="-108" y1="355" x2="-4" y2="355"/><line x1="4" y1="355" x2="108" y2="355"/>
      <line x1="-108" y1="380" x2="-4" y2="380"/><line x1="4" y1="380" x2="108" y2="380"/>
      <line x1="-108" y1="405" x2="-4" y2="405"/><line x1="4" y1="405" x2="108" y2="405"/>
      <line x1="-108" y1="430" x2="-4" y2="430"/><line x1="4" y1="430" x2="108" y2="430"/>
    </g>
    <g stroke="{INDIGO}" stroke-width="4" stroke-linecap="round" fill="none">
      <path d="M-84 324 h30 M-44 324 h28"/><path d="M-84 349 h44 M-30 349 h16"/>
      <path d="M-84 374 h24 M-50 374 h34"/><path d="M28 324 h40 M76 324 h22"/>
      <path d="M28 349 h26 M64 349 h34"/><path d="M28 374 h50"/>
    </g>
    <path d="M30 398 l12 14 l26 -30" fill="none" stroke="{VERT}" stroke-width="7"
          stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <ellipse cx="-100" cy="410" rx="26" ry="22" fill="{PEAU}"/>
  <ellipse cx="96" cy="392" rx="26" ry="22" fill="{PEAU}"/>
  <line x1="88" y1="398" x2="132" y2="340" stroke="{TERRE}" stroke-width="9"
        stroke-linecap="round"/>
  <line x1="84" y1="404" x2="90" y2="396" stroke="#24140C" stroke-width="5"
        stroke-linecap="round"/>
"""


def _bras_croises():
    return f"""
  <path d="M-140 258 Q-172 340 -138 412 L-96 398 Q-118 336 -102 270 Z"
        fill="url(#wax-robe)" stroke="{INDIGO}" stroke-width="4"/>
  <path d="M140 258 Q172 340 138 412 L96 398 Q118 336 102 270 Z"
        fill="url(#wax-robe)" stroke="{INDIGO}" stroke-width="4"/>
  <ellipse cx="118" cy="352" rx="26" ry="21" fill="{PEAU}"/>
  <rect x="-150" y="338" width="268" height="66" rx="33" fill="url(#wax-robe)"
        stroke="{INDIGO}" stroke-width="5" transform="rotate(-7 -16 371)"/>
  <ellipse cx="-122" cy="384" rx="26" ry="21" fill="{PEAU}"/>
  <path d="M-108 372 l0 26" stroke="{OR}" stroke-width="8" stroke-linecap="round"/>
  <rect x="-118" y="362" width="268" height="66" rx="33" fill="url(#wax-robe)"
        stroke="{INDIGO}" stroke-width="5" transform="rotate(7 16 395)"/>
"""


def _maquis():
    s = []
    # Toit en tôle et mur bicolore.
    s.append('<rect x="470" y="300" width="1130" height="520" fill="#F6C67C"/>')
    s.append(f'<rect x="470" y="640" width="1130" height="180" fill="{BLEU}"/>')
    s.append('<rect x="470" y="632" width="1130" height="10" fill="#FFFFFF"/>')
    s.append('<path d="M440 312 L1600 312 L1600 270 L470 270 Z" fill="url(#tole)"/>')
    s.append('<rect x="440" y="306" width="1160" height="12" fill="#5A2E18"/>')
    # Ouverture : bar intérieur avec étagères.
    s.append(f'<rect x="560" y="440" width="560" height="200" fill="{BRUN}"/>')
    for yy in (545, 620):
        s.append(f'<rect x="560" y="{yy}" width="560" height="8" fill="#6B4026"/>')
    couleurs = ["#5B3416", "#2E7D32", "#C62828", "#5B3416", "#F9A825", "#2E7D32"]
    for i, xx in enumerate(range(640, 1050, 30)):
        s.append(_bouteille(xx, 545, 58, couleurs[i % 6], CREME))
        s.append(_bouteille(xx + 14, 620, 58, couleurs[(i + 3) % 6], CREME))
    # Frigo vitré.
    s.append('<rect x="1060" y="455" width="54" height="180" rx="6" fill="#DDE8F0"/>')
    s.append('<rect x="1066" y="462" width="42" height="166" fill="#9CC7E4"/>')
    # Store rayé à festons.
    bandes = []
    for i, xx in enumerate(range(500, 1600, 52)):
        c = ORANGE if i % 2 == 0 else CREME
        bandes.append(f'<rect x="{xx}" y="392" width="52" height="54" fill="{c}"/>')
        bandes.append(f'<circle cx="{xx + 26}" cy="446" r="26" fill="{c}"/>')
    s.append("".join(bandes))
    s.append('<rect x="500" y="384" width="1100" height="12" fill="#B4501A"/>')
    # Enseigne.
    s.append(
        f'<rect x="590" y="150" width="560" height="150" rx="14" fill="{INDIGO}" '
        f'stroke="{OR}" stroke-width="8"/>'
        '<rect x="640" y="296" width="12" height="20" fill="#5A2E18"/>'
        '<rect x="1088" y="296" width="12" height="20" fill="#5A2E18"/>'
        f'<text x="870" y="205" text-anchor="middle" font-family="Montserrat" '
        f'font-weight="bold" font-size="36" fill="{OR}" letter-spacing="4">CHEZ MAMAN</text>'
        f'<text x="870" y="270" text-anchor="middle" font-family="Montserrat" '
        f'font-weight="bold" font-size="62" fill="{CREME}" letter-spacing="3">AKOSSIWA</text>'
    )
    # Comptoir en wax.
    s.append('<rect x="520" y="640" width="640" height="22" fill="#7B4A2A"/>')
    s.append(
        '<rect x="535" y="662" width="610" height="150" fill="url(#wax-comptoir)"/>'
    )
    s.append(
        '<rect x="535" y="662" width="610" height="150" fill="none" '
        'stroke="#5A321B" stroke-width="6"/>'
    )
    for xx, c in [
        (800, "#5B3416"),
        (835, "#5B3416"),
        (870, "#2E7D32"),
        (1010, "#C62828"),
        (1040, "#F9A825"),
    ]:
        s.append(_bouteille(xx, 642, 96, c, CREME))
    return "".join(s)


def _table_et_chaises():
    s = [_chaise(890, 968, BLEU, 1), _chaise(1130, 968, "#D93A2B", -1)]
    s.append('<rect x="1000" y="842" width="12" height="126" fill="#B9C2CC"/>')
    s.append('<rect x="960" y="962" width="92" height="10" rx="4" fill="#B9C2CC"/>')
    s.append('<ellipse cx="1006" cy="838" rx="120" ry="20" fill="#F4F4F4"/>')
    s.append(
        '<ellipse cx="1006" cy="846" rx="120" ry="14" fill="#D8DDE2" opacity="0.7"/>'
    )
    # Assiette de poisson braisé.
    s.append(
        '<ellipse cx="970" cy="828" rx="56" ry="13" fill="#FFFFFF" stroke="#C9CED4" '
        'stroke-width="3"/>'
    )
    s.append(
        '<path d="M928 822 Q962 800 998 818 L1018 806 L1014 826 L1018 840 L998 828 '
        'Q962 842 928 822 Z" fill="#B5651D"/>'
    )
    s.append('<circle cx="940" cy="818" r="3.5" fill="#24140C"/>')
    s.append(
        '<path d="M952 812 l6 14 M966 810 l6 16 M980 812 l6 14" stroke="#7A3E0F" '
        'stroke-width="3"/>'
    )
    s.append(_bouteille(1056, 830, 92, "#5B3416", CREME))
    s.append(
        '<rect x="1078" y="796" width="22" height="34" rx="3" fill="#FFD98A" '
        'stroke="#FFFFFF" stroke-width="3" opacity="0.95"/>'
    )
    return "".join(s)


def _casier(x, y):
    s = [f'<g transform="translate({x} {y})">']
    for k, xx in enumerate(range(10, 150, 23)):
        c = "#5B3416" if k % 2 == 0 else "#6B3E1C"
        s.append(_bouteille(xx, -40, 70, c, CREME))
    s.append(f'<rect x="0" y="-60" width="160" height="60" rx="5" fill="{OR}"/>')
    s.append('<rect x="14" y="-46" width="40" height="14" rx="7" fill="#C98A12"/>')
    s.append('<rect x="106" y="-46" width="40" height="14" rx="7" fill="#C98A12"/>')
    s.append('<rect x="0" y="-60" width="160" height="8" fill="#C98A12"/>')
    s.append("</g>")
    return "".join(s)


def scene(largeur, hauteur, avec_vague=True, fond_vague=CREME):
    """Scène complète au format largeur × hauteur (px) ; le décor déborde du cadre."""
    corps = [DEFS]
    corps.append('<rect x="-400" y="-1000" width="2000" height="1000" fill="#FFE3A3"/>')
    corps.append('<rect x="-400" y="-1" width="2000" height="1001" fill="url(#ciel)"/>')
    corps.append('<circle cx="330" cy="330" r="230" fill="url(#halo)"/>')
    corps.append('<circle cx="330" cy="330" r="120" fill="#FFE7A3"/>')
    for cx, cy, r in [
        (120, 200, 40),
        (170, 190, 52),
        (230, 205, 36),
        (930, 110, 34),
        (980, 96, 46),
        (1040, 112, 32),
    ]:
        corps.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" opacity="0.45"/>'
        )
    # Collines lointaines et sol en latérite.
    corps.append(
        '<path d="M-400 700 Q0 600 300 660 T900 640 T1600 650 L1600 1300 '
        'L-400 1300 Z" fill="#E59A5A" opacity="0.8"/>'
    )
    corps.append('<rect x="-400" y="790" width="2000" height="600" fill="#C7683A"/>')
    corps.append(
        '<path d="M-400 790 Q600 770 1600 795 L1600 815 Q600 790 -400 812 Z" '
        'fill="#A9532B"/>'
    )
    corps.append(_palmier(60, 820, 1.25, 1))
    corps.append(_maquis())
    corps.append(_guirlande(470, 1230, 330, 26))
    corps.append(_guirlande(1230, 1600, 330, 14))
    corps.append(_casier(640, 870))
    corps.append(_table_et_chaises())
    corps.append(_akossiwa(330, 520))
    # Cadre visible : le bas de la scène reste fixe, on ajoute du ciel en haut
    # (format haut) ou du décor sur les côtés (format large).
    rapport = hauteur / largeur
    if 1200 * rapport >= 1000:
        vb_l, vb_h = 1200, 1200 * rapport
        vb_x, vb_y = 0, 1000 - vb_h
    else:
        vb_l, vb_h = 1000 / rapport, 1000
        vb_x, vb_y = 600 - vb_l / 2, 0
    if avec_vague:
        y0 = vb_y
        corps.append(
            f'<path d="M-400 {y0 - 300:.1f} L1600 {y0 - 300:.1f} L1600 {y0 + 40:.1f} '
            f"Q1350 {y0 + 95:.1f} 1100 {y0 + 55:.1f} T600 {y0 + 50:.1f} "
            f'T100 {y0 + 60:.1f} T-400 {y0 + 45:.1f} Z" fill="{fond_vague}"/>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" '
        f'viewBox="{vb_x:.1f} {vb_y:.1f} {vb_l:.1f} {vb_h:.1f}">'
        + "".join(corps)
        + "</svg>"
    )


def portrait(cote):
    """Médaillon : visage de Maman Akossiwa."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{cote}" height="{cote}" '
        'viewBox="70 230 520 520">'
        + DEFS
        + '<clipPath id="rond"><circle cx="330" cy="490" r="255"/></clipPath>'
        '<g clip-path="url(#rond)">'
        '<rect x="0" y="0" width="1200" height="1000" fill="url(#ciel)"/>'
        '<circle cx="330" cy="330" r="200" fill="url(#halo)"/>'
        + _akossiwa(330, 520)
        + "</g>"
        f'<circle cx="330" cy="490" r="250" fill="none" stroke="{OR}" stroke-width="14"/>'
        "</svg>"
    )


# --- Couverture (style « affiche ») -------------------------------------------

ROUGE = "#C8102E"
JAUNE = "#F7C531"
NOIR = "#1B1B1B"

# Kente des couvertures : blocs plus riches et plus contrastés que l’ornement
# intérieur (fond, motif, couleur principale, couleur secondaire).
KENTE_RICHE = [
    (ROUGE, "losanges", JAUNE, VERT),
    (JAUNE, "rayures", ROUGE, VERT),
    (VERT, "chevrons", JAUNE, ROUGE),
    (NOIR, "damier", JAUNE, ROUGE),
    (BLEU, "losanges", JAUNE, ROUGE),
    (JAUNE, "chevrons", VERT, NOIR),
    (ROUGE, "rayures", JAUNE, NOIR),
    (VERT, "losanges", ROUGE, JAUNE),
]


def _bloc_kente_riche(x, h, l, fond, motif, c1, c2):
    s = [f'<rect x="{x:.2f}" y="0" width="{l + 0.5:.2f}" height="{h}" fill="{fond}"/>']
    if motif == "losanges":
        cx, cy = x + l / 2, h / 2
        for r, c in [(0.42, c1), (0.3, c2), (0.18, c1), (0.08, fond)]:
            s.append(
                f'<polygon points="{cx:.2f},{cy - h * r:.2f} {cx + l * r:.2f},{cy:.2f} '
                f'{cx:.2f},{cy + h * r:.2f} {cx - l * r:.2f},{cy:.2f}" fill="{c}"/>'
            )
    elif motif == "rayures":
        for i in range(6):
            c = c1 if i % 2 == 0 else c2
            s.append(
                f'<rect x="{x + l * (0.06 + i * 0.16):.2f}" y="{h * 0.1:.2f}" '
                f'width="{l * 0.08:.2f}" height="{h * 0.8:.2f}" fill="{c}"/>'
            )
    elif motif == "chevrons":
        for j, c in enumerate((c1, c2, c1)):
            pts = []
            for i in range(5):
                yy = h * (0.2 + j * 0.3) + (h * 0.12 if i % 2 else -h * 0.04)
                pts.append(f"{x + l * i / 4:.2f},{yy:.2f}")
            s.append(
                f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" '
                f'stroke-width="{h * 0.1:.2f}" stroke-linejoin="miter"/>'
            )
    elif motif == "damier":
        n = 4
        c = h / n
        for i in range(int(l / c) + 1):
            for j in range(n):
                if (i + j) % 2 == 0:
                    coul = c1 if (i // 2 + j) % 2 == 0 else c2
                    s.append(
                        f'<rect x="{x + i * c:.2f}" y="{j * c:.2f}" '
                        f'width="{min(c, x + l - (x + i * c)):.2f}" height="{c:.2f}" '
                        f'fill="{coul}"/>'
                    )
    s.append(
        f'<rect x="{x:.2f}" y="0" width="{l * 0.04:.2f}" height="{h}" fill="{JAUNE}"/>'
    )
    return "".join(s)


def svg_kente_riche(largeur, hauteur, decalage=0):
    """Bande kente colorée des couvertures (rouge, or, vert, noir, bleu)."""
    l = hauteur * 1.5
    morceaux = []
    i, x = decalage, 0.0
    while x < largeur:
        fond, motif, c1, c2 = KENTE_RICHE[i % len(KENTE_RICHE)]
        morceaux.append(_bloc_kente_riche(x, hauteur, l, fond, motif, c1, c2))
        x += l
        i += 1
    liseres = (
        f'<rect x="0" y="0" width="{largeur}" height="{hauteur * 0.05:.2f}" '
        f'fill="{NOIR}"/><rect x="0" y="{hauteur * 0.95:.2f}" width="{largeur}" '
        f'height="{hauteur * 0.05:.2f}" fill="{NOIR}"/>'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" '
        f'viewBox="0 0 {largeur} {hauteur}">' + "".join(morceaux) + liseres + "</svg>"
    )


def _plante_en_pot(x, y, echelle=1.0):
    """Palmier nain dans un pot en terre cuite ; le pied du pot est en (x, y)."""
    s = [f'<g transform="translate({x} {y}) scale({echelle})">']
    feuille = "M0 0 C40 -30 110 -36 170 0 C120 -6 60 -4 0 0 Z"
    for angle, couleur in [
        (-160, "#2A6B3A"),
        (-135, "#3C8D4E"),
        (-110, "#4FA35F"),
        (-90, "#2A6B3A"),
        (-70, "#4FA35F"),
        (-45, "#3C8D4E"),
        (-20, "#2A6B3A"),
    ]:
        s.append(
            f'<path d="{feuille}" fill="{couleur}" '
            f'transform="translate(0 -150) rotate({angle})"/>'
        )
    s.append('<rect x="-6" y="-152" width="12" height="60" fill="#5A321B"/>')
    s.append('<path d="M-70 -110 L70 -110 L52 0 L-52 0 Z" fill="#C8622E"/>')
    s.append('<rect x="-78" y="-126" width="156" height="24" rx="6" fill="#A94E22"/>')
    s.append("</g>")
    return "".join(s)


def scene_face(largeur, hauteur):
    """Scène de la 1re de couverture : Maman Akossiwa, bras croisés, devant son maquis."""
    corps = [DEFS]
    corps.append('<rect x="-400" y="-1000" width="2000" height="1000" fill="#FFE3A3"/>')
    corps.append('<rect x="-400" y="-1" width="2000" height="1001" fill="url(#ciel)"/>')
    corps.append('<circle cx="480" cy="300" r="320" fill="url(#halo)"/>')
    corps.append(
        '<path d="M-400 700 Q0 600 300 660 T900 640 T1600 650 L1600 1300 '
        'L-400 1300 Z" fill="#E59A5A" opacity="0.8"/>'
    )
    corps.append('<rect x="-400" y="790" width="2000" height="600" fill="#D9925E"/>')
    corps.append(_palmier(40, 840, 1.3, 1))
    corps.append(
        '<g transform="translate(330 175) scale(0.78)">'
        + _maquis()
        + _guirlande(470, 1230, 330, 26)
        + _guirlande(1230, 1600, 330, 14)
        + _table_et_chaises()
        + "</g>"
    )
    corps.append(_plante_en_pot(140, 960, 1.15))
    corps.append(_akossiwa(480, 385, "croises", 1.3))
    rapport = hauteur / largeur
    if 1200 * rapport >= 1000:
        vb_l, vb_h = 1200, 1200 * rapport
        vb_x, vb_y = 0, 1000 - vb_h
    else:
        vb_l, vb_h = 1000 / rapport, 1000
        vb_x, vb_y = 600 - vb_l / 2, 0
    # Fondu crème en haut : la scène se raccorde au fond du titre.
    corps.append(
        '<linearGradient id="fondu" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{CREME}" stop-opacity="1"/>'
        f'<stop offset="1" stop-color="{CREME}" stop-opacity="0"/></linearGradient>'
        f'<rect x="-400" y="{vb_y - 1:.1f}" width="2000" height="90" fill="url(#fondu)"/>'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" '
        f'viewBox="{vb_x:.1f} {vb_y:.1f} {vb_l:.1f} {vb_h:.1f}">'
        + "".join(corps)
        + "</svg>"
    )


def svg_toque(cote, couleur=OR):
    """Toque de chef au trait."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{cote}" height="{cote}" '
        'viewBox="0 0 100 100"><g fill="#FFFFFF" stroke="' + couleur + '" '
        'stroke-width="5" stroke-linejoin="round">'
        '<path d="M28 62 C10 60 6 36 24 30 C26 12 50 6 58 20 C70 8 94 18 86 38 '
        'C98 48 88 66 74 62 Z"/>'
        '<path d="M28 62 L30 84 L72 84 L74 62 Z"/>'
        '<path d="M32 72 L70 72" fill="none"/></g></svg>'
    )


def svg_trait(largeur, hauteur, couleur):
    """Coup de pinceau en croissant, pour souligner un titre."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" '
        'viewBox="0 0 200 20" preserveAspectRatio="none">'
        f'<path d="M2 16 Q100 -4 198 8 Q100 4 2 16 Z" fill="{couleur}"/></svg>'
    )


CONTOUR_AFRIQUE = (
    "M30 5 L42 3 L55 6 L62 10 L70 12 L76 17 L80 22 L84 31 L90 40 L101 43 "
    "L97 52 L89 62 L85 72 L82 81 L77 89 L71 97 L63 104 L55 106 L50 100 L47 88 "
    "L44 76 L44 66 L40 58 L37 51 L30 48 L20 49 L12 46 L6 40 L2 32 L4 22 L12 14 "
    "L20 8 Z"
)


def svg_afrique(cote):
    """Carte stylisée de l’Afrique, entourée d’un anneau doré."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{cote}" height="{cote}" '
        'viewBox="-14 -8 130 124">'
        f'<path d="{CONTOUR_AFRIQUE}" fill="{INDIGO}"/>'
        f'<ellipse cx="93" cy="84" rx="4" ry="9" fill="{INDIGO}" '
        'transform="rotate(20 93 84)"/>'
        f'<path d="M-8 70 Q50 30 112 50" fill="none" stroke="{OR}" stroke-width="5" '
        'stroke-linecap="round"/>'
        f'<path d="M-8 70 Q20 96 70 92" fill="none" stroke="{OR}" stroke-width="3" '
        'stroke-linecap="round" opacity="0.8"/>'
        "</svg>"
    )


def en_png(svg, chemin):
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=chemin)
