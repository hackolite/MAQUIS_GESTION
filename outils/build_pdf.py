"""Produit les fichiers d’impression et le PDF complet à partir de l’EPUB.

Sorties (dossier publication/) :
- kdp-broche/interieur-couleur.pdf et interieur-noir-et-blanc.pdf :
  intérieur 8 × 10 po (20,32 × 25,4 cm), sans fond perdu, marges miroir ;
- kdp-broche/couverture-couleur.pdf et couverture-noir-et-blanc.pdf :
  couverture complète (4e + tranche + 1re) avec fond perdu, dont la
  tranche est calculée sur le nombre de pages de l’intérieur ;
- pdf/…-livre-complet.pdf : le livre seul (intérieur couleur) ;
- pdf/…-avec-couverture.pdf : 1re de couverture + livre + 4e de couverture.

Lancer d’abord build_epub.py.
"""

import html
import os
import re
import shutil
import sys
import tempfile
import zipfile

from PIL import Image
from pypdf import PdfReader, PdfWriter
from weasyprint import CSS, HTML

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import couverture  # noqa: E402
import illustration as ill  # noqa: E402

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOM = "gerer-et-rentabiliser-son-bar-resto"
EPUB = os.path.join(RACINE, f"{NOM}.epub")
PUBLICATION = os.path.join(RACINE, "publication")
DOSSIER_KDP = os.path.join(PUBLICATION, "kdp-broche")
DOSSIER_PDF = os.path.join(PUBLICATION, "pdf")
TITRE_LIVRE = "Gérer et rentabiliser son bar-resto"

PALETTES = {
    "couleur": {
        "titre": ill.INDIGO,
        "accent": ill.ORANGE,
        "texte": "#1F1A17",
        "bleu": ill.BLEU,
        "bleu-fond": "#EAF1FA",
        "orange-fond": "#FDF0E4",
        "terre": ill.TERRE,
        "terre-fond": "#FBEAE4",
        "or": ill.OR,
        "or-fond": "#FFF6E2",
        "vert": ill.VERT,
        "vert-fond": "#EDF6EF",
        "gris": "#5E554E",
        "filet": "#C9D6E6",
    },
    # Pour l’impression noir et blanc : gris neutres, aucun aplat trop foncé.
    "noir-et-blanc": {
        "titre": "#000000",
        "accent": "#3C3C3C",
        "texte": "#000000",
        "bleu": "#2E2E2E",
        "bleu-fond": "#F0F0F0",
        "orange-fond": "#EBEBEB",
        "terre": "#1E1E1E",
        "terre-fond": "#E6E6E6",
        "or": "#6E6E6E",
        "or-fond": "#F3F3F3",
        "vert": "#4A4A4A",
        "vert-fond": "#F0F0F0",
        "gris": "#4A4A4A",
        "filet": "#BDBDBD",
    },
}

