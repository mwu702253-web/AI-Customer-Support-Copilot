from collections import Counter, defaultdict
from support_copilot.utils import tokenize

TRAIN = [
    # 订单查询
    ("我的订单到哪里了", "order_query"),
    ("帮我查物流", "order_query"),
    ("订单什么时候送到", "order_query"),
    ("快递到哪了", "order_query"),
    ("我想查一下物流进度", "order_query"),
    ("包裹发出来了吗", "order_query"),
    ("什么时候发货", "order_query"),
    # 退款
    ("我要退款", "refund"),
    ("商品坏了要退款", "refund"),
    ("不想买了可以退吗", "refund"),
    ("申请退货退款", "refund"),
    ("东西有质量问题要退", "refund"),
    ("收到的商品跟描述不一样要退", "refund"),
    ("退款多久到账", "refund"),
    # 投诉
    ("我要投诉配送太慢", "complaint"),
    ("服务态度太差", "complaint"),
    ("我要投诉客服", "complaint"),
    ("快递一直没送到太差了", "complaint"),
    ("你们服务太差了", "complaint"),
    ("我要投诉你们不处理问题", "complaint"),
    ("体验非常糟糕", "complaint"),
    # 产品推荐
    ("有什么推荐", "recommendation"),
    ("推荐一款咖啡", "recommendation"),
    ("有没有好的商品推荐", "recommendation"),
    ("什么值得买", "recommendation"),
    ("帮我推荐适合送礼的", "recommendation"),
    # 闲聊
    ("你好", "chat"),
    ("谢谢", "chat"),
    ("在吗", "chat"),
    ("好的明白了", "chat"),
]

class IntentClassifier:
    def __init__(self):
        self.label_counts = Counter()
        self.token_counts = defaultdict(Counter)
        self.fit(TRAIN)

    def fit(self, rows):
        for text, label in rows:
            self.label_counts[label] += 1
            for token in tokenize(text):
                self.token_counts[label][token] += 1

    def predict(self, text):
        tokens = tokenize(text)
        scores = {}
        for label, base in self.label_counts.items():
            score = float(base)
            for token in tokens:
                score += self.token_counts[label][token] * 3
            scores[label] = score
        best = max(scores, key=scores.get)
        return {
            "intent": best,
            "confidence": round(scores[best] / (sum(scores.values()) or 1), 3),
            "scores": scores,
        }
