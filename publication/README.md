# Fichiers prêts pour la publication

Tous ces fichiers sont générés automatiquement. **Ne pas les modifier à la main.**

## 1. Livre broché KDP (`kdp-broche/`)

Format retenu : **8 × 10 pouces (20,3 × 25,4 cm)**. Ce grand format laisse de la
place pour remplir les fiches et les tableaux à la main. Le format poche serait trop étroit.

| Fichier | Usage dans KDP |
|---|---|
| `interieur-noir-et-blanc.pdf` | Intérieur. **Recommandé** : impression bien moins chère, donc un prix de vente plus accessible au Togo. |
| `couverture-noir-et-blanc.pdf` | Couverture complète à utiliser avec l'intérieur N&B, sur **papier blanc**. |
| `interieur-couleur.pdf` | Intérieur couleur (option « Premium color »). |
| `couverture-couleur.pdf` | Couverture complète à utiliser avec l'intérieur couleur. |

Réglages à choisir dans KDP :
- Taille de coupe : **8 × 10 in (20,32 × 25,4 cm)**.
- Fond perdu de l'intérieur : **No bleed** (sans fond perdu).
- Finition de la couverture : **brillante** (couleurs vives).
- Papier : **blanc**. Si tu choisis le papier crème, la tranche change d'épaisseur.
  Modifie alors `la valeur `papier` (boucle de `main`) dans `outils/build_pdf.py`, puis régénère les fichiers.

Le coin en bas à droite de la quatrième de couverture reste vide : KDP y imprime le code-barres ISBN.

## 2. Kindle (`kindle/`)

- `gerer-et-rentabiliser-son-bar-resto-kindle.epub` : le manuscrit à téléverser (validé par epubcheck).
- `couverture-kindle.jpg` : la couverture (1600 × 2560 px), à téléverser séparément.

## 3. PDF à diffuser directement (`pdf/`)

- `…-avec-couverture.pdf` : le livre complet avec sa couverture. Il peut se partager par WhatsApp ou par e-mail,
  ou s'imprimer chez un imprimeur à Lomé.
- `…-livre-complet.pdf` : l'intérieur seul, en couleur.

## Régénérer les fichiers

Dépendances système (Debian/Ubuntu) : `poppler-utils`, `fonts-lato`, `fonts-montserrat`.

```bash
pip install -r outils/requirements.txt
python3 outils/build_epub.py   # EPUB principal et EPUB Kindle
python3 outils/build_pdf.py    # intérieurs, couvertures et PDF
```
