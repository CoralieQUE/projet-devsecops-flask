# Journal d'usage de l'IA

| Date et étape | Outil IA et objectif du prompt | Ce que j'ai retenu | Ce que j'ai vérifié, modifié ou rejeté |
| --- | --- | --- | --- |
| 31/12/2026 - Fiche 1 (Tâches 2 & 3) | Gemini : rôle des fichiers `.tf` fournis et justification du passage à 2 nœuds `t3.small` | Une instance `t3.small` est limitée à ~11 pods (interfaces réseau/IP) et AWS Academy impose la réutilisation du rôle existant `LabRole`. | J'ai modifié moi-même `scaling_config` à 2 dans `eks.tf` et contrôlé le changement avec `git diff eks.tf`. |
| 31/12/2026 - Fiche 1 (Tâches 4 & 5) | Gemini : fonctionnement de `aws eks update-kubeconfig` | `update-kubeconfig` génère le contexte dans `~/.kube/config` avec authentification dynamique par jeton. | J'ai vérifié `.gitignore` pour exclure `.tfstate`, appliqué Terraform, puis confirmé les 2 nœuds `Ready` (`kubectl get nodes`) et les 6 pods `kube-system` en `Running` (`kubectl get pods -A`). |