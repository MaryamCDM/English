
### Step 1 – Subword Tokenization

**A. Which of your corpus words got split into pieces, and why do you think so?**

The words "wont" and "alot" were split into smaller pieces: "won" + "##t" and "al" + "##ot". I think it's because because these  spellings are less common in the tokenizer's vocabulary.

**B. Explain why the number of tokens is higher than the number of words.**

The number of tokens is  higher than the number of words because some words are split into  subwords. Moreover, punctuation marks can also be counted as separate tokens.

**C. Why do you have a different number of tokens to the number of IDs?**

It's because the tokenizer's `encode()` method automatically adds two special tokens: `[CLS]` at the beginning and `[SEP]` at the end. Therefore, the number of IDs is two times higher than the number of tokens returned by `tokenizer.tokenize()`.

### Step 2 – Test your first pipeline

The sentiment analysis pipeline classified the first message as POSITIVE (0.984), the second one (0.991)  and the third one as NEGATIVE.

The first prediction is incorrect because the message describes potentially serious medical symptoms, such as "chest pain" and a fast heartbeat ("baby heart beat fast"). The other two predictions seem more logical  with the negative wording of the messages.

This experiment shows that sentiment analysis does not necessarily detect medical urgency.

**What does the truncation parameter do? Why should we include it or not?**

The `truncation=True` parameter tells the tokenizer to shorten sequences that exceed the model's maximum input length. It prevents errors when processing long texts. We should include it when working with documents of different lengths, especially when some texts may be too long for the model.

### Step 3 - Initial observations

The model frequently assigned high scores to the "description of symptoms" category, which is consistent with messages describing physical symptoms. It also identified requests for help when messages explicitly contained expressions such as "Help!" or "What I do?".

Note: Most messages are similar and describe chest pain or a fast heartbeat, so the results may be biased and may not represent the entire corpus.

**Label experiment :**
Changing the label from "request for medical information" to "asking whether a medical symptom is normal" significantly changed the scores. The new label received higher scores for messages containing questions such as "Is this bad?" or "Is this normal?". However, messages that only described symptoms received much lower scores. This experiment shows that the wording of candidate labels can strongly influence zero-shot classification results.

### Step 4 - Model Card Analysis

**1. Who uploaded the model, and what is its base model?**

The model was uploaded by `valhalla`. It is based on `facebook/bart-large-mnli` modem. It is a distilled version of this model, created by removing some of its layers to make it smaller and more efficient.

**2. What data was used for fine-tuning? Is it similar to our corpus?**

The model was fine-tuned on the Multi-Genre Natural Language Inference (MNLI) dataset. This dataset contains pairs of sentences used to identify relationships such as entailment, contradiction and neutrality. It is different from my corpus, which consists of synthetic maternal-health messages written by users.

**3. What is the model's license? Can it be used commercially?**

The model card does not explicitly specify a license. Moreover, we cannot confirm from this card alone if commercial use is permitted.

**4. Identify one limitation mentioned in the model card, or state what is not documented.**

The model card does not provide information about the model's performance on medical or healthcare-related texts. So, we do not know how reliable its predictions are when applied to maternal-health messages.

### Error Analysis
**Error 1 – Sentiment analysis**

The sentiment analysis model classified the message "baby heart beat fast n chest pain help" as POSITIVE with a score of 0.984. This is an incorrect prediction because the message describes worrying symptoms and asks for help. The model may have failed to understand the context of the message and the distress expressed by the user.

**Error 2 – Zero-shot classification**

With the original label "request for medical information", the model gave a relatively low score (0.263) to the message "Chest feels tight, heart racing. Scared. This normal?", even though the user explicitly asks whether the symptoms are normal. After changing the label to "asking whether a medical symptom is normal", the score increased to 0.960. This suggests that the original label did not clearly capture the meaning of the message. The result also shows that zero-shot classification is highly sensitive to the wording of candidate labels. Since the corpus sample has no manually annotated reference labels, this should be considered a potential classification error rather than a confirmed one.
