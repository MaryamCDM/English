### Step 1 – Temperature Experiment

In the first experiment, all three blocks produced the same classification: "request for help or advice". To check whether this was caused by the wording of the message, I tested a second sentence. The results were still identical for temperature 0 and temperature 1.0, but the fixed-seed block consistently returned "description of symptoms". This shows that changing the generation settings can affect the output, while fixing the seed makes the generation reproducible. I will use temperature 0 for my project because stable and consistent classifications are important for this task.

### Step 2 - Additional test

I tested the classifier on three messages, including a short message ("Help!") and an unrelated one ("The weather is beautiful today."). The model correctly classified the first two messages but incorrectly classified the unrelated message as a description of symptoms instead of returning "unknown". I also tested the retry mechanism by temporarily forcing an invalid category, which triggered the validation errors and eventually returned "unknown".

### Step 3 – Model Comparison

The agreement rate between DistilBART and Qwen2.5 was 40% (4 out of 10 documents).

I manually inspected the six disagreements. Qwen2.5 produced the most appropriate classification in three cases, DistilBART in one case, and neither model in two cases.

Qwen2.5 was better at identifying explicit requests for help or advice, especially when users described symptoms and directly asked for assistance. DistilBART correctly identified one request asking whether a medical symptom was normal, while Qwen2.5 classified it as a request for help or advice.

Both models showed difficulties distinguishing symptom descriptions from requests. Qwen2.5 also returned "unknown" for a message that clearly asked whether the symptoms were normal.

One limitation of this comparison is that the two models do not use exactly the same category labels. This may affect the agreement rate, as some categories have different levels of specificity.

### Step 4 – Prompt Refinement

I created PROMPT_V2 by adding two worked examples and explicit instructions to help the model distinguish symptom descriptions from requests for medical information and requests for help or advice.

The agreement rate decreased from 40% with PROMPT_V1 to 20% with PROMPT_V2. However, V2 corrected two of the three targeted classification errors. The model correctly identified two messages asking about the seriousness or normality of their symptoms.

On the other hand, some previously correct predictions changed. In particular, documents 7 and 9 were classified as requests for medical information instead of descriptions of symptoms. This suggests that the new instructions may have made the model too likely to select this category.

Using the same documents as worked examples and evaluation data is a limitation because the model has already seen these examples in its prompt. The evaluation is therefore not independent, and the results may not reflect its ability to classify new messages.
