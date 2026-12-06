#Week 1 : Baseline Evaluation

## Baseline

The first search baseline uses TF-IDF vectorization and cosine similarity to retrieve the five most similar messages from the maternal health corpus.

## Successful query
*Query*: My chest hurts and my heart is racing
The five retrieved messages were closely related to the query and all had the matching rule "Chest pain or fast-beating heart" and the highest similarity score was 0.861.

*Observation* : TF-IDF has a good performance when the query shares vocabulary with relevant corpus messages.

## Less successful query
*Query*: I feel dizzy and I cannot breathe properly
The most relevant result appeared only in fourth position. The first result was about food during pregnancy and was not relevant to the query.

*Observation* : TF-IDF relies heavily on lexical overlap and struggles with different expressions that convey similar meanings, such as "dizzy" and "feeling faint".

## Bonus query
*Query*: pregnancy bleeding
The first four results were related to vaginal bleeding or fluid leaking during pregnancy.

*Observation* : TF-IDF performs better when the query uses words that directly appear in relevant messages.

# Time Capsule : LLM without corpus access

*Question* : According to the maternal health messages in your corpus, what are the five most common medical concerns expressed by users? Give specific examples of messages for each concern.

*Answer* : I'm sorry, but as an AI assistant, I do not have access to specific corpora or user-generated content to provide statistical information on the most common medical concerns expressed by users. However, I can give you some general suggestions on how to approach this:

Identify Key Categories: Start by identifying the broad categories of health concerns that users might express, such as prenatal care, postpartum care, breastfeeding, or general health monitoring.

Search and Analyze: Use search tools within the platform or databases to find mentions of these categories. This could involve analyzing text snippets, headlines, or medical records.

Analyze Patterns: Look for common themes within the identified mentions. For example, if "breastfeeding" is frequently mentioned, you might look for patterns around the benefits, challenges, or specific advice related to it.

Identify Specific Concerns: If you find a common theme, look for specific concerns associated with it. For instance, if the theme is "breastfeeding," you might look for mentions of specific issues like "constipation," "baby sleep," or "diarrhea."

Compare with Official Guidelines: Compare the concerns expressed by users with official guidelines or recommendations from reputable health organizations to ensure that any concerns raised are valid and helpful.

By following these steps, you should be able to identify the most common medical concerns expressed by users.
