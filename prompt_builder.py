import os

USE_AI = os.getenv("USE_AI", "false").lower() == "true"
if USE_AI:
    import openai
    from dotenv import load_dotenv
    load_dotenv()
    openai.api_key = os.getenv("OPENAI_API_KEY")


def build_prompt(answers):
    prompt = "You are an expert career counselor.\nThe following are the user's responses:\n"
    for i, ans in enumerate(answers, start=1):
        prompt += f"{i}. {ans}\n"
    prompt += """
Based on this information, suggest exactly 3 career options.
For each career:
- Give a short description
- List 2-3 pros
- List 2-3 cons

Format it as:
Career Name:
Description: ...
Pros: ...
Cons: ...
"""
    return prompt


def get_response(prompt):
    if USE_AI:
        return get_ai_response(prompt)
    else:
        return mock_ai_response(prompt)


def get_ai_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response['choices'][0]['message']['content']


def mock_ai_response(prompt):
    return """Career 1: Software Engineer
Description: Builds and maintains software applications.
Pros: High demand, good salary, remote work possible.
Cons: Long screen time, continuous learning required.

Career 2: Data Scientist
Description: Analyzes data to solve business problems.
Pros: High growth field, intellectually rewarding.
Cons: Can be stressful with tight deadlines, data cleaning is tedious.

Career 3: Graphic Designer
Description: Creates visual concepts and designs.
Pros: Creative freedom, flexible opportunities.
Cons: Competitive market, subjective feedback.
"""
