import ollama

MODEL = "qwen2.5:1.5b"

PROMPT = """
You are a classifier of maternal health messages.

Classify the following message into exactly one of these categories:
- description of symptoms
- request for help or advice
- asking whether a medical symptom is normal

Message: "I feel strange and something is not right. My chest feels a little different."

Return only the category name.
"""


def generate_response(temperature, seed=None):

    options = {
        "temperature": temperature,
        "num_predict": 60
    }

    if seed is not None:
        options["seed"] = seed

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": PROMPT
            }
        ],
        options=options
    )

    return response["message"]["content"]


print("\n=== TEMPERATURE 0 ===")

for i in range(3):
    result = generate_response(temperature=0)
    print(f"Generation {i + 1}: {result}")


print("\n=== TEMPERATURE 1.0 ===")

for i in range(3):
    result = generate_response(temperature=1.0)
    print(f"Generation {i + 1}: {result}")


print("\n=== TEMPERATURE 1.0 + FIXED SEED ===")

for i in range(3):
    result = generate_response(
        temperature=1.0,
        seed=42
    )
    print(f"Generation {i + 1}: {result}")
