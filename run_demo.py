from support_copilot.pipeline import SupportCopilot

def main():
    bot = SupportCopilot(db_path="data/demo_support.db")
    for q in ["我的订单怎么还没到", "配送太慢了我要投诉", "商品坏了我要退款", "有什么咖啡推荐"]:
        r = bot.process(q)
        print("\n" + "="*70)
        print("Query:", q)
        print("Intent:", r["intent"])
        print("Sentiment:", r["sentiment"])
        print("Priority:", r["priority"])
        print("Evidence:", [e["id"] for e in r["evidence"]])
        print(r["response"])
    print("\nDemo completed successfully.")

if __name__ == "__main__":
    main()
