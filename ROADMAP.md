# ROADMAP â€” PrÃ©pa candidature Mistral AI (postes Paris)

Rythme : 5â€“6 h/semaine sur 12 semaines (~65 h au total).
MÃ©thode : 100 % pratique, un projet par bloc, chaque projet produit un artefact visible (repo, app live, PR, article).

## Cibles (offres actuelles)

- Poste A â€” Applied AI, Forward Deployed ML Engineer (EMEA/Paris) : https://jobs.ashbyhq.com/mistral.ai/37108a18-4eaa-4554-af3c-39e3556191cb
- Poste B â€” Applied AI Engineer, AI for Mistral (Paris) : https://jobs.ashbyhq.com/mistral.ai/b85acb55-fe6d-4f63-80bb-6309dd26ec58
- Process de recrutement (source mistral.ai/careers) : intro conversation â†’ 2 Ã  5 exercices techniques â†’ values conversation â†’ reference checks. Retours candidats : round PyTorch from scratch (MHA + masque causal), quiz thÃ©orie LLM (KV cache, tokenization, quantization...), pair programming API Mistral, system design (serving haut dÃ©bit, RAG low-latency), case study prÃ©-vente.

## Matrice de couverture : exigence des offres â†’ projet â†’ artefact

| Exigence (offre) | Offres | Projet | Artefact CV |
|---|---|---|---|
| PyTorch from scratch, archi modÃ¨les (MHA, masques, shapes) | A | P1 | repo testÃ©, run < 45 min |
| Internals LLM : tokenizer BPE, sampling top-k/top-p, KV cache, quantization | A (quiz tech) | P2 | implÃ©mentations from scratch |
| RAG avancÃ© + vector DB + Ã©valuation | A, B | P3 | pipeline + mÃ©triques d'Ã©val |
| Agents, orchestration, MCP | A, B | P4 (projet phare, spec ci-dessous) | agent Â« transcript â†’ issues Â» dÃ©moable + serveur MCP |
| Fine-tuning LLM (LoRA/QLoRA) + arbitrage RAG vs fine-tune | A, B | P5 | notebook comparatif |
| Back-end API (FastAPI), streaming SSE, validation, tests, auth, rate limit | A, B | P6 | API testÃ©e + Dockerfile |
| Front-end React : shipper une app utilisable seul | A, B | P7 | UI live |
| DÃ©ploiement production : Docker, cloud, CI, observabilitÃ©, archi | A, B | P8 | URL publique + vidÃ©o 3 min + ADR |
| Python pro, clean code, git | A, B | tout | commits propres, tests, lint |
| Contribution open-source (LLM) | A, B (nice-to-have) | P9 | PR ouverte/mergÃ©e |
| Communication, vulgarisation, prÃ©-vente | A, B | P10 | article + case study + vidÃ©o |
| Data engineering (dbt, warehouse) â€” nice-to-have | B | option S12 | mini pipeline (si temps) |

## Plan semaine par semaine

| Semaine | Projet | TÃ¢ches concrÃ¨tes | DurÃ©e | Livrable |
|---|---|---|---|---|
| S1 | Setup + P0 | venv, pip install, .env avec ta clÃ©, run 01_first_chat.py, gestion 401 + retry 429 | 5 h | script API fonctionnel + repo publiÃ© |
| S2 | P1 | implÃ©menter mha() jusqu'aux 3 tests verts | 5 h | MHA from scratch testÃ© |
| S3 | P1 suite | bloc transformer complet (LN, FFN, rÃ©siduel) + mini char-LM entraÃ®nÃ© sur CPU | 5 h | notebook d'entraÃ®nement |
| S4 | P2 | tokenizer BPE from scratch + top-k/top-p from scratch + tests | 5 h | module tokenizer testÃ© |
| S5 | P3 (1/2) | ingestion docs, chunking, embeddings via API Mistral, pgvector en Docker | 5â€“6 h | pipeline d'indexation |
| S6 | P3 (2/2) | retrieval hybride, reranking, Ã©valuation | 5â€“6 h | mÃ©triques RAG |
| S7 | P4 (phare) | agent Â« transcript â†’ PRD â†’ issues Â» : LangGraph + ChatMistralAI + serveur MCP maison + RAG docs + HITL + Ã©val | 5â€“6 h | agent fonctionnel + mÃ©triques |
| S8 | P5 | dataset synthÃ©tique via API, LoRA/QLoRA (TRL/PEFT si GPU, sinon API La Plateforme), comparatif RAG vs FT | 5â€“6 h | notebook comparatif |
| S9 | P6 | FastAPI : REST, SSE, pydantic, auth, rate limit, tests, Dockerfile | 5â€“6 h | API testÃ©e + image Docker |
| S10 | P7 | front React (Vite) : chat UI, streaming, citations | 5 h | UI fonctionnelle |
| S11 | P8 | docker-compose, CI GitHub Actions, dÃ©ploiement cloud, observabilitÃ©, ADR, vidÃ©o dÃ©mo 3 min | 6 h | app live (URL publique) |
| S12 | P9+P10+CV | PR cookbook Mistral, rehearsal MHA timed, quiz flashcards, mock system design, case study, CV rÃ©Ã©crit | 5â€“6 h | dossier candidature complet |

