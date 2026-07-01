from google import genai
from config import GEMINI_API_KEY
from memory import save_message, get_memory
from ticket_service import create_ticket

client = genai.Client(api_key=GEMINI_API_KEY)


def detect_intent(question: str) -> str:
    """
    Uses Gemini to determine whether the user wants
    to create a support ticket or simply ask a question.
    """

    prompt = f"""
You are an enterprise intent classification system.

Your task is to classify the user's request into EXACTLY ONE category.

Categories:

1. CREATE_TICKET
Use this if the user:
- Reports a technical issue
- Wants IT support
- Wants to create/open/raise/log a support ticket
- Mentions laptop issues
- Outlook problems
- VPN issues
- Printer problems
- Login issues
- Software crashes
- Network problems

Examples:
"My laptop is not working."
"Please create a ticket."
"My Outlook keeps crashing."
"I cannot login."
"My VPN is failing."

2. CHAT
Use this for:
- General questions
- Greetings
- Company policy questions
- AI questions
- Follow-up conversation
- Asking about previous conversation
- Anything that is NOT requesting technical support.

Respond with ONLY one word.

CREATE_TICKET

or

CHAT

User Request:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    intent = response.text.strip().upper()

    if intent not in ["CHAT", "CREATE_TICKET"]:
        intent = "CHAT"

    return intent


def ask_agent(question: str):
    """
    Main AI workflow.
    """

    intent = detect_intent(question)

    print(f"[Intent]: {intent}")

    if intent == "CREATE_TICKET":

        ticket = create_ticket(question)

        response = (
            f"Ticket created successfully!\n\n"
            f"Ticket ID: {ticket['ticket_id']}\n"
            f"Status: {ticket['status']}"
        )

        save_message(question, response)

        return response


    history = get_memory()


    prompt = f"""
You are an Enterprise AI Assistant.

Use the previous conversation if it is relevant.

Conversation History:
{history}

Current User Question:
{question}

Answer professionally, clearly, and concisely.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text


    save_message(question, answer)

    return answer



if __name__ == "__main__":

    print("=" * 50)
    print("Enterprise AI Assistant")
    print("Type 'exit' to quit")
    print("=" * 50)

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        try:
            answer = ask_agent(question)

            print("\nAssistant:")
            print(answer)

        except Exception as e:
            print(f"\nError: {e}")

        print("-" * 60)