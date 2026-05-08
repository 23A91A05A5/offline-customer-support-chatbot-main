import requests
import json
import time

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# Load templates
with open("prompts/zero_shot_template.txt", "r", encoding="utf-8") as f:
    zero_template = f.read()

with open("prompts/one_shot_template.txt", "r", encoding="utf-8") as f:
    one_template = f.read()

# Queries
queries = [
    "How do I track my order?",
    "My discount code is not working",
    "What is your return policy?",
    "Can I change my delivery address?",
    "How long does shipping take?",
    "I received a damaged product",
    "Can I cancel my order?",
    "Do you offer cash on delivery?",
    "Where is my refund?",
    "How to contact customer support?",
    "Do you ship internationally?",
    "My payment failed but money deducted",
    "Can I exchange a product?",
    "What payment methods are accepted?",
    "Is there any warranty on products?",
    "How to apply a coupon code?",
    "Why is my order delayed?",
    "Can I order without creating account?",
    "How to reset my password?",
    "Do you have bulk order discounts?"
]

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except Exception as e:
        return f"Error: {e}"

# Open results file
with open("eval/results.md", "w", encoding="utf-8") as f:

    # Header
    f.write("| Query # | Customer Query | Method | Response | Relevance | Coherence | Helpfulness |\n")
    f.write("|--------|----------------|--------|----------|-----------|-----------|-------------|\n")

    for i, query in enumerate(queries, 1):

        print(f"\n🔹 Processing Query {i}: {query}")

        # Zero-shot
        print("   ➤ Zero-Shot running...")
        zero_prompt = zero_template.replace("{query}", query)
        zero_response = query_ollama(zero_prompt)

        f.write(f"| {i} | {query} | Zero-Shot | {zero_response} |  |  |  |\n")

        time.sleep(1)  # small delay

        # One-shot
        print("   ➤ One-Shot running...")
        one_prompt = one_template.replace("{query}", query)
        one_response = query_ollama(one_prompt)

        f.write(f"| {i} | {query} | One-Shot | {one_response} |  |  |  |\n")

        print("   ✅ Done")

print("\n🎉 All queries processed!")
print("📄 Results saved to eval/results.md")