# Points à vérifier avant la publication

## À compléter
- [x] **Noms des auteurs** : Florence Tchantague et Loïc Lauréote (liste `AUTEURS` dans `outils/build_epub.py`). Ils apparaissent sur la couverture, la page de titre, le copyright et dans les métadonnées.
- [x] **À propos des auteurs** : biographies des deux auteurs (liste `BIOGRAPHIES` dans `outils/build_epub.py`).
- [x] **Quatrième de couverture** : présentation de Florence Tchantague (constante `AVEC` dans `outils/couverture.py`).
- [x] **Éditeur / ISBN** : aucune mention dans le livre (publication en auto-édition KDP, ISBN gratuit attribué par KDP pour le broché). Dans KDP, saisir les auteurs dans cet ordre, au caractère près : 1. Prénom « Florence », nom « Tchantague » ; 2. Prénom « Loïc », nom « Lauréote ». Identique pour l’ebook et le broché.
- [x] **Couverture** : illustrée et africanisée (scène de maquis « Chez Maman Akossiwa », bandes kente, wax). Générée par `outils/couverture.py` et `outils/illustration.py`. À faire relire par les auteurs ; une illustratrice locale peut la remplacer plus tard.

## Règles officielles (anciennes mentions [À VÉRIFIER])
- Les 17 mentions entre crochets ont été remplacées par des phrases normales (« renseigne-toi à la mairie », « vérifie les frais auprès de ton opérateur »). Aucun texte entre crochets ne doit rester dans le livre : KDP refuse les manuscrits qui semblent inachevés.

## Chiffres à valider (aucun ne contredit le fil rouge)
- Les prix sont-ils réalistes aujourd’hui à Lomé ? Grande bière 650 / 1 000 FCFA, casier 7 800 FCFA, poulet 4 000 FCFA, congélateur 240 000 FCFA.
- Ch. 8 : paie d’Ama (15 000 FCFA par semaine) et de Séna (13 000 FCFA par semaine). Il faut les comparer au salaire minimum légal en vigueur.
- Ch. 9 : détail des crédits ajouté à la rédaction (Kodjo 18 000, Koffi 9 000, Abla 5 000, Edem 4 000, Mensah 6 000 = 42 000 FCFA).
- Ch. 11 : chiffres ajoutés à la rédaction. L’argent qui sort chaque semaine est fixé à 460 000 FCFA (500 000 − 460 000 = 40 000). Le congélateur ferait vendre 2 casiers de plus par semaine, et il serait remboursé en environ 30 semaines.
- Le prénom « Koffi » désigne un client qui doit de l’argent (ch. 9) et le voisin (ch. 11). C’est peut-être la même personne, à harmoniser si besoin.

## Relecture humaine
- [ ] Relire les 33 exercices de calcul et leurs réponses. Ils ont été recalculés automatiquement, avec 294 opérations contrôlées, mais une relecture humaine reste nécessaire.
- [ ] Relire le ton et le vocabulaire local avec une gérante togolaise.
- [ ] **Déclaration d’usage d’IA** sur la plateforme de vente (KDP, Google Play Livres, etc.).

## Longueur
- Le livre compte **32 249 mots**, texte seul. Les chapitres 2 (2 457 mots) et 8 (2 407 mots) sont un peu sous la cible de 2 500. Les autres chapitres sont entre 2 560 et 2 998 mots.

## PDF
- Tous les fichiers d’impression et Kindle sont dans `publication/` (voir `publication/README.md`). Broché KDP 8 × 10 po, 174 pages. Relancer `outils/build_epub.py` puis `outils/build_pdf.py` après chaque modification du texte : **l’épaisseur de la tranche dépend du nombre de pages**, la couverture doit donc être régénérée.
- Avant de publier : commander une **épreuve imprimée** sur KDP et vérifier les fiches à remplir, la tranche et les couleurs.

## Couleurs
- Palette : titres et bordures en bleu (#1F5FA8) et orange (#D9661F). Dans l’EPUB, aucun fond n’est imposé et le mode nuit reste lisible. À tester sur une vraie liseuse en mode nuit. Dans le PDF, les encadrés ont un fond très clair.
