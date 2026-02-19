from transformers import pipeline

# Small lightweight model
generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

def generate_answer(context, question):
    prompt = f"""
Use the context below to answer the question clearly.

Context:
{context}

Question:
{question}

Answer:
"""

    result = generator(
        prompt,
        max_length=300,
        do_sample=True,
        temperature=0.7
    )

    return result[0]["generated_text"]
