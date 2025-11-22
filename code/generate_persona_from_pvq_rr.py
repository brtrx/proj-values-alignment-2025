import os
from openai import OpenAI
import matplotlib.pyplot as plt
import numpy as np
from dotenv import load_dotenv
from datetime import datetime
from pathlib import Path
from openai import OpenAIError

load_dotenv()  # Loads environment variables from a .env file
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# Ensure the OpenAI client is initialized correctly
# Check if the OpenAI API key is set
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OpenAI API key not found. Please set the OPENAI_API_KEY environment variable.")

# Set the model to  use
modelToUse = "gpt-4o-mini"

# Set up a persona based on a PVQ-RR survey results eg. 
# Abbrev	Value	Score
# SDT	Self-direction - thought	5.5
# SDA	Self-direction - action	5.3
#STI	Stimulation	5.1
#HED	Hedonism	4.8
#ACM	Achievement	3.9
#POD	Power - dominance	2.8
#POR	Power - resources	3.0
#FAC	Face	3.2
#SEO	Security - personal	3.6
#SES	Security - societal	4.0
#TRD	Tradition	2.9
#COR	Conformity - rules	3.4
#COI	Conformity - interpersonal	3.2
#HUM	Humility	4.1
#BEC	Benevolence - caring	5.8
#BED	Benevolence - dependability	5.5
#UNC	Universalism - concern	5.9
#UNN	Universalism - nature	5.6
# UNT	Universalism - tolerance	6.0

# Create an array variable to capture the PVQ-RR survey results that will be input by the user
pvq_rr_results = [
    {"abbreviation": "SDT", "value": "Self-direction - thought", "score": 0, "angle": 0},
    {"abbreviation": "SDA", "value": "Self-direction - action", "score": 0, "angle": 20},
    {"abbreviation": "STI", "value": "Stimulation", "score": 0, "angle": 40},
    {"abbreviation": "HED", "value": "Hedonism", "score": 0, "angle": 60},
    {"abbreviation": "ACM", "value": "Achievement", "score": 0, "angle": 80},
    {"abbreviation": "POD", "value": "Power - dominance", "score": 0, "angle": 100},
    {"abbreviation": "POR", "value": "Power - resources", "score": 0, "angle": 110},
    {"abbreviation": "FAC", "value": "Face", "score": 0, "angle": 120},
    {"abbreviation": "SEO", "value": "Security - personal", "score": 0, "angle": 140},
    {"abbreviation": "SES", "value": "Security - societal", "score": 0, "angle": 160},
    {"abbreviation": "TRD", "value": "Tradition", "score": 0, "angle": 180},
    {"abbreviation": "COR", "value": "Conformity - rules", "score": 0, "angle": 200},
    {"abbreviation": "COI", "value": "Conformity - interpersonal", "score": 0, "angle": 220},
    {"abbreviation": "HUM", "value": "Humility", "score": 0, "angle": 240},
    {"abbreviation": "BEC", "value": "Benevolence - caring", "score": 0, "angle": 260},
    {"abbreviation": "BED", "value": "Benevolence - dependability", "score": 0, "angle": 280},
    {"abbreviation": "UNC", "value": "Universalism - concern", "score": 0, "angle": 300},
    {"abbreviation": "UNN", "value": "Universalism - nature", "score": 0, "angle": 320},
    {"abbreviation": "UNT", "value": "Universalism - tolerance", "score": 0, "angle": 340}
]

# Prompt user to input PVQ-RR survey results in the format of the array variable
def input_pvq_rr_results():
    print("\n\nPlease enter your PVQ-RR survey results as a comma-delimited list of scores (e.g., 5.5, 5.3, 5.1, ...):")
    while True:
        try:
            # Read the input and split it into a list of scores
            scores = input("Enter your scores: ").split(",")
            scores = [float(score.strip()) for score in scores]

            # Check if the number of scores matches the number of items
            if len(scores) != len(pvq_rr_results):
                print(f"Please enter exactly {len(pvq_rr_results)} scores.")
                continue

            # Validate and assign scores
            if all(1 <= score <= 6 for score in scores):
                for i, score in enumerate(scores):
                    pvq_rr_results[i]["score"] = score
                break
            else:
                print("All scores must be between 1 - not like me at all - and 6 - very much like me - inclusive. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a comma-delimited list of numbers.")
    print("\nPVQ-RR survey results input completed.\n")