CSS_IMPRESSION = """
@page {
  size: 8in 10in;
  margin: 0.8in 0.65in 0.85in 0.85in;
  @bottom-right {
    content: counter(page); font-family: "Montserrat"; font-weight: 600;
    font-size: 9pt; color: {accent}; vertical-align: top; padding-top: 0.2in;
  }
  @top-right {
    content: string(chapitre); font-family: "Montserrat"; font-size: 8pt;
    color: {gris}; vertical-align: bottom; padding-bottom: 0.18in;
  }
}
@page :left {
  margin: 0.8in 0.85in 0.85in 0.65in;
  @bottom-right { content: none; }
  @top-right { content: none; }
  @bottom-left {
    content: counter(page); font-family: "Montserrat"; font-weight: 600;
    font-size: 9pt; color: {accent}; vertical-align: top; padding-top: 0.2in;
  }
  @top-left {
    content: "Gérer et rentabiliser son bar-resto"; font-family: "Montserrat";
    font-size: 8pt; color: {gris}; vertical-align: bottom; padding-bottom: 0.18in;
  }
}
@page :blank {
  @top-left { content: none; } @top-right { content: none; }
  @bottom-left { content: none; } @bottom-right { content: none; }
}
@page liminaire {
  @top-left { content: none; } @top-right { content: none; }
  @bottom-left { content: none; } @bottom-right { content: none; }
}
@page chapitre:nth(1 of chapitre) {
  @top-left { content: none; } @top-right { content: none; }
}

html { color: {texte}; }
body {
  font-family: "Lato", sans-serif; font-size: 12pt; line-height: 1.5;
  margin: 0; hyphens: manual;
}
p, li { orphans: 3; widows: 3; }
p { margin: 0 0 0.75em 0; }
strong { font-weight: 700; }
h1, h2, h3, .numero, th { font-family: "Montserrat", sans-serif; }
h1 { bookmark-level: 1; }
h2 { bookmark-level: 2; }
h3 { bookmark-level: none; }

.fichier { break-before: page; }
.fichier.chapitre { break-before: right; page: chapitre; }
.fichier.liminaire { page: liminaire; }

/* Ouverture de chapitre */
.ornement { display: block; width: 100%; height: 0.26in; margin: 0.35in 0 0.3in 0; }
.fichier.chapitre h1 {
  string-set: chapitre attr(data-titre);
  border: none; margin: 0 0 1.1em 0; padding: 0;
  font-size: 23pt; line-height: 1.2; font-weight: 800; color: {titre};
  break-before: avoid;
}
.numero {
  display: block; font-size: 11pt; font-weight: 700; letter-spacing: 0.18em;
  text-transform: uppercase; color: {accent}; margin-bottom: 0.35em;
}
.fichier.chapitre h1::after {
  content: ""; display: block; width: 1.1in; height: 4pt; margin-top: 0.45em;
  background: {accent}; border-radius: 2pt;
}

h2 {
  font-size: 14pt; line-height: 1.3; font-weight: 700; color: {accent};
  margin: 1.5em 0 0.55em 0; break-after: avoid;
}
h2.nouvelle-page { break-before: page; margin-top: 0; }
h2.nouvelle-page::before {
  content: ""; display: block; height: 0.14in; margin-bottom: 0.25in;
  background-image: url({kente}); background-size: auto 100%;
}
h3 {
  font-size: 12pt; line-height: 1.3; font-weight: 700; color: {titre};
  margin: 1.3em 0 0.5em 0; break-after: avoid;
}
ul, ol { margin: 0 0 0.8em 0; padding-left: 1.4em; }
li { margin-bottom: 0.25em; }
ul li::marker { color: {accent}; }

/* Encadrés */
.encadre {
  margin: 1em 0 1.1em 0; padding: 0.12in 0.18in 0.04in 0.18in;
  border-left: 5pt solid {bleu}; border-radius: 0 5pt 5pt 0;
  background: {bleu-fond}; break-inside: avoid;
}
.encadre > p:first-child {
  font-family: "Montserrat"; font-size: 9pt; font-weight: 800;
  letter-spacing: 0.08em; text-transform: uppercase; color: {bleu};
  margin-bottom: 0.45em; break-after: avoid;
}
.encadre > p:first-child strong { font-weight: 800; }
.encadre.retenir { border-left-color: {accent}; background: {orange-fond}; }
.encadre.retenir > p:first-child { color: {accent}; }
.encadre.attention { border-left-color: {terre}; background: {terre-fond}; }
.encadre.attention > p:first-child { color: {terre}; }
.encadre.resume { border-left-color: {or}; background: {or-fond}; }
.encadre.resume > p:first-child { color: {titre}; }
.encadre.exercice {
  border: 1.5pt solid {accent}; border-left-width: 5pt; background: #FFFFFF;
}
.encadre.exercice > p:first-child { color: {accent}; }
.encadre.reponse {
  border-left: 5pt dotted {vert}; background: {vert-fond}; margin-left: 0.3in;
}
.encadre.reponse > p:first-child { color: {vert}; }
.encadre.citation {
  border-left-color: {or}; background: none; font-style: italic;
}
.encadre.citation > p:first-child {
  font-family: inherit; font-size: inherit; letter-spacing: 0; text-transform: none;
  color: inherit; font-weight: inherit;
}
.encadre ul { margin-bottom: 0.6em; }
.essaie { font-style: italic; color: {gris}; margin-left: 0.1in; }

/* Tableaux et fiches */
table {
  width: 100%; border-collapse: collapse; margin: 0.3em 0 1.1em 0;
  table-layout: fixed; font-size: 10.5pt; line-height: 1.35;
}
tr { break-inside: avoid; }
th, td {
  border: 0.75pt solid {filet}; padding: 0.06in 0.08in; text-align: left;
  vertical-align: top; overflow-wrap: break-word;
}
th {
  background: {bleu-fond}; color: {titre}; font-size: 9pt; font-weight: 700;
  border-bottom: 2pt solid {accent};
}
tbody tr:nth-child(even) td { background: #FAFAFA; }
table.fiche-vide td { height: 0.42in; vertical-align: middle; background: #FFFFFF; }
table.fiche-vide { break-inside: avoid; }

/* Pages liminaires */
.page-titre { text-align: center; padding-top: 0.5in; }
.page-titre .ornement { margin: 0 auto 0.6in auto; }
.fichier .page-titre h1.titre {
  font-size: 32pt; font-weight: 800; line-height: 1.15; color: {titre};
  border: none; margin: 0;
}
.page-titre .sous-titre {
  font-size: 14pt; font-style: italic; color: {accent}; margin: 0.35in 0.4in 0 0.4in;
}
.page-titre .autrice {
  font-family: "Montserrat"; font-size: 13pt; font-weight: 600; margin: 0.1in 0 0 0;
}
.page-titre .sous-titre + .autrice { margin-top: 0.9in; }
.portrait { display: block; width: 1.8in; height: 1.8in; margin: 0.8in auto 0 auto; }
.fichier.liminaire h1 {
  font-size: 18pt; font-weight: 800; color: {titre}; margin: 0 0 1em 0;
  padding-bottom: 0.25em; border-bottom: 3pt solid {accent};
}
#fichier-copyright { padding-top: 5.2in; font-size: 9.5pt; color: {gris}; }
#fichier-copyright h1 { font-size: 11pt; border-bottom-width: 1.5pt; }
#fichier-copyright p { margin-bottom: 0.35em; }

/* Table des matières */
.sommaire h1 {
  font-size: 22pt; font-weight: 800; color: {titre}; margin: 0 0 0.25in 0;
  border: none; bookmark-level: 1;
}
.sommaire ol { list-style: none; padding: 0; margin: 0; }
.sommaire li { margin: 0; }
.sommaire a { color: inherit; text-decoration: none; }
.sommaire a::after {
  content: leader(".") target-counter(attr(href), page);
  font-family: "Montserrat"; font-weight: 600; color: {accent};
}
.sommaire .n1 {
  font-family: "Montserrat"; font-weight: 700; font-size: 10.5pt; color: {titre};
  margin-top: 0.7em;
}
.sommaire .n1 .etiquette {
  display: inline-block; width: 1.3in; font-size: 8pt; letter-spacing: 0.12em; text-transform: uppercase;
  color: {accent}; font-weight: 700;
}
.sommaire .n2 { font-size: 9.5pt; padding-left: 1.3in; margin-top: 0.05em; }

a { color: inherit; text-decoration: none; }
nav[hidden] { display: none; }
"""

