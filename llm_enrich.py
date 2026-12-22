import ollama
import json
import pandas as pd
from prompts import PROMPT_V1, PROMPT_V2


MODEL = "qwen2.5:1.5b"


def llm_classify(text: str, retries: int = 2) -> dict:
    """
    Classify a maternal health message using the local Qwen2.5 model.

    The model runs with temperature 0 and generates a JSON object
    containing one category. The output is validated against the
    predefined list of categories. If the response is invalid or
    cannot be parsed, the function retries up to the specified
    number of retries.

    Args:
        text (str): The maternal health message to classify.
        retries (int): Number of additional attempts after a failure.
            Defaults to 2.

    Returns:
        dict: A dictionary containing the predicted category.
              Returns "unknown" if all attempts fail.

    Known limitations:
        The model may confuse symptom descriptions with requests
        for help or medical information. Prompt V2 corrected some
        targeted errors but reduced the agreement rate with
        DistilBART from 40% to 20%. The model may also struggle
        with off-topic messages.
    """

    valid_categories = [
        "description of symptoms",
        "request for medical information",
        "request for help or advice",
        "unknown"
    ]

    prompt = f"""
    {PROMPT_V2}

    Message to classify:
    "{text}"
    """

    for attempt in range(retries + 1):
        try:
            response = ollama.chat(
                model=MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                format="json",
                options={"temperature": 0}
            )

            result = json.loads(response["message"]["content"])

            if not isinstance(result, dict):
                raise ValueError("The response is not a JSON object.")

            category = result.get("category")

            if category not in valid_categories:
                raise ValueError("Invalid category.")

            return {"category": category}

        except Exception as error:
            print(f"Attempt {attempt + 1} failed: {error}")

    return {"category": "unknown"}


def main():

    print("Loading pipeline sample...")

    pipeline_df = pd.read_csv("results/enriched_corpus.csv")

    results = []

    sample_df = pipeline_df.head(10)

    for i, row in sample_df.iterrows():
        message = row["message"]

        print(f"Classifying message {i + 1}/10...")

        result = llm_classify(message)
        category = result["category"]
        results.append({
            "doc_id": i + 1,
            "message": message,
            "llm_prediction": category
        })

    df = pd.DataFrame(results)

    df.to_csv(
        "results/llm_enriched_sample.csv",
        index=False
    )

    print("\nLLM classification completed!")
    print(df.head())

    print("\nResults saved to results/llm_enriched_sample.csv")

def test_classification():

    test_messages = [
        "I have a headache and feel dizzy.",
        "Help!",
        "The weather is beautiful today."
    ]

    for message in test_messages:
        result = llm_classify(message)

        print("\nMessage:", message)
        print("Prediction:", result)


if __name__ == "__main__":
    main()
