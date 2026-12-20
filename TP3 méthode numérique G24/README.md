# TP 03 – Différences finies (MN2, S4, 2iE)

- **Membres** :
  - SILUE Gamilè Maritou (20230609)
  - SOME Bégouré Yann Steeve (20230669)
  - TAPSOBA Stéphane Ghislain Davy (20230675)
- **Répartition du travail** :
  - SILUE Gamilè Maritou : relance complète du code, README, dépôt GitHub et dépôt Moodle.
  - SOME Bégouré Yann Steeve : calculs à la main (Q1, Q5, Q6, Q11) et explications de la partie Poisson et chaleur (Q4, Q8, Q9).
  - TAPSOBA Stéphane Ghislain Davy : prévisions et explications de la partie ondes (Q12, Q13, Q14) et figures sous Scilab si nécessaire.
  - Les trois : relecture complète du code.
  - Le code initial et la première rédaction ont été préparés avec l'aide d'un outil d'IA (voir « Aide déclarée »).
- **Version Scilab utilisée par le groupe** : 2025.1.0. Le code a été exécuté et validé en ligne de commande sous Scilab 2024.0.0 ; la relance sous 2025.1.0 est à confirmer par le groupe (`TP03_COMPLET_OK`).
- **Relance complète** : dans Scilab, répertoire courant = ce dossier, puis `exec("TP03_tout.sce",-1);` (affiche `TP03_COMPLET_OK`).
- **Parties séparées** (chacune exécutable seule) : `TP03_partie1_poisson_chaleur.sce`, `TP03_partie2_stabilite.sce`, `TP03_partie3_ondes.sce` ; fonctions dans `TP03_fonctions.sci`.
- **Sorties** : CSV dans `resultats/`, figures `figure1…6_*.png` (générées par `python3 figures.py` à partir des CSV) ; `TP03_conclusion.pdf` (conclusion d'une page + annexe : tableaux et figures 1 à 3, généré par `python3 conclusion_pdf.py`).
- **Code du CM** : non réutilisé ; les trois fonctions (`poisson1d`, `chaleurFTCS`, `ondes1d`) sont réécrites dans le squelette fourni (validations d'entrées conservées).
- **Aide déclarée** : code et rédaction préparés avec l'assistance d'un outil d'IA (Claude). Vérifications indépendantes : valeurs à la main (Q1, Q5, Q6, Q11), tests affine/quadratique, erreur E∞(20)≈2,06·10⁻³, comparaison aux solutions exactes.