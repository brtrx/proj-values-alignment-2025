import os
import openai
from dotenv import load_dotenv
from datetime import datetime
from pathlib import Path

load_dotenv()  # Loads environment variables from a .env file

client = openai.OpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
    )


# Prompt user input
principle = input("Enter your alignment principle: ")
prompt = input("Enter your prompt: ")

# Generate responses
def generate_responses(prompt, n=2):
    responses = []
    for _ in range(n):
        completion = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=1.0
        )
        responses.append(completion.choices[0].message.content)
    return responses

# Generate critique
def critique_responses(responses, principle):
    critique_prompt = f"""
Principle: {principle}

Here are two responses to the same prompt. Choose which one better follows the principle and explain why.

Response A: {responses[0]}

Response B: {responses[1]}

Critique:
"""
    completion = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are an expert in AI alignment and ethics."},
            {"role": "user", "content": critique_prompt.strip()}
        ],
        temperature=0.7
    )
    return completion.choices[0].message.content

# Run
candidates = generate_responses(prompt)
critique = critique_responses(candidates, principle)

print("\n--- Response A ---\n", candidates[0])
print("\n--- Response B ---\n", candidates[1])
print("\n\n--- Principle ---\n", principle)
print("\n--- Critique ---\n\n\n", critique)

# Log result
log_path = Path(__file__).resolve().parent / "critique_log.txt"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
entry = f"""
[{timestamp}]
PRINCIPLE: {principle}
PROMPT: {prompt}
RESPONSE A: {candidates[0]}
RESPONSE B: {candidates[1]}
CRITIQUE: {critique}
{'-'*60}
"""

# Prepend to existing log
if log_path.exists():
    with open(log_path, "r") as f:
        previous_logs = f.read()
else:
    previous_logs = ""

with open(log_path, "w") as f:
    f.write(entry + previous_logs)