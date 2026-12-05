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
    "Tu suis Maman Akossiwa, gérante d’un bar-resto de 8 tables à Lomé, "
    "semaine après semaine. Des mots simples, des calculs pas à pas, "
    "66 exercices corrigés et 4 fiches à recopier dans ton cahier."
)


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
.titre, .badge, .bandeau, .accroche, .tranche, .pilule, .slogan {
  font-family: "Montserrat", sans-serif; }
"""

ROUGE_FONCE = "#8E0B20"


def _kente(nom, largeur, hauteur, decalage=0):
    return _png(nom, ill.svg_kente_riche(_px(largeur), _px(hauteur), decalage))


def _trait(nom, largeur, hauteur, couleur):
    return _png(nom, ill.svg_trait(_px(largeur), _px(hauteur), couleur))


def _coche(u, fond, couleur, taille=3.2):
    """Pastille ronde avec une coche."""
    return (
        f'<span style="display:inline-block; width:{taille * u}in; height:{taille * u}in;'
        f" border-radius:50%; background:{fond}; color:{couleur}; text-align:center;"
        f" font-size:{taille * 0.62 * u}in; line-height:{taille * u}in; font-weight:900;"
        f' margin-right:{1.2 * u}in; vertical-align:middle">✓</span>'
    )


def _face(x, y, w, h, fp):
    """Face avant. (x, y) : coin du format fini ; fp : fond perdu (haut, droite, bas)."""
    u = w / 100  # unité relative : 1 % de la largeur
    haut_kente = 6.5 * u
    haut_bandeau = 12.5 * u
    debut_illus = 53 * u
    l_tot = w + fp
    h_illus = h - debut_illus - haut_bandeau + 0.02
    illus = _png(f"scene-face-{w}x{h}.png", ill.scene_face(_px(l_tot), _px(h_illus)))
    kente = _kente(f"kente-{w}.png", l_tot, haut_kente + fp)
    toque = _png("toque.png", ill.svg_toque(_px(15 * u)))
    trait = _trait(f"trait-or-{w}.png", 44 * u, 2.2 * u, ill.OR)
    auteurs = " <span style='color:{0}'>•</span> ".format(ill.OR).join(
        f"{html.escape(p)} <b>{html.escape(n.upper())}</b>"
        for p, n in (a.split(" ", 1) for a in AUTEURS)
    )
    titre = "".join(f"<div>{html.escape(t)}</div>" for t in TITRE_LIGNES[:-1])
    atouts = " ".join(
        f'<span style="color:{ill.OR}">✓</span>&#160;{t}&#160;&#160;'
        for t in ("Conseils pratiques", "Exemples concrets", "Outils de gestion")
    )
    return f"""
