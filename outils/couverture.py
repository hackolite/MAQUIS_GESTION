"""Couvertures : face avant, quatrième de couverture, tranche (KDP) et Kindle.

Toutes les mesures sont en pouces (unité KDP). Le texte reste vectoriel
(WeasyPrint) ; les illustrations sont des PNG haute définition (CairoSVG).
"""

import html
import os
import subprocess
import tempfile

from weasyprint import HTML

import illustration as ill

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIER_TMP = tempfile.mkdtemp(prefix="couverture-")

TITRE_LIGNES = ["Gérer et", "rentabiliser", "son bar-resto"]
SOUS_TITRE = (
    "Le guide terrain pour gagner vraiment sa vie avec son bar-resto "
    "en Afrique de l’Ouest"
)
SOUS_TITRE_COUVERTURE = (
    "Le guide terrain pour gagner vraiment sa vie<br/>"
    "avec son bar-resto en Afrique de l’Ouest"
)
AUTEURS = ["Florence Tchantague", "Loïc Lauréote"]

LARGEUR, HAUTEUR = 8.0, 10.0  # format broché : 8 × 10 po (20,32 × 25,4 cm)
FOND_PERDU = 0.125
DPI = 300

# Épaisseur de papier KDP (pouces par page).
PAPIERS = {
    "blanc": 0.002252,  # noir et blanc, papier blanc
    "creme": 0.0025,  # noir et blanc, papier crème
    "couleur": 0.002347,  # couleur standard ou premium
}

ACCROCHE = "Ton bar est plein… mais ta poche est vide ?"
PRESENTATION = (
    "Tu travailles du matin jusqu’à tard la nuit. Tes tables sont pleines. "
    "Et pourtant, à la fin du mois, l’argent n’est pas là. Ce n’est pas une "
    "question de courage : l’argent part par de petits trous que personne ne voit."
)
PROMESSES = [
    "séparer l’argent du bar et l’argent de la maison ;",
    "tenir ton cahier en 10 minutes par soir ;",
    "compter tes casiers et ne jamais manquer de boissons ;",
    "calculer le coût d’un plat et fixer des prix qui rapportent ;",
    "encadrer tes employées et dire non au crédit sans perdre tes clients ;",
    "grandir pas à pas, sans te mettre en danger.",
]
AVEC = (
    "Je suis Florence Tchantague, gérante du restaurant «\u00a0L’Essence des Saveurs\u00a0». "
    "Dans ce guide, je partage avec toi ce que le terrain m’a appris. Tu suivras "
    "Maman Akossiwa, gérante d’un bar-resto à Lomé, semaine après semaine : "
    "des calculs simples, 66 exercices corrigés et 4 fiches à recopier."
)
SLOGAN = "Réussis ton bar-resto et construis ton avenir !"


def epaisseur_dos(pages, papier):
    return pages * PAPIERS[papier]


def _png(nom, svg):
    chemin = os.path.join(DOSSIER_TMP, nom)
    ill.en_png(svg, chemin)
    return chemin


def _px(pouces):
    return max(1, round(pouces * DPI))


POLICES = """
body { margin: 0; font-family: "Lato", sans-serif; }
.titre, .badge, .bandeau, .accroche, .tranche { font-family: "Montserrat", sans-serif; }
"""


