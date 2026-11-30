# mistral-project

PrÃ©paration pratique aux postes Applied AI / Forward Deployed Engineer chez Mistral AI.
On apprend uniquement en construisant des projets.

## RÃ¨gle d'or : les secrets

- Ta clÃ© API va dans `.env` (copie `.env.example`), jamais dans le code, jamais dans un commit, jamais dans ce chat.
- `.env` est listÃ© dans `.gitignore`. Avant chaque commit, `git status` ne doit jamais montrer `.env`.
- Si une clÃ© fuit dans un commit : rÃ©voque-la immÃ©diatement dans la console Mistral (La Plateforme) et rÃ©gÃ©nÃ¨re-la.

## Setup (sur ta machine)

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Ã©dite .env et colle ta clÃ© MISTRAL_API_KEY
```

## Projet 0 â€” premier appel Ã  l'API

```bash
python phase2_llm_api\01_first_chat.py
```

Objectif : appeler l'API Mistral en streaming, afficher la rÃ©ponse token par token,
mesurer la latence, sauvegarder le rÃ©sultat dans `history.json`.
Ã€ ajouter toi-mÃªme ensuite : gestion d'une erreur 401 (mauvaise clÃ©) et un retry simple sur 429.

## Projet 1 â€” transformer from scratch

```bash
python -m pytest phase1_transformer_from_scratch -v
```

`test_mha.py` dÃ©finit le contrat (rÃ©fÃ©rence naÃ¯ve + test de causalitÃ©).
ImplÃ©mente `mha()` dans `mha.py` jusqu'Ã  ce que tous les tests passent.

## Git â€” cheat sheet

```bash
git status                # voir les changements
git add -A                # prÃ©parer tous les fichiers
git commit -m "message"   # valider localement
git log --oneline         # historique
git push                  # publier (origin dÃ©jÃ  configurÃ© par le clone)
git pull                  # rÃ©cupÃ©rer
git branch <nom>          # crÃ©er une branche
git checkout -b <nom>     # crÃ©er + changer de branche
```

## Roadmap

Plan dÃ©taillÃ© semaine par semaine (5â€“6 h/semaine, 12 semaines, cibles postes Paris) : [ROADMAP.md](ROADMAP.md).