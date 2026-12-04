# Sessions d'agents archivées

Transcripts **pi** (JSONL) des sessions d'agent menées sur ce dépôt,
enregistrés ici pour pouvoir reprendre le contexte plus tard.

| Fichier | Contenu |
|---|---|
| `2026-12-04_FlashMatik-doc_Fusion-MCP_01a242fb-….jsonl` | Session du 04/12 : chaîne MCP ↔ Fusion 360 (`fusion360-mcp-server` + add-in), inventaires des designs « SelfimatikV2 v286 » et « camera v195 », exports STEP, site de documentation Hugo V1 (`site/`), BOM, commit/push GitHub. |

## Reprendre

L'ID de session est dans le nom de fichier. Le fichier source vivant
demeure dans `~/.pi/agent/sessions/` ; le fichier ici est un **snapshot**
(puissant ne pas inclure les messages postérieurs à la copie).

Pour reprendre la session dans pi : `pi --resume <session-id>`
(dès que le fichier source n'a pas été nettoyé), sinon lire ce JSONL comme
contexte (chaque ligne = un message : rôle, contenu, appels d'outils).

## Convention

- Un fichier par session : `<date>_<sujet>_<session-id>.jsonl`.
- Copier avec `cp "$PI_SESSION_FILE" doc/sessions/<nom>.jsonl` (variables
  `PI_SESSION_FILE` / `PI_SESSION_ID` fournies par l'agent pi, utile dans
  herdr où la session n'est pas sauvegardée automatiquement).