def _face(x, y, w, h, fp):
    """Face avant. (x, y) : coin du format fini ; fp : fond perdu (haut, droite, bas)."""
    u = w / 100  # unité relative : 1 % de la largeur
    haut_kente = 5.2 * u
    haut_bandeau = 11 * u
    debut_illus = 41 * u
    l_tot = w + fp
    h_illus = h - debut_illus - haut_bandeau + 0.02
    illus = _png(
        f"scene-{w}x{h}.png", ill.scene(_px(l_tot), _px(h_illus), True, ill.CREME)
    )
    kente = _png(f"kente-{w}.png", ill.svg_kente(_px(l_tot), _px(haut_kente + fp)))
    kente_bas = _png(f"kente-bas-{w}.png", ill.svg_kente(_px(l_tot), _px(1.6 * u), 3))
    auteurs = " <span class='point'>•</span> ".join(html.escape(a) for a in AUTEURS)
    titre = "".join(
        f'<div class="l{i}">{html.escape(t)}</div>' for i, t in enumerate(TITRE_LIGNES)
    )
    return f"""
<div style="position:absolute; left:{x}in; top:{y - fp}in; width:{l_tot}in;
            height:{h + 2 * fp}in; background:{ill.CREME}; overflow:hidden">
  <img src="file://{illus}" style="position:absolute; left:0;
       top:{fp + debut_illus}in; width:{l_tot}in; height:{h_illus}in"/>
  <img src="file://{kente}" style="position:absolute; left:0; top:0;
       width:{l_tot}in; height:{haut_kente + fp}in"/>
  <div class="titre" style="position:absolute; left:{6 * u}in; width:{w - 12 * u}in;
       top:{fp + haut_kente + 3.2 * u}in; text-align:center; line-height:1.02;
       font-weight:800; color:{ill.INDIGO}">
    <div style="font-size:{8.6 * u}in">{titre}</div>
  </div>
  <div style="position:absolute; left:{10 * u}in; width:{w - 20 * u}in;
       top:{fp + haut_kente + 30.4 * u}in; text-align:center; font-style:italic;
       font-size:{2.9 * u}in; line-height:1.3; color:#5A3A22">
    {SOUS_TITRE_COUVERTURE}
  </div>
  <div class="badge" style="position:absolute; left:{4 * u}in;
       top:{fp + debut_illus + 5 * u}in; width:{24 * u}in; height:{24 * u}in;
       border-radius:50%; background:{ill.TERRE}; color:#FFFFFF;
       border:{0.8 * u}in solid {ill.OR}; text-align:center;
       transform:rotate(-8deg); box-sizing:border-box">
    <div style="padding-top:{5.6 * u}in; font-weight:800; font-size:{2.7 * u}in;
         line-height:1.05">66 exercices<br/>corrigés</div>
    <div style="font-weight:600; font-size:{2 * u}in; margin-top:{0.8 * u}in;
         line-height:1.1; color:{ill.CREME}">+ 4 fiches<br/>à recopier</div>
  </div>
  <img src="file://{kente_bas}" style="position:absolute; left:0;
       top:{fp + h - haut_bandeau - 1.6 * u}in; width:{l_tot}in; height:{1.6 * u}in"/>
  <div class="bandeau" style="position:absolute; left:0; top:{fp + h - haut_bandeau}in;
       width:{l_tot}in; height:{haut_bandeau + fp}in; background:{ill.INDIGO}">
    <div style="padding-top:{3.2 * u}in; padding-right:{fp}in; text-align:center;
         color:{ill.CREME}; font-weight:600; font-size:{3.3 * u}in; letter-spacing:0.02em">
      {auteurs}
    </div>
  </div>
</div>
"""