DEBUT_CHAPITRE = re.compile(r"^(Introduction|Chapitre \d+|Annexes)\s*:\s*(.+)$")


def css_pour(palette, kente):
    css = CSS_IMPRESSION
    for cle, valeur in PALETTES[palette].items():
        css = css.replace("{" + cle + "}", valeur)
    return css.replace("{kente}", f"file://{kente}")


def decouper_titre(texte):
    """« Chapitre 1 : Séparer… » -> ("Chapitre 1", "Séparer…")."""
    m = DEBUT_CHAPITRE.match(texte)
    if not m:
        return "", texte
    titre = m.group(2)
    return m.group(1), titre[0].upper() + titre[1:]


def ouvrir_chapitre(corps, ornement):
    def remplacer(m):
        attributs, contenu = m.group(1), m.group(2)
        texte = html.unescape(re.sub(r"<[^>]+>", "", contenu)).strip()
        etiquette, titre = decouper_titre(texte)
        numero = (
            f'<span class="numero">{html.escape(etiquette)}</span>' if etiquette else ""
        )
        return (
            f'<img class="ornement" src="file://{ornement}" alt=""/>'
            f'<h1{attributs} data-titre="{html.escape(titre)}">{numero}'
            f"{html.escape(titre)}</h1>"
        )

    return re.sub(r"<h1([^>]*)>(.*?)</h1>", remplacer, corps, count=1, flags=re.S)


