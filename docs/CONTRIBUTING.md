# CONTRIBUTING.md

Merci de contribuer au dépôt REC ENGINE ! Voici quelques directives pour assurer une collaboration efficace.

---

## 1. Comment contribuer

1. **Fork** ce dépôt et clone ta copie locale :

   ```bash
   git clone https://github.com/RECodeYourMom/rec-engine.git
   cd rec-engine
   ```
2. **Créer une branche** descriptive pour ta modification :

   ```bash
   git checkout -b feat/ma-fonctionnalite
   ```
3. **Implémenter** ta fonctionnalité ou correction de bug.
4. **Commit** courts et clairs :

   ```bash
   git add <fichiers>
   git commit -m "feat(api): ajouter endpoint /foo"
   ```
5. **Pousser** ta branche :

   ```bash
   git push origin feat/ma-fonctionnalite
   ```
6. **Ouvrir un Pull Request** vers `main` avec un titre et une description détaillés.

---

## 2. Style de code et linting

Nous utilisons **Black** et **Ruff** pour maintenir une base de code propre et uniforme.

### Black

* Formate automatiquement votre code.
* **Avant chaque commit**, exécutez :

  ```bash
  black .
  ```

### Ruff

* Vérifie la qualité et détecte les erreurs de style.
* **Avant chaque commit**, exécutez :

  ```bash
  ruff . --fix
  ```
* Les erreurs restantes (non-fixables automatiquement) doivent être corrigées manuellement.

---

## 3. Comment lancer les tests

Nous utilisons **Pytest** pour les tests unitaires et d’intégration.

1. Créer un environnement virtuel et installer les dépendances :

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r rec-engine-back/requirements.txt
   pip install pytest
   ```
2. Lancer tous les tests :

   ```bash
   pytest --cov=rec-engine-back
   ```
3. Vérifier la couverture :

   * Un rapport HTML est généré dans `htmlcov/` si vous ajoutez `--cov-report html`.

---

## 4. Processus Git, Pull Requests et CI

1. **Travailler dans une branche** dédiée (jamais `main`).
2. **Ouvrir une Pull Request** vers `main` lors de l’achèvement.
3. **Revue de code** :

   * Attendre au moins une approbation.
   * Résoudre tous les commentaires.
4. **Intégration Continue** :

   * La CI (GitHub Actions) lance automatiquement :

     * Lint & format (Black + Ruff)
     * Tests (Pytest)
     * Build & Push Docker
     * Déploiement staging
   * Assurez-vous que tous les jobs passent avant de merger.
5. **Merge** :

   * Utiliser le bouton **Squash and merge** pour garder un historique propre.
   * Renseigner un message de commit clair.

Merci de ta contribution !