def _quatrieme(x, y, w, h, fp):
    """Quatrième de couverture. Le coin bas droit reste libre pour le code-barres."""
    u = w / 100
    haut_kente = 5.2 * u
    haut_bandeau = 11 * u
    l_tot = w + fp
    kente = _png(f"kente4-{w}.png", ill.svg_kente(_px(l_tot), _px(haut_kente + fp), 5))
    kente_bas = _png(f"kente4-bas-{w}.png", ill.svg_kente(_px(l_tot), _px(1.6 * u), 1))
    portrait = _png("portrait.png", ill.portrait(_px(24 * u)))
    puces = "".join(
        f'<li style="margin-bottom:{0.5 * u}in"><span style="display:inline-block;'
        f" width:{2.6 * u}in; height:{2.6 * u}in; border-radius:50%;"
        f" background:{ill.OR}; color:{ill.INDIGO}; text-align:center;"
        f" font-size:{1.7 * u}in; line-height:{2.6 * u}in; font-weight:800;"
        f' margin-right:{1.4 * u}in; vertical-align:middle">✔</span>'
        f"{html.escape(p)}</li>"
        for p in PROMESSES
    )
    return f"""
<div style="position:absolute; left:{x - fp}in; top:{y - fp}in; width:{l_tot}in;
            height:{h + 2 * fp}in; background:{ill.CREME}; overflow:hidden">
  <img src="file://{kente}" style="position:absolute; left:0; top:0;
       width:{l_tot}in; height:{haut_kente + fp}in"/>
  <div style="position:absolute; left:{fp + 8 * u}in; width:{w - 16 * u}in;
       top:{fp + haut_kente + 6 * u}in; color:#2B2118">
    <img src="file://{portrait}" style="float:right; width:{24 * u}in;
         height:{24 * u}in; margin:0 0 {2 * u}in {3 * u}in"/>
    <div class="accroche" style="font-weight:800; font-size:{5.2 * u}in;
         line-height:1.15; color:{ill.TERRE}">
      {html.escape(ACCROCHE)}
    </div>
    <div style="width:{30 * u}in; height:{0.7 * u}in; border-radius:{0.35 * u}in;
         background:{ill.OR}; margin:{1.6 * u}in 0 {2.6 * u}in 0"></div>
    <p style="font-size:{2.45 * u}in; line-height:1.45; margin:0 0 {3 * u}in 0">
      {html.escape(PRESENTATION)}</p>
    <div class="accroche" style="clear:both; display:inline-block;
       background:{ill.INDIGO}; color:{ill.CREME}; font-weight:700;
       font-size:{2.6 * u}in; padding:{0.9 * u}in {3 * u}in;
       border-radius:{3 * u}in; margin:0 0 {2 * u}in 0">
      Avec ce guide, tu vas apprendre à :</div>
    <ul style="list-style:none; padding:0; margin:0 0 {2.4 * u}in 0;
        font-size:{2.4 * u}in; line-height:1.35">{puces}</ul>
    <div style="background:#FBE3A8; border:{0.3 * u}in solid {ill.OR};
         border-radius:{2 * u}in; padding:{2.2 * u}in {3 * u}in;
         font-size:{2.35 * u}in; line-height:1.45">
      {html.escape(AVEC)}</div>
    <div class="accroche" style="margin-top:{2.8 * u}in; width:{50 * u}in;
         font-weight:800; font-style:italic; font-size:{3.3 * u}in;
         line-height:1.2; color:{ill.INDIGO}">
      {html.escape(SLOGAN)}</div>
    <div style="width:{34 * u}in; height:{0.6 * u}in; border-radius:{0.3 * u}in;
         background:{ill.TERRE}; margin-top:{1.4 * u}in"></div>
  </div>
  <img src="file://{kente_bas}" style="position:absolute; left:0;
       top:{fp + h - haut_bandeau - 1.6 * u}in; width:{l_tot}in; height:{1.6 * u}in"/>
  <div class="bandeau" style="position:absolute; left:0; top:{fp + h - haut_bandeau}in;
       width:{l_tot}in; height:{haut_bandeau + fp}in; background:{ill.INDIGO}">
    <div style="padding:{3.8 * u}in 0 0 {fp + 8 * u}in; color:{ill.OR};
         font-weight:700; font-size:{2.4 * u}in; letter-spacing:0.08em">
      GESTION • AFRIQUE DE L’OUEST • TOGO</div>
  </div>
</div>
"""