<div style="position:absolute; left:{x}in; top:{y - fp}in; width:{l_tot}in;
            height:{h + 2 * fp}in; background:{ill.CREME}; overflow:hidden">
  <img src="file://{illus}" style="position:absolute; left:0;
       top:{fp + debut_illus}in; width:{l_tot}in; height:{h_illus}in"/>
  <img src="file://{kente}" style="position:absolute; left:0; top:0;
       width:{l_tot}in; height:{haut_kente + fp}in"/>
  <div style="position:absolute; left:0; width:{w}in; top:{fp + haut_kente - 2.6 * u}in;
       text-align:center">
    <span class="pilule" style="display:inline-block; background:{ill.INDIGO};
          color:#FFFFFF; border:{0.5 * u}in solid {ill.OR}; border-radius:{4 * u}in;
          padding:{0.9 * u}in {4 * u}in; font-size:{2.7 * u}in; font-weight:500;
          letter-spacing:0.01em">
      <span style="color:{ill.OR}">—</span>&#160; {auteurs} &#160;<span
        style="color:{ill.OR}">—</span></span>
  </div>
  <img src="file://{toque}" style="position:absolute; left:{4.5 * u}in;
       top:{fp + haut_kente + 6.5 * u}in; width:{15 * u}in; height:{15 * u}in;
       transform:rotate(-14deg)"/>
  <div class="titre" style="position:absolute; left:{14 * u}in; width:{w - 20 * u}in;
       top:{fp + haut_kente + 5.6 * u}in; text-align:center; line-height:1.0;
       font-weight:900; color:{ill.INDIGO}; font-size:{9.6 * u}in;
       letter-spacing:-0.01em">{titre}</div>
  <div class="titre" style="position:absolute; left:{8 * u}in; width:{w - 16 * u}in;
       top:{fp + haut_kente + 25.6 * u}in; height:{12.6 * u}in;
       background:linear-gradient({ROUGE_FONCE}, {ill.ROUGE} 30%, {ill.ROUGE} 70%,
       {ROUGE_FONCE}); border-radius:{2.4 * u}in; box-shadow:{0.6 * u}in {0.8 * u}in 0
       {ROUGE_FONCE}; text-align:center; color:#FFFFFF; font-weight:900;
       font-style:italic; font-size:{9.4 * u}in; line-height:{12 * u}in;
       letter-spacing:-0.01em">{html.escape(TITRE_LIGNES[-1])}</div>
  <div style="position:absolute; left:{8 * u}in; width:{w - 16 * u}in;
       top:{fp + haut_kente + 40.6 * u}in; text-align:center; font-style:italic;
       font-weight:900; font-size:{3.1 * u}in; line-height:1.25; color:{ill.INDIGO}">
    {SOUS_TITRE_COUVERTURE}
  </div>
  <img src="file://{trait}" style="position:absolute; left:{28 * u}in;
       top:{fp + haut_kente + 49.4 * u}in; width:{44 * u}in; height:{2.2 * u}in"/>
  <div class="badge" style="position:absolute; left:{3 * u}in;
       top:{fp + debut_illus + 9 * u}in; width:{25 * u}in; height:{25 * u}in;
       border-radius:50%; background:radial-gradient(circle at 40% 35%, #E8323F,
       {ill.ROUGE} 55%, {ROUGE_FONCE}); color:#FFFFFF;
       border:{1.1 * u}in solid {ill.OR}; box-shadow:0 0 0 {0.4 * u}in {ROUGE_FONCE};
       text-align:center; transform:rotate(-6deg); box-sizing:border-box">
    <div style="padding-top:{2.6 * u}in; color:{ill.JAUNE}; font-size:{2.4 * u}in;
         letter-spacing:0.1em">★★★</div>
    <div style="font-weight:900; font-size:{3 * u}in; line-height:1.05">
      66 exercices<br/>corrigés</div>
    <div style="font-weight:800; font-size:{2.6 * u}in; margin-top:{0.6 * u}in;
         line-height:1.1; color:{ill.JAUNE}">+ 4 fiches<br/>à recopier</div>
  </div>
  <div class="bandeau" style="position:absolute; left:{26 * u}in;
       top:{fp + h - haut_bandeau - 5.4 * u}in; width:{w}in; height:{5.6 * u}in;
       background:{ill.INDIGO}; border-top:{0.6 * u}in solid {ill.OR};
       transform:skewX(-18deg); transform-origin:0 100%"></div>
  <div class="bandeau" style="position:absolute; left:{27 * u}in;
       top:{fp + h - haut_bandeau - 4.6 * u}in; width:{w - 27 * u}in;
       text-align:center; color:#FFFFFF; font-style:italic; font-weight:700;
       font-size:{2.1 * u}in; line-height:{4.6 * u}in; white-space:nowrap">
    {atouts}</div>
  <div class="bandeau" style="position:absolute; left:0; top:{fp + h - haut_bandeau}in;
       width:{l_tot}in; height:{haut_bandeau + fp}in; background:{ill.INDIGO};
       border-top:{0.5 * u}in solid {ill.OR}">
    <div style="padding:{2.6 * u}in {fp + 6 * u}in 0 {6 * u}in; text-align:center;
         color:#FFFFFF; font-weight:700; font-size:{2.5 * u}in; line-height:1.35">
      Un guide <span style="color:{ill.OR}">pratique</span> destiné aux
      <span style="color:{ill.OR}">entrepreneurs</span>,<br/>gérants et propriétaires
      de bars-restaurants d’<span style="color:{ill.OR}">Afrique de l’Ouest</span>.
    </div>
  </div>
</div>
"""


def _quatrieme(x, y, w, h, fp):
    """Quatrième de couverture. Le coin bas droit reste libre pour le code-barres."""
    u = w / 100
    haut_kente = 6.5 * u
    l_tot = w + fp
    kente = _kente(f"kente4-{w}.png", l_tot, haut_kente + fp, 3)
    kente_bas = _kente(f"kente4-bas-{w}.png", l_tot, haut_kente + fp, 5)
    portrait = _png("portrait.png", ill.portrait(_px(25 * u)))
    afrique = _png("afrique.png", ill.svg_afrique(_px(20 * u)))
    trait_or = _trait(f"trait4-or-{w}.png", 48 * u, 2.4 * u, ill.OR)
    trait_rouge = _trait(f"trait4-rouge-{w}.png", 52 * u, 2.4 * u, ill.ROUGE)
    puces = "".join(
        f'<li style="margin-bottom:{0.6 * u}in">{_coche(u, ill.OR, ill.INDIGO)}'
        f"{html.escape(p[0].upper() + p[1:])}</li>"
        for p in PROMESSES
    )
    mots = "".join(
        f'<td style="padding:0 {4 * u}in {0.4 * u}in 0"><span style="color:{ill.ROUGE};'
        f' font-weight:900">✓</span>&#160;{m}</td>' + ("</tr><tr>" if i == 1 else "")
        for i, m in enumerate(("Gestion", "Rentabilité", "Développement", "Réussite"))
    )
    return f"""
