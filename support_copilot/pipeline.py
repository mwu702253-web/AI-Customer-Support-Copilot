from support_copilot.classifier import IntentClassifier
from support_copilot.sentiment import SentimentAnalyzer
from support_copilot.retriever import Retriever
from support_copilot.store import TicketStore

RESPONSE_TEMPLATES = {
    "complaint": "非常抱歉给您带来了不好的体验。我们已记录您的反馈，将在24小时内为您处理并回访。",
    "refund": "已收到您的退款申请。我们会尽快核实商品与订单信息，审核通过后3-5个工作日到账。",
    "order_query": "正在为您查询订单状态，请提供订单号以便核实物流进度。",
    "recommendation": "好的，请问您的预算范围和使用场景是什么？我来为您推荐合适的产品。",
    "chat": "您好，请问有什么可以帮您的？",
}

class SupportCopilot:
    def __init__(self, db_path="data/support_copilot.db"):
        self.classifier = IntentClassifier()
        self.sentiment = SentimentAnalyzer()
        self.retriever = Retriever()
        self.store = TicketStore(db_path)

    def priority(self, intent, sentiment):
        if sentiment == "high_risk":
            return "urgent"
        if intent in ["complaint", "refund"] and sentiment == "negative":
            return "high"
        if intent in ["complaint", "refund"]:
            return "medium"
        return "normal"

    def _generate_response(self, intent, evidence):
        template = RESPONSE_TEMPLATES.get(intent, RESPONSE_TEMPLATES["chat"])
        first = evidence[0]
        return (
            f"{template}\n"
            f"【依据】《{first['title']}》：{first['content']}"
        )

    def process(self, query):
        intent = self.classifier.predict(query)
        sent = self.sentiment.analyze(query)
        evidence = self.retriever.search(query, top_k=2)
        priority = self.priority(intent["intent"], sent["sentiment"])
        response = self._generate_response(intent["intent"], evidence)
        self.store.insert(
            query,
            intent["intent"],
            sent["sentiment"],
            priority,
            [e["id"] for e in evidence],
            response,
        )
        return {
            "query": query,
            "intent": intent,
            "sentiment": sent,
            "priority": priority,
            "evidence": evidence,
            "response": response,
        }

    def tickets(self):
        return self.store.recent()