def _tranche(x, y, epaisseur, h, fp, pages):
    """Tranche : texte seulement à partir de 79 pages (règle KDP)."""
    kente_h = 0.9
    kente = _png(
        f"kente-tranche-{epaisseur:.3f}.png",
        ill.svg_kente(_px(kente_h + fp), _px(epaisseur), 2),
    )
    texte = ""
    if pages >= 79:
        long_texte = h - 2 * (kente_h + 0.25)
        taille = min(0.16, epaisseur * 0.42)
        texte = f"""
  <div class="tranche" style="position:absolute; left:{epaisseur}in;
       top:{fp + kente_h + 0.25}in; width:{long_texte}in; height:{epaisseur}in;
       transform-origin:0 0; transform:rotate(90deg);
       display:flex; align-items:center; justify-content:space-between;
       color:{ill.CREME}; white-space:nowrap">
    <span style="font-weight:800; font-size:{taille}in">Gérer et rentabiliser
      son bar-resto</span>
    <span style="font-weight:600; font-size:{taille * 0.78}in; color:{ill.OR}">
      F. Tchantague • L. Lauréote</span>
  </div>"""
    return f"""
<div style="position:absolute; left:{x}in; top:{y - fp}in; width:{epaisseur}in;
            height:{h + 2 * fp}in; background:{ill.INDIGO}; overflow:hidden">
  <div style="position:absolute; left:{epaisseur}in; top:0; width:{kente_h + fp}in;
       height:{epaisseur}in; transform-origin:0 0; transform:rotate(90deg)">
    <img src="file://{kente}" style="width:{kente_h + fp}in; height:{epaisseur}in"/></div>
  <div style="position:absolute; left:{epaisseur}in; top:{h + fp - kente_h}in;
       width:{kente_h + fp}in; height:{epaisseur}in; transform-origin:0 0;
       transform:rotate(90deg)">
    <img src="file://{kente}" style="width:{kente_h + fp}in; height:{epaisseur}in"/></div>
  {texte}
</div>
"""


def _document(largeur, hauteur, corps):
    return (
        '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"/><style>'
        f"@page {{ size: {largeur}in {hauteur}in; margin: 0 }}"
        + POLICES
        + f'</style></head><body><div style="position:relative; width:{largeur}in; '
        f'height:{hauteur}in; overflow:hidden">{corps}</div></body></html>'
    )


def couverture_kdp(chemin, pages, papier):
    """Couverture complète (4e + tranche + 1re) avec fond perdu, pour KDP broché."""
    dos = epaisseur_dos(pages, papier)
    fp = FOND_PERDU
    largeur = 2 * fp + 2 * LARGEUR + dos
    hauteur = HAUTEUR + 2 * fp
    corps = (
        _quatrieme(fp, fp, LARGEUR, HAUTEUR, fp)
        + _tranche(fp + LARGEUR, fp, dos, HAUTEUR, fp, pages)
        + _face(fp + LARGEUR + dos, fp, LARGEUR, HAUTEUR, fp)
    )
    HTML(string=_document(largeur, hauteur, corps), base_url=RACINE).write_pdf(chemin)
    return largeur, hauteur, dos


def face_seule(chemin, largeur=LARGEUR, hauteur=HAUTEUR):
    """Première de couverture seule, au format fini (sans fond perdu)."""
    HTML(
        string=_document(largeur, hauteur, _face(0, 0, largeur, hauteur, 0)),
        base_url=RACINE,
    ).write_pdf(chemin)


def quatrieme_seule(chemin, largeur=LARGEUR, hauteur=HAUTEUR):
    HTML(
        string=_document(largeur, hauteur, _quatrieme(0, 0, largeur, hauteur, 0)),
        base_url=RACINE,
    ).write_pdf(chemin)


def couverture_kindle(chemin_jpg):
    """Couverture Kindle : 1600 × 2560 px (rapport 1,6), JPEG RVB."""
    from PIL import Image

    largeur, hauteur = 5.0, 8.0
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "kindle.pdf")
        face_seule(pdf, largeur, hauteur)
        subprocess.run(
            [
                "pdftoppm",
                "-r",
                "320",
                "-png",
                "-singlefile",
                pdf,
                os.path.join(tmp, "kindle"),
            ],
            check=True,
        )
        image = Image.open(os.path.join(tmp, "kindle.png")).convert("RGB")
        image = image.resize((1600, 2560), Image.LANCZOS)
        image.save(chemin_jpg, "JPEG", quality=92, dpi=(320, 320))
