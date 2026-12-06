import ollama

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {
            "role": "user",
            "content": "According to the maternal health messages in your corpus, what are the five most common medical concerns expressed by users? Give specific examples of messages for each concern."
        }
    ],
)

print(response["message"]["content"])
