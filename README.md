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