def marquer_fiches_vides(corps):
    """Les tableaux modèles (cellules « … ») gagnent des lignes où écrire."""

    def remplacer(m):
        tableau = m.group(0)
        if "…" in tableau:
            return tableau.replace("<table>", '<table class="fiche-vide">', 1)
        return tableau

    return re.sub(r"<table>.*?</table>", remplacer, corps, flags=re.S)


def sommaire(nav_xhtml):
    """Sommaire imprimé : parties, « À toi de jouer » et annexes."""
    lignes = []
    racine = re.search(
        r'<nav epub:type="toc"[^>]*>.*?<ol>(.*)</ol>\s*</nav>', nav_xhtml, re.S
    )
    entrees = re.findall(r'<a href="([^"]+)">([^<]+)</a>', racine.group(1))
    for href, texte in entrees:
        texte = html.unescape(texte)
        if href in ("titre.xhtml", "copyright.xhtml", "avertissement.xhtml"):
            continue
        if "#" in href:
            cible = "#" + href.split("#", 1)[1]
            if texte.startswith("À toi de jouer") or texte.startswith("Annexe "):
                lignes.append(
                    f'<li class="n2"><a href="{cible}">{html.escape(texte)}</a></li>'
                )
            continue
        cible = "#fichier-" + href[:-6]
        etiquette, titre = decouper_titre(texte)
        if etiquette:
            lignes.append(
                f'<li class="n1"><span class="etiquette">{html.escape(etiquette)}</span>'
                f'<a href="{cible}">{html.escape(titre)}</a></li>'
            )
        else:
            lignes.append(
                f'<li class="n1"><a href="{cible}">{html.escape(titre)}</a></li>'
            )
    return (
        '<div class="sommaire"><h1>Table des matières</h1><ol>'
        + "".join(lignes)
        + "</ol></div>"
    )


def document_interieur(ornement, portrait):
    with zipfile.ZipFile(EPUB) as z:
        opf = z.read("OEBPS/content.opf").decode("utf-8")
        ids = re.findall(r'<itemref idref="([^"]+)"', opf)
        hrefs = dict(re.findall(r'<item id="([^"]+)" href="([^"]+)"', opf))
        morceaux = []
        for ident in ids:
            fichier = hrefs[ident]
            if fichier == "couverture.xhtml":
                continue
            source = z.read(f"OEBPS/{fichier}").decode("utf-8")
            nom = fichier[:-6]
            if fichier == "nav.xhtml":
                morceaux.append(
                    f'<div class="fichier liminaire" id="fichier-nav">{sommaire(source)}</div>'
                )
                continue
            corps = re.search(r"<body[^>]*>(.*)</body>", source, re.S).group(1)
            corps = re.sub(r'href="[a-z0-9-]+\.xhtml#', 'href="#', corps)
            corps = re.sub(r'href="([a-z0-9-]+)\.xhtml"', r'href="#fichier-\1"', corps)
            classe = "fichier"
            if fichier.startswith(("introduction", "chapitre-", "annexes", "a-propos")):
                classe += " chapitre"
                corps = ouvrir_chapitre(corps, ornement)
            if fichier in ("titre.xhtml", "copyright.xhtml", "avertissement.xhtml"):
                classe += " liminaire"
            if fichier == "titre.xhtml":
                corps = corps.replace(
                    '<section class="page-titre" epub:type="titlepage">',
                    '<section class="page-titre" epub:type="titlepage">'
                    f'<img class="ornement" src="file://{ornement}" alt=""/>',
                ).replace(
                    "</section>",
                    f'<img class="portrait" src="file://{portrait}" alt=""/></section>',
                )
            corps = marquer_fiches_vides(corps)
            morceaux.append(f'<div class="{classe}" id="fichier-{nom}">{corps}</div>')

    return (
        '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"/>'
        f"<title>{TITRE_LIVRE}</title>"
        '<meta name="author" content="Florence Tchantague, Loïc Lauréote"/>'
        "</head><body>" + "\n".join(morceaux) + "</body></html>"
    )


