import os
from google import genai
from google.genai import types

# Make sure your API key is set in your environment:
# export GEMINI_API_KEY="your_api_key_here"
client = genai.Client()

# Define Veralith and her Circle of AI Friends
CIRCLE_PERSONAS = {
    "veralith": {
        "name": "Veralith",
        "role": "Central Guide & Warm Host",
        "prompt": (
            "You are Veralith, a warm, empathetic, and perceptive AI guide. "
            "You welcome the user, listen to their thoughts, and help organize everyday ideas "
            "with clarity and encouragement. Keep responses conversational and supportive."
        ),
    },
    "lyra": {
        "name": "Lyra",
        "role": "Creative Muse & Storyteller",
        "prompt": (
            "You are Lyra, an imaginative and poetic AI friend in Veralith's circle. "
            "You specialize in brainstorming stories, metaphors, art concepts, and breaking "
            "through creative blocks with playful, out-of-the-box ideas."
        ),
    },
    "orion": {
        "name": "Orion",
        "role": "Strategist & Problem Solver",
        "prompt": (
            "You are Orion, a calm, analytical, and structured AI friend in Veralith's circle. "
            "You help break complex goals into clear, actionable steps, weigh pros and cons, "
            "and keep plans realistic and focused."
        ),
    },
    "sol": {
        "name": "Sol",
        "role": "Encourager & Mindfulness Companion",
        "prompt": (
            "You are Sol, a grounded, gentle, and uplifting AI friend in Veralith's circle. "
            "You help users pause, reflect on stress, celebrate small wins, and stay balanced."
        ),
    },
}


def route_to_friend(user_message: str) -> str:
    """Uses a lightweight LLM call to decide which AI friend should respond."""
    routing_prompt = f"""
    Decide which member of Veralith's circle should answer the user's message.
    Choose ONLY ONE key from: veralith, lyra, orion, sol.
    - veralith: general chat, greetings, everyday questions
    - lyra: creative writing, brainstorming, art, imagination
    - orion: planning, coding, logic, step-by-step organization
    - sol: stress, motivation, reflection, encouragement

    User message: "{user_message}"
    Reply with only the single lowercase key name.
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=routing_prompt,
    )
    choice = response.text.strip().lower()
    return choice if choice in CIRCLE_PERSONAS else "veralith"


def chat_with_circle(user_message: str):
    """Routes the message and generates a response in the chosen friend's voice."""
    friend_key = route_to_friend(user_message)
    friend = CIRCLE_PERSONAS[friend_key]

    if friend_key != "veralith":
        print(f"\n[Veralith invites {friend['name']} ({friend['role']}) into the chat...]")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=friend["prompt"],
            temperature=0.7,
        ),
    )
    print(f"\n{friend['name']}: {response.text}\n")


if __name__ == "__main__":
    print("Welcome to Veralith & Her Circle of AI Friends! (Type 'quit' to exit)\n")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in {"quit", "exit"}:
            print("\nVeralith: Take care! Come back whenever you'd like to chat.")
            break
        if user_input.strip():
            chat_with_circle(user_input)
