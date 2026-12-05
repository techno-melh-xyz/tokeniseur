"""Statistiques et orchestration Python exécutées dans le navigateur."""
import json
from js import tokenize_json

async def analyse(texts_json, models_json):
    texts = json.loads(texts_json)
    models = json.loads(models_json)
    result = []
    for item in texts:
        text = item['text']
        rows = []
        for model in models:
            try:
                row = json.loads(await tokenize_json(model, text))
                count = len(row['ids'])
                row.update(count=count, chars_per_token=round(len(text)/count, 2) if count else None)
            except Exception as exc:
                row = {'error': str(exc)}
            rows.append(dict(row, model=model))
        result.append(dict(item, chars=len(text), bytes=len(text.encode('utf-8')), rows=rows))
    return json.dumps(result, ensure_ascii=True)
