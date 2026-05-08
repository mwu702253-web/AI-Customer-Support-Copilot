import json
import math
from pathlib import Path
from collections import Counter, defaultdict
from support_copilot.utils import tokenize

class Retriever:
    def __init__(self, path="data/knowledge_base.json"):
        self.docs = json.loads(Path(path).read_text(encoding="utf-8"))
        self.idf = self._idf()

    def _idf(self):
        df = defaultdict(int)
        for d in self.docs:
            for t in set(tokenize(d["title"] + d["content"])):
                df[t] += 1
        n = len(self.docs)
        return {t: math.log((n + 1) / (c + 1)) + 1 for t, c in df.items()}

    def _vec(self, text):
        c = Counter(tokenize(text))
        return {t: v * self.idf.get(t, 1) for t, v in c.items()}

    def _cos(self, a, b):
        common = set(a) & set(b)
        top = sum(a[t] * b[t] for t in common)
        na = math.sqrt(sum(v*v for v in a.values()))
        nb = math.sqrt(sum(v*v for v in b.values()))
        return 0 if na == 0 or nb == 0 else top / (na * nb)

    def search(self, query, top_k=2):
        qv = self._vec(query)
        res = []
        for d in self.docs:
            dv = self._vec(d["title"] + d["content"])
            item = dict(d)
            item["score"] = round(self._cos(qv, dv), 4)
            res.append(item)
        return sorted(res, key=lambda x: x["score"], reverse=True)[:top_k]
