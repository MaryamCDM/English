# Dataset Card: Maternal Health Synthetic Messages

## Description

This dataset contains synthetic English user messages related to maternal health issues. The messages were generated using Gemini 1.5 Flash and verified using Gemini 1.5 Pro. They represent different ways users may describe health symptoms or express concerns and ask for help.

## Source & Licensing

Original source: [IDinsight – Urgency Detection for Maternal Health](https://huggingface.co/datasets/IDinsight/urgency_detection_maternal_health_synthetic).

The dataset is distributed under the MIT License, which permits reuse and modification subject to its license conditions. This project uses the publicly available dataset for academic and research purposes.

## Structure

The dataset contains the following fields:

- `generated_user_message`: the synthetic message written by the user.
- `symptoms`: a list of symptoms associated with the message.
- `matching_rule`: the health rule matching the message.
- `new_rule`: an additional rule, when applicable.
- `new_symptoms`: additional symptoms, when applicable.
- `confidence`: the confidence score associated with the matching rule.
- `reason`: an explanation of why the message matches the selected rule.

The `generated_user_message` field is used as the `documents` variable in this project.

## Size & Statistics

- Number of documents: 12,792
- Total number of tokens: 172,921
- Average length: 13.52 tokens per message

Token counts were calculated using the `bert-base-uncased` tokenizer.

## Collection & Processing

The original dataset was created using approximately 4,000 messages collected by MomConnect to identify user personas and message characteristics. Gemini 1.5 Flash was then used to generate synthetic messages, and Gemini 1.5 Pro was used to verify that the generated messages matched the selected health issues.

For this project, the `generated_user_message` field was extracted from all available dataset splits and stored in the `documents` list. A sample of 10 messages was used for the initial NLP experiments.

## Limitations & Biases

The dataset contains synthetic messages rather than real conversations. Therefore, it may not fully represent the diversity and complexity of real user messages.

It focuses exclusively on maternal health and English-language messages, which limits its use for other medical domains and languages.

Some messages contain spelling mistakes, informal language and abbreviations. These characteristics may affect tokenization and model predictions.

The sample used for the initial experiments also contains many similar messages describing chest pain and a fast heartbeat. This may lead to biased observations that do not represent the entire dataset.

This dataset should not be used as a substitute for real clinical data or for making medical diagnoses or decisions.

## Dataset Documentation

See [DATASET_CARD.md](DATASET_CARD.md) for information about the dataset, its structure, collection process, statistics and limitations.
