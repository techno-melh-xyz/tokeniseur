# Comparateur de tokeniseurs — Laboratoire IA

Réimplémentation pédagogique indépendante inspirée de Tokenizer Arena, sans reprise de son code. Interface française. Python 3 dans Pyodide orchestre les analyses et calcule les statistiques ; js-tiktoken et Transformers.js réalisent la tokenisation avec les vocabulaires publiés. Aucun serveur d'inférence, aucun compte ni clé API.

## GitHub Pages
1. Créer un dépôt, par exemple `tokenisation`.
2. Décompresser l'archive et déposer tous les fichiers à la racine du dépôt (branche main).
3. Settings > Pages > Deploy from a branch > main > / (root) > Save.
4. Ouvrir l'URL GitHub Pages et cliquer sur Comparer ce texte.

Pour un test local : `python -m http.server 8000`, puis http://localhost:8000. Ne pas ouvrir index.html via file://.

## Dépendances et limites
- Pyodide 0.27.7, js-tiktoken 1.0.21, Transformers.js 3.8.1 via CDN.
- Fichiers des tokeniseurs DeepSeek V3, R1 et Qwen2.5 depuis les dépôts publics Hugging Face. Les versions des fichiers HF suivent la branche main.
- GPT-4o et GPT-4 : encodages publics o200k_base et cl100k_base. Ne prétend pas identifier le tokeniseur des versions non documentées de ChatGPT.
- Le texte est traité localement, mais Internet est nécessaire au chargement des bibliothèques et vocabulaires ; les fichiers tiers peuvent changer ou être bloqués. Les versions JS peuvent présenter des différences marginales avec les implémentations natives, notamment Unicode et tokens spéciaux. Les comptes excluent le formatage de conversation.
- Le rendu individuel des fragments d'octets peut afficher �, sans modifier les IDs comptés. Les résultats des modèles en erreur ne sont pas inventés.
- Syntaxe JS/Python contrôlée localement, mais pas de test de bout en bout avec téléchargement des dépendances dans un navigateur.

Sources : https://huggingface.co/spaces/xu-song/tokenizer-arena ; https://github.com/openai/tiktoken ; https://huggingface.co/deepseek-ai/DeepSeek-V3 ; https://huggingface.co/deepseek-ai/DeepSeek-R1 ; https://huggingface.co/Qwen/Qwen2.5-7B-Instruct ; https://pyodide.org/ ; https://huggingface.co/docs/transformers.js/.