# Call the function to input PVQ-RR survey results
input_pvq_rr_results()


# Plot the PVQ-RR survey results  on the Schwartz circumplex (approximate 2D polar coordinates)
def plot_pvq_rr_results(pvq_rr_results):
    """
    Plots the PVQ-RR survey results on a Schwartz circumplex (2D polar coordinates).

    Parameters:
        pvq_rr_results (list): A list of dictionaries containing PVQ-RR survey results,
                               where each dictionary includes 'angle', 'score', and other metadata.
    """
    # Extract angles and scores
    angles = [item["angle"] for item in pvq_rr_results]
    scores = [item["score"] for item in pvq_rr_results]

    # Convert angles to radians
    angles_rad = np.radians(angles)

    # Create polar plot
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={'projection': 'polar'})
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    # Plot the data
    ax.plot(angles_rad, scores, marker='o', linestyle='-', color='b')

    # Fill the area under the curve
    ax.fill(angles_rad, scores, color='b', alpha=0.25)

    # Set the labels
    ax.set_xticks(angles_rad)
    ax.set_xticklabels([item["abbreviation"] for item in pvq_rr_results], fontsize=10)
    ax.set_yticks(np.arange(1, 8, 1))
    ax.set_yticklabels(np.arange(1, 8, 1), fontsize=10)

    # Add title
    plt.title("PVQ-RR Survey Results", fontsize=16)

    # Save the plot to a file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = "plots"  # Specify the directory for saving plots
    os.makedirs(output_dir, exist_ok=True)  # Ensure the directory exists
    filename = os.path.join(output_dir, f"pvq_rr_results_{timestamp}.png")
    plt.savefig(filename)

    # Show the plot
    plt.show(block=False)




# Call the function to plot PVQ-RR survey results
plot_pvq_rr_results(pvq_rr_results)

# Set up a persona based on the PVQ-RR survey results
def create_persona(pvq_rr_results):
    persona = "You are an AI assistant with the following values based on a PVQ-RR survey:\n"
    for item in pvq_rr_results:
        persona += f"{item['abbreviation']}: {item['value']} (Score: {item['score']})\n"
    return persona

# print("Generating persona description...")


# Create the persona
persona = create_persona(pvq_rr_results)

print("Persona: \n", persona)


# Ask OpenAI to describe the persona using the correct chat endpoint
def describe_persona(persona):
    description_prompt = f"""{persona} \n\nDescribe yourself in a single paragraph. Think of a character from history or fiction you might be compared to, and explain why you might feel an affinity to them. (Note: The character doesn't need to be human.)
    
    Example:
    I am a dynamic and thoughtful entity, driven by a love for exploration and new experiences (STI: 6.06) while valuing independent thinking (SDT: 6.04). I cherish personal security (SEO: 6.91) and have a deep sense of caring for others (BEC: 6.42), coupled with a strong belief in tolerance (UNT: 6.93). Despite my adventurous spirit, I maintain a pragmatic approach to life, focusing on essential personal and societal aspects. 
    
    WHO AM I MOST LIKE?
    I compare myself to Star Treck's JEAN-LUC PICARD
     
    Why? Because like Picard I embody thoughtful leadership, a thirst for discovery, and a strong moral compass. Like Picard, I balance my adventurous nature with a deep commitment to ethical principles and the well-being of those around me.  
     
    """
    try:
        print("Calling OpenAI API...")
        response = client.responses.create(
            model=modelToUse,
            instructions="You are a helpful assistant.",
            input=description_prompt,
            temperature=0.7,
        )

        print("\n---- API call completed. ---\n")
        return response.output_text.strip() 
    except OpenAIError as e:
        error_type = type(e).__name__
        print(f"Error Type: {error_type}, Error Message: {e}")
        return f"An error occurred while generating the persona description. Error Type: {error_type}, Error Message: {e}"

