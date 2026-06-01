from openai import OpenAI
from prompts import SYSTEM_PROMPT

def generate_study_guide(lecture_text: str, api_key: str) -> str:
    """
    Call OpenAI API to generate a study guide from the given lecture text.
    Returns the formatted markdown study guide.
    """
    client = OpenAI(api_key=api_key)
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": lecture_text}
    ]
    
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
        max_tokens=2000,
    )
    
    return resp.choices[0].message.content