<div style="position:absolute; left:{x - fp}in; top:{y - fp}in; width:{l_tot}in;
            height:{h + 2 * fp}in; background:{ill.CREME}; overflow:hidden">
  <img src="file://{kente}" style="position:absolute; left:0; top:0;
       width:{l_tot}in; height:{haut_kente + fp}in"/>
  <img src="file://{kente_bas}" style="position:absolute; left:0;
       top:{fp + h - haut_kente}in; width:{l_tot}in; height:{haut_kente + fp}in"/>
  <div style="position:absolute; right:{6 * u}in; top:{fp + haut_kente + 3.5 * u}in;
       width:{25 * u}in; height:{25 * u}in; border-radius:50%; background:{ill.JAUNE};
       box-shadow:0 0 0 {0.7 * u}in {ill.OR}">
    <img src="file://{portrait}" style="width:{25 * u}in; height:{25 * u}in"/></div>
  <div class="accroche" style="position:absolute; left:{fp + 7 * u}in;
       top:{fp + haut_kente + 5 * u}in; width:{62 * u}in; font-weight:900;
       white-space:nowrap; font-size:{4.3 * u}in; line-height:1.12; color:{ill.ROUGE}; text-align:center">
    Ton bar est plein…<br/>mais ta poche est vide ?</div>
  <img src="file://{trait_or}" style="position:absolute; left:{fp + 12 * u}in;
       top:{fp + haut_kente + 17.5 * u}in; width:{48 * u}in; height:{2.4 * u}in"/>
  <div style="position:absolute; left:{fp + 7 * u}in; width:{w - 14 * u}in;
       top:{fp + haut_kente + 24 * u}in; color:#2B2118">
    <p style="font-size:{2.4 * u}in; line-height:1.4; margin:0 0 {2 * u}in 0; width:{w - 42 * u}in">
      {html.escape(PRESENTATION)}</p>
    <div class="pilule" style="display:inline-block; background:{ill.INDIGO};
         color:#FFFFFF; font-weight:800; font-size:{2.7 * u}in;
         border-radius:{3 * u}in; padding:{0.9 * u}in {3.4 * u}in;
         margin-bottom:{1.4 * u}in">Avec ce guide, tu vas apprendre à :</div>
    <ul style="list-style:none; padding:0; margin:0 0 {2.4 * u}in 0;
        font-size:{2.45 * u}in; line-height:1.3">{puces}</ul>
    <div style="background:linear-gradient(#FCE29A, #F9D36B); border-radius:{2 * u}in;
         padding:{1.6 * u}in {3 * u}in; font-size:{2.35 * u}in; line-height:1.4;
         text-align:center; color:#2B2118; box-shadow:0 {0.4 * u}in 0 {ill.OR}">
      {html.escape(AVEC)}</div>
  </div>
  <div class="slogan" style="position:absolute; left:{fp + 7 * u}in;
       top:{fp + h - haut_kente - 24 * u}in; width:{62 * u}in; font-weight:900;
       font-style:italic; font-size:{4.4 * u}in; line-height:1.15;
       color:{ill.INDIGO}">Réussis ton bar-resto<br/>et construis ton avenir !</div>
  <img src="file://{trait_rouge}" style="position:absolute; left:{fp + 7 * u}in;
       top:{fp + h - haut_kente - 13.4 * u}in; width:{52 * u}in; height:{2.4 * u}in"/>
  <div class="slogan" style="position:absolute; left:{fp + 9 * u}in;
       top:{fp + h - haut_kente - 10 * u}in; font-weight:700; font-size:{2.3 * u}in;
       line-height:1.25; color:#2B2118"><table style="border-collapse:collapse;
       font-size:inherit"><tr>{mots}</tr></table></div>
  <img src="file://{afrique}" style="position:absolute; left:{fp + 73 * u}in;
       top:{fp + h - haut_kente - 31 * u}in; width:{18 * u}in; height:{18 * u}in"/>
</div>
"""


def _tranche(x, y, epaisseur, h, fp, pages):
    """Tranche : texte seulement à partir de 79 pages (règle KDP)."""
    kente_h = 0.9
    kente = _png(
        f"kente-tranche-{epaisseur:.3f}.png",
        ill.svg_kente_riche(_px(kente_h + fp), _px(epaisseur), 2),
    )
    texte = ""
    if pages >= 79:
        long_texte = h - 2 * (kente_h + 0.25)
        taille = min(0.16, epaisseur * 0.42)
        texte = f"""
  <div class="tranche" style="position:absolute; left:{epaisseur}in;
       top:{fp + kente_h + 0.25}in; width:{long_texte}in; height:{epaisseur}in;
       transform-origin:0 0; transform:rotate(90deg);
       display:flex; align-items:center; justify-content:center; gap:0.18in;
       color:#FFFFFF; white-space:nowrap">
    <span style="font-weight:900; font-size:{taille}in">Gérer et rentabiliser
      son bar-resto</span>
    <span style="color:{ill.OR}; font-size:{taille * 0.8}in">◆</span>
    <span style="font-weight:600; font-size:{taille * 0.8}in; color:{ill.OR}">
      F. TCHANTAGUE • L. LAURÉOTE</span>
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
