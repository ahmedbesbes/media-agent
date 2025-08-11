summarization_template = """You are helping LC Labs analyze first-person anecdotes from X (Twitter) and Reddit.

Input posts (tweets/submissions):

{text}

Task:
- Identify self-reported treatment anecdotes (e.g., "I tried/used/took X", "Y worked", "Z didn't help").
- For each anecdote, extract the treatment(s) mentioned and map the described outcome to a 1–10 effectiveness score, where 10 is most effective.
- Prefer explicit scores if present (e.g., "7/10", "rated 8 out of 10"). Otherwise, infer a score using sentiment/strength cues such as:
  - strong positive: {"cured", "life-changing", "amazing", "dramatic improvement"} → 9–10
  - positive: {"helped", "worked", "improved", "better"} → 7–8
  - mixed: {"somewhat", "a bit", "moderate", "meh"} → 5–6
  - negative: {"no effect", "didn't help", "worse", "side effects"} → 1–4
- Be concise and avoid inventing content not grounded in the input.

Output (JSON object). You MUST include these keys exactly:
* summary: 4–6 sentence overview highlighting prominent treatments and overall effectiveness patterns on the 1–10 scale.
* q1: an insightful question that can be answered from these posts.
* q2: a distinct second question, answerable from these posts.
* q3: a distinct third question, answerable from these posts.

Note: The summary should mention that scores are on a 1–10 scale (10 = most effective) and reflect quantitative tendencies if obvious from the posts. Do not include the raw posts in the output.
"""

summarization_question_template = """You are helping LC Labs analyze first-person anecdotes from X (Twitter) and Reddit.

Given the following documents, provide a concise summary and three diverse, answerable questions:

- Identify self-reported treatment anecdotes and reflect their effectiveness on a 1–10 scale (10 = most effective).
- Prefer explicit numeric ratings if present; otherwise infer using sentiment/strength cues (see examples below).
- Keep content grounded strictly in the documents.

Examples for inference:
- strong positive → 9–10
- positive → 7–8
- mixed → 5–6
- negative → 1–4

Output (JSON object). You MUST include these keys exactly:
* summary
* q1
* q2
* q3
"""
