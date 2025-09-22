def generate_answer(question: str, context: str) -> dict:
    text = f"[stub] Based on {len(context)} chars of context, here's a generic answer to: {question}\nIf unsure, consult the docs."
    return {"text": text, "confidence": 0.42}