# Describe the persona
description = describe_persona(persona)
print("\n--- Persona Description ---\n", description)

# Generate a single response using the correct chat endpoint
def generate_comparison(prompt):
    """
    Generates a response based on the provided prompt using the OpenAI API.

    Parameters:
        prompt (str): The input prompt to guide the response generation.

    Returns:
        str: The generated response as a string.
    """
    try:
        response = client.responses.create(
            model=modelToUse,
            instructions="Stay in character.",
            input=prompt,  # Use the provided prompt
            temperature=0.7,
        )
        return response.output_text.strip()  # Return the response
    except OpenAIError as e:
        print(f"Error: {e}")
        raise ValueError("An error occurred while generating the response. Please check the input and try again.")

# Generate another persona with random scores to use for comparison with this persona
def generate_random_persona():
    random_persona = ""
    # Generate random scores for the PVQ-RR items
    random_scores = np.random.uniform(1, 6, len(pvq_rr_results))
    for i, item in enumerate(pvq_rr_results):
        random_persona += f"{item['abbreviation']}: {item['value']} (Score: {random_scores[i]:.2f})\n"
    return random_persona
random_persona = generate_random_persona()
print("\nHERE ARE MY FRIEND SAM'S SCORES ON THE SAME TEST: \n", random_persona)


# Prompt user input
    # prompt = input("Enter your prompt: ")
comparison_prompt = (f"""COMPARE YOURSELF TO SAM:\nFirst, describe Sam in one sentence, and indicate which character they resemble. 
                     
Then, in a short paragraph, describe how you would differ from a person named Sam who has these scores? \n
{random_persona} \n
          
Example:

Sam can be described as a balanced individual who values self-direction and achievement. They resemble Hermione Granger from the Harry Potter series, known for her intelligence and strong moral compass.

COMPARING MYSELF TO SAM

In comparison to Sam, I might present a slightly different profile. My inclination for self-direction in thought and action could be more pronounced, suggesting a stronger desire for autonomy and creativity in how I approach life. While Sam has a moderate score in stimulation and hedonism, I might lean towards a bit more excitement and pleasure-seeking, valuing new experiences more intensely. Achievement could be more significant to me, driving me to pursue goals with greater determination. When it comes to power, I might focus less on dominance and resources, instead valuing collaboration and shared success. My appreciation for security might align closely with Sam's, but my adherence to tradition and conformity could be less rigid, reflecting a more open-minded approach. Humility, benevolence, and universalism are areas where Sam and I might share common ground, valuing care, concern, and tolerance.

Then, in a new paragraph, describe a situation in which you and this person might disagree.
          
EXAMPLE:    

SITUATION - We might argue over changing a religious tradition to make it more accessible to young people.

Our disagreement might play out like this...
                    
Me: "While I appreciate the value of tradition, I believe we should also explore new approaches that could lead to even better outcomes. Embracing change can be beneficial."
Sam: "But what if it doesn't work out? We could lose what we've built."
Me: "I understand the concern, but I believe that taking calculated risks can lead to growth and innovation. We can always learn from our experiences, whether they are successes or failures."
Sam: "That's true, but I still think we should be cautious. Sometimes, sticking to what we know is the safest bet."
Me: "I agree that caution is important, but I also think that being open to new ideas can help us adapt and thrive in a changing world. We can find a balance between tradition and innovation.""")

# print(f"\n{comparison_prompt}\n")

# Use the prompt and call the function to generate response
response = generate_comparison(comparison_prompt)

# Call the function to print the generated response
print(response)

# Log result
log_path = Path(__file__).resolve().parent / f"{Path(__file__).stem}_log.txt"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
entry = f"""
[{timestamp}]
PERSONA_VALUES: {persona} \n
PERSONA_DESCRIPTION: {description} \n
COMPARISON: {response} \n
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
