import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage, AssistantMessage
from azure.core.credentials import AzureKeyCredential

endpoint = "https://models.github.ai/inference"
model ="deepseek/DeepSeek-V3-0324"
token = os.environ.get("GITHUB_TOKEN")

if not token:
    print("Error: GITHUB_TOKEN environment variable is not set.")
    exit(1)

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

# Initialize conversation history
messages = [
    SystemMessage("You are a helpful assistant."),
]

print("Chatbot started! Type 'exit' or 'quit' to stop.")

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    # Add user message to history
    messages.append(UserMessage(user_input))

    try:
        response = client.complete(
            messages=messages,
            temperature=1.0,
            top_p=1.0,
            max_tokens=1000,
            model=model
        )

        ai_message = response.choices[0].message.content
        print(f"\nAI: {ai_message}")

        # Add assistant response to history to maintain context
        messages.append(AssistantMessage(ai_message))

    except Exception as e:
        print(f"\nAn error occurred: {e}")