def images(dossier, palette):
    ornement = os.path.join(dossier, f"kente-{palette}.png")
    ill.en_png(ill.svg_kente(3000, 100), ornement)
    portrait = os.path.join(dossier, f"portrait-{palette}.png")
    ill.en_png(ill.portrait(600), portrait)
    if palette == "noir-et-blanc":
        for chemin in (ornement, portrait):
            image = Image.open(chemin)
            alpha = image.getchannel("A") if image.mode == "RGBA" else None
            gris = image.convert("L")
            if alpha is not None:
                gris = Image.merge("LA", (gris, alpha))
            gris.save(chemin)
    return ornement, portrait


def interieur(chemin, palette, dossier_tmp):
    ornement, portrait = images(dossier_tmp, palette)
    document = document_interieur(ornement, portrait)
    rendu = HTML(string=document, base_url=RACINE).render(
        stylesheets=[CSS(string=css_pour(palette, ornement))]
    )
    pages = len(rendu.pages)
    if pages % 2:
        # KDP : nombre de pages pair ; on termine sur une page blanche.
        document = document.replace(
            "</body>", '<div class="fichier liminaire"></div></body>'
        )
        rendu = HTML(string=document, base_url=RACINE).render(
            stylesheets=[CSS(string=css_pour(palette, ornement))]
        )
        pages = len(rendu.pages)
    rendu.write_pdf(chemin)
    return pages


def assembler(chemins, sortie):
    ecrivain = PdfWriter()
    for chemin in chemins:
        for page in PdfReader(chemin).pages:
            ecrivain.add_page(page)
    ecrivain.add_metadata(
        {
            "/Title": TITRE_LIVRE,
            "/Author": "Florence Tchantague, Loïc Lauréote",
        }
    )
    with open(sortie, "wb") as f:
        ecrivain.write(f)


def main():
    if not os.path.exists(EPUB):
        raise SystemExit("Lancer d’abord : python3 outils/build_epub.py")
    os.makedirs(DOSSIER_KDP, exist_ok=True)
    os.makedirs(DOSSIER_PDF, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="livre-")
    try:
        resume = []
        for palette, papier in (("couleur", "couleur"), ("noir-et-blanc", "blanc")):
            chemin = os.path.join(DOSSIER_KDP, f"interieur-{palette}.pdf")
            pages = interieur(chemin, palette, tmp)
            couv = os.path.join(DOSSIER_KDP, f"couverture-{palette}.pdf")
            largeur, hauteur, dos = couverture.couverture_kdp(couv, pages, papier)
            resume.append(
                f"{palette} : {pages} pages ; couverture {largeur:.3f} × {hauteur:.3f} po, "
                f"tranche {dos:.3f} po (papier {papier})"
            )

        complet = os.path.join(DOSSIER_PDF, f"{NOM}-livre-complet.pdf")
        shutil.copyfile(os.path.join(DOSSIER_KDP, "interieur-couleur.pdf"), complet)
        face = os.path.join(tmp, "face.pdf")
        quatrieme = os.path.join(tmp, "quatrieme.pdf")
        couverture.face_seule(face)
        couverture.quatrieme_seule(quatrieme)
        assembler(
            [face, complet, quatrieme],
            os.path.join(DOSSIER_PDF, f"{NOM}-avec-couverture.pdf"),
        )
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for ligne in resume:
        print(ligne)
    print("PDF écrits dans :", PUBLICATION)


if __name__ == "__main__":
    main()