Total : ~63â€“68 h sur 12 semaines.

## Projet phare P4 â€” agent Â« transcript â†’ PRD â†’ issues Â» (dÃ©moable, alignÃ© sur un vrai besoin Mistral)

### Besoin identifiÃ© (preuves publiques)

- Mistral a lancÃ© son Agents API (connecteurs built-in : code execution, web search, image generation, document library) plus des outils MCP, et met en avant comme dÃ©mo phare un Â« task coordination assistant Â» multi-serveurs MCP qui transforme des transcripts d'appels en PRD puis en issues Linear actionnables : https://mistral.ai/news/agents-api/
- Sortie des Connectors dans Studio : un MCP enregistrÃ© une fois est rÃ©utilisable dans toutes les conversations/agents, avec gouvernance et human-in-the-loop : https://mistral.ai/news/connectors/
- Le Chat Enterprise / Vibe : agents connectÃ©s aux outils mÃ©tiers (GitHub, Jira, Linear, CRM) via MCP, RBAC, option on-prem
- Le poste B Â« AI for Mistral Â» recrute justement pour builder ce type d'agents internes (dÃ©partements GTM, HR, Engineering, Finance) avec KPIs/ROI mesurables

### PÃ©rimÃ¨tre

Un agent qui prend un transcript de rÃ©union (texte brut), extrait dÃ©cisions + action items + responsables, rÃ©dige un mini-PRD, et crÃ©e rÃ©ellement des issues via un serveur MCP maison (outils : create_issue, search_issues, search_docs en RAG, calculator). Human-in-the-loop : confirmation obligatoire avant toute action Ã  effet de bord.

### Stack

LangGraph + langchain-mistralai (ChatMistralAI) + serveur MCP custom (SDK mcp) + pgvector pour le RAG + Ã©val maison (20 transcripts annotÃ©s).

### Talking points â€” les choix techniques Ã  savoir expliquer

- Pourquoi MCP et pas des function calls ad hoc : standard ouvert, serveur testable isolÃ©ment, enregistrement unique rÃ©utilisable, gouvernance â€” alignÃ© avec la stratÃ©gie Connectors de Mistral
- Pourquoi LangGraph : graphe explicite, Ã©tat persistant, cycles, interruptions/HITL natifs, traces debuggables
- Pourquoi RAG pour la doc interne plutÃ´t que fine-tuning : donnÃ©es qui Ã©voluent, sources citables, pas de rÃ©entraÃ®nement, meilleure maÃ®trise des hallucinations
- Pourquoi modÃ¨le small pour le routing/extraction et large pour la synthÃ¨se PRD : compromis coÃ»t/latence/qualitÃ©
- Pourquoi HITL sur les actions Ã  effet de bord : fiabilitÃ©, audit, confiance utilisateur
- Ã‰val chiffrÃ©e : pas de dÃ©mo sans mÃ©triques

### Livrables

Serveur MCP + graphe LangGraph + tests + notebook d'Ã©val, puis intÃ©grÃ© en full-stack (FastAPI + React, S9â€“S11) et dÃ©ployÃ© live.

### Script de dÃ©mo 3 min

Coller un transcript â†’ voir le graphe exÃ©cuter les nÅ“uds (extraction â†’ RAG doc â†’ proposition d'issues â†’ confirmation HITL â†’ crÃ©ation) â†’ l'issue apparaÃ®t dans le tracker (UI ou CLI).

## Checkpoint Â« prÃªt Ã  postuler Â» (Ã  cocher fin S12)

- [ ] App RAG + agent full-stack live (URL publique) + vidÃ©o dÃ©mo 3 min
- [ ] Repo propre (privÃ© OK â€” basculable en public au moment de postuler) : tests qui passent, README par projet, aucun secret commitÃ©
- [ ] MHA from scratch en < 45 min, tests verts
- [ ] Quiz thÃ©orie LLM : â‰¥ 80 % en conditions timed
- [ ] 1 PR ouverte (ou mergÃ©e) sur un repo Mistral (cookbook ou mistral-inference)
- [ ] 1 article de blog + 1 case study prÃ©-vente
- [ ] CV rÃ©Ã©crit avec les mots-clÃ©s exacts des offres + liens GitHub/dÃ©mo
- [ ] 1 mock d'entretien complet rÃ©alisÃ©

## Hors pÃ©rimÃ¨tre coaching (dÃ©jÃ  sur ton profil)

Master/PhD, 2â€“3 ans d'XP en IC sur produits IA, anglais fluide : filtres RH Ã  vÃ©rifier sur ton CV existant.