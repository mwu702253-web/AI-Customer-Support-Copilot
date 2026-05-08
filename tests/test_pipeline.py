import unittest
import os
from support_copilot.pipeline import SupportCopilot
from support_copilot.classifier import IntentClassifier
from support_copilot.sentiment import SentimentAnalyzer
from support_copilot.retriever import Retriever

DB_PATH = "data/test_support.db"


class TestIntentClassifier(unittest.TestCase):
    def setUp(self):
        self.clf = IntentClassifier()

    def test_order_query(self):
        r = self.clf.predict("我的快递到哪了")
        self.assertEqual(r["intent"], "order_query")

    def test_refund(self):
        r = self.clf.predict("我想退款")
        self.assertEqual(r["intent"], "refund")

    def test_complaint(self):
        r = self.clf.predict("你们服务太差了我要投诉")
        self.assertEqual(r["intent"], "complaint")

    def test_recommendation(self):
        r = self.clf.predict("推荐一款产品")
        self.assertEqual(r["intent"], "recommendation")


class TestSentimentAnalyzer(unittest.TestCase):
    def setUp(self):
        self.sa = SentimentAnalyzer()

    def test_neutral(self):
        r = self.sa.analyze("你好")
        self.assertEqual(r["sentiment"], "neutral")

    def test_negative(self):
        r = self.sa.analyze("配送太慢了")
        self.assertEqual(r["sentiment"], "negative")

    def test_high_risk(self):
        r = self.sa.analyze("质量太差了马上曝光")
        self.assertEqual(r["sentiment"], "high_risk")


class TestRetriever(unittest.TestCase):
    def setUp(self):
        self.ret = Retriever()

    def test_search_returns_results(self):
        results = self.ret.search("退款", top_k=2)
        self.assertEqual(len(results), 2)
        self.assertIn("score", results[0])

    def test_search_relevance(self):
        results = self.ret.search("退款", top_k=1)
        self.assertEqual(results[0]["id"], "refund_policy")


class TestSupportCopilot(unittest.TestCase):
    def setUp(self):
        if os.path.exists(DB_PATH):
            os.remove(DB_PATH)
        self.bot = SupportCopilot(db_path=DB_PATH)

    def tearDown(self):
        if os.path.exists(DB_PATH):
            os.remove(DB_PATH)

    def test_complaint(self):
        r = self.bot.process("配送太慢了我要投诉")
        self.assertEqual(r["intent"]["intent"], "complaint")
        self.assertIn(r["priority"], ["medium", "high", "urgent"])

    def test_ticket_stored(self):
        self.bot.process("我的订单到哪了")
        tickets = self.bot.tickets()
        self.assertEqual(len(tickets), 1)
        self.assertEqual(tickets[0]["intent"], "order_query")

    def test_priority_urgent(self):
        r = self.bot.process("商品坏了要退款，再不处理我马上曝光")
        self.assertEqual(r["priority"], "urgent")


if __name__ == "__main__":
    unittest.main()
