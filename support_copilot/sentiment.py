NEGATIVE = ["慢", "差", "投诉", "坏", "退款", "生气", "质量问题", "赔偿",
            "糟糕", "垃圾", "骗人", "假货", "失望", "不满", "恶心", "差评"]
URGENT = ["马上", "立刻", "紧急", "严重", "曝光", "举报", "工商", "投诉电话",
          "消费者协会", "律师", "法院"]

class SentimentAnalyzer:
    def analyze(self, text):
        neg = [w for w in NEGATIVE if w in text]
        urg = [w for w in URGENT if w in text]
        if urg:
            level = "high_risk"
        elif len(neg) >= 2:
            level = "high_risk"
        elif neg:
            level = "negative"
        else:
            level = "neutral"
        return {"sentiment": level, "negative_hits": neg, "urgent_hits": urg}
