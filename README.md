# Projet DevSecOps — Application Flask sur EKS avec GitHub Actions et Argo CD

## Fiche 2 — Conteneurisation sécurisée

L'application Flask est servie par **Gunicorn** sur le port `8080` dans une image Docker construite en **multi-stage** à partir de `gcr.io/distroless/python3-debian12:nonroot` (sans shell, sans gestionnaire de paquets, exécutée sous l'UID `65532`).

### Comparaison de taille des images

| Image | Espace disque (`DISK USAGE`) | Taille compressée (`CONTENT SIZE`) |
| --- | --- | --- |
| `flask-demo:latest` (multi-stage + distroless, avec Flask et Gunicorn) | 90,5 MB | 21,9 MB |
| `python:3.11-slim` (image nue, sans dépendances applicatives) | 190 MB | 47,9 MB |

### Scan de sécurité Trivy (`flask-demo`)

- **OS (`debian 12.13`, 34 paquets)** : 522 vulnérabilités (`UNKNOWN: 19`, `LOW: 89`, `MEDIUM: 277`, `HIGH: 135`, `CRITICAL: 2`). Les 2 vulnérabilités `CRITICAL` (`CVE-2025-7458` sur `libsqlite3-0` en statut `affected` et `CVE-2023-45853` sur `zlib1g` en statut `will_not_fix`) n'ont pas de correctif disponible dans Debian 12.
- **Dépendances Python (`python-pkg`, 9 paquets)** : 1 vulnérabilité `LOW` (`CVE-2026-27205` sur `Flask 3.0.3`), 0 `MEDIUM`, 0 `HIGH`, 0 `CRITICAL`.

## Fiche 3 — Intégration continue (CI)

### Validation du workflow `pr-checks.yml`

Quatre Pull Requests volontairement défectueuses ont été ouvertes puis fermées sans fusion afin de prouver que chaque contrôle bloque l'erreur attendue :

1. **Échec d'un test unitaire (`pytest`)** — le job `Tests et couverture` échoue pendant que les 3 autres passent :
   ![Échec test unitaire](docs/images/pr1-echec-test.png)

2. **Couverture de code inférieure à 80 % (`pytest-cov`)** — les tests réussissent mais le seuil `--cov-fail-under=80` bloque `Tests et couverture` :
   ![Échec couverture](docs/images/pr2-echec-couverture.png)

3. **Code Python à risque (`Bandit`)** — l'appel `subprocess.run("ls", shell=True)` bloque `Analyse de securite (Bandit)` :
   ![Échec Bandit](docs/images/pr3-echec-bandit.png)

4. **Faux secret (`Gitleaks`)** — un jeton factice `ghp_...` bloque `Detection de secrets (Gitleaks)` :
   ![Échec Gitleaks](docs/images/pr4-echec-gitleaks.png)

### Pipeline de publication (`ci-main.yml`) et test de bout en bout

- **Pourquoi `paths-ignore: ["deploy/**"]` ?** La dernière étape de `ci-main.yml` met à jour `deploy/staging/kustomization.yaml` et pousse sur `main`. Ignorer `deploy/**` empêche de déclencher une nouvelle exécution du build lorsque seuls les manifestes de déploiement changent (évite les boucles et les échecs sur tags immuables).
- **Pourquoi `ignore-unfixed: true` sur Trivy ?** Les 2 vulnérabilités `CRITICAL` de Debian 12 (`libsqlite3-0` et `zlib1g`) n'ont pas de correctif disponible ; ignorer les failles sans correctif évite un blocage insoluble tout en bloquant immédiatement toute vulnérabilité critique corrigeable.
- **Pourquoi les tags immuables dans ECR ?** Empêchent d'écraser une image déjà publiée pour un commit donné, garantissant la reproductibilité et la traçabilité (relancer le workflow sur le même SHA est volontairement refusé par ECR).
- **Résultats du test de bout en bout (commit `80bfc29d...`)** :
  - Image publiée sur ECR avec le SHA complet et digest identique à celui du Summary GitHub Actions.
  - **SBOM CycloneDX (`sbom-cyclonedx.json`)** : 2 133 composants inventoriés (paquets OS/Python et fichiers de l'image).
  - **Provenance SLSA v1 (`provenance.json`)** : relie l'image au dépôt `CoralieQUE/projet-devsecops-flask`, au commit `80bfc29d...`, au workflow `.github/workflows/ci-main.yml` et à l'URL exacte du run GitHub Actions.
  - **Commit automatique GitOps** : `chore(staging): mettre a jour le tag vers <sha>` créé sur `main` sans redéclencher `ci-main.yml`.
