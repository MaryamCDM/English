# Maternal Health Message Triage System

The goal of this project is to analyse a text designed to classify maternal health messages and mainly to detect medical topics and messages, and to facilitate information retrieval

## Corpus
- Source : urgency_detection_maternal_health_synthetic (https://huggingface.co/datasets/IDinsight/urgency_detection_maternal_health_synthetic)
- Size : ~12 792 messages
- Why I chose it : My interest is to explore text classification, similarity detection and to do information retrieval in the medical field. This dataset focuses on maternal health and contains messages that have symptoms and medical rules so it's an adequate corpus for my goal.

## Setup
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies : `pip install -r requirements.txt`
4. Run the corpus loader : `python load_corpus.py`

## Week 1 Progress

I created a GitHub repository, set up a Python virtual environment, and installed the required libraries. I chose the [IDinsight maternal health synthetic dataset](https://huggingface.co/datasets/IDinsight/urgency_detection_maternal_health_synthetic), which contains 12,792 English messages and is relevant to my maternal health message triage project. I implemented a corpus loader that extracts the messages and computes basic statistics, as well as a TF-IDF search baseline using cosine similarity. I also installed Ollama and tested the Qwen 2.5 model from a Python script. One issue I encountered was that the dataset contains synthetic messages rather than real patient messages, so I had to adapt the project description accordingly.

## Week 2 Progress

This week, I tested a DistilBERT tokenizer and a zero-shot classification pipeline using DistilBART on my maternal health corpus. The zero-shot model frequently assigned high scores to the "description of symptoms" label, especially for messages describing chest pain and a fast heartbeat. I also observed that changing the wording of a candidate label significantly affected the classification scores. One issue encountered was the presence of spelling mistakes, informal language and abbreviations in the messages, which may affect model predictions. Finally, I created a dataset card to document the corpus, its structure, statistics and limitations.
