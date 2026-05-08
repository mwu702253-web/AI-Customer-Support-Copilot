import gradio as gr
from support_copilot.pipeline import SupportCopilot

bot = SupportCopilot()

def rows(items, cols):
    return [[x.get(c, "") for c in cols] for x in items]

def run(q):
    r = bot.process(q)
    summary = (
        f"Intent: {r['intent']['intent']}\\n"
        f"Confidence: {r['intent']['confidence']}\\n"
        f"Sentiment: {r['sentiment']['sentiment']}\\n"
        f"Priority: {r['priority']}"
    )
    ev = rows(r["evidence"], ["id", "title", "score", "content"])
    tickets = rows(bot.tickets(), ["created_at", "query", "intent", "sentiment", "priority", "evidence_ids"])
    return summary, r["response"], ev, tickets

with gr.Blocks(title="AI Customer Support Copilot") as demo:
    gr.Markdown("# AI Customer Support Copilot")
    q = gr.Textbox(label="Customer Query", value="配送太慢了我要投诉")
    b = gr.Button("Process")
    summary = gr.Textbox(label="Classification", lines=4)
    resp = gr.Textbox(label="Suggested Response", lines=6)
    ev = gr.Dataframe(headers=["id","title","score","content"], label="Evidence", wrap=True)
    tickets = gr.Dataframe(headers=["created_at","query","intent","sentiment","priority","evidence_ids"], label="Tickets", wrap=True)
    b.click(run, inputs=q, outputs=[summary, resp, ev, tickets])

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, inbrowser=True, show_error=True)
