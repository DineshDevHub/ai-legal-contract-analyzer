import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_clause(clause):
    prompt = f"""
    Explain this legal clause in very simple business language.
    Also say why it is risky if applicable.

    Clause:
    {clause}
    """

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return res.choices[0].message.content