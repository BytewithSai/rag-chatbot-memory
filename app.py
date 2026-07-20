from memory import (
    load_data_to_vector,
    delete_chat_history
)

from llm import run_agent


def main():

    print("=" * 50)
    print("🤖 Jarvis RAG Chatbot Started...")
    print("=" * 50)

    print("\nLoading Vector Database...\n")

    load_data_to_vector()

    print("Ready!\n")

    while True:

        prompt = input("You: ")

        if prompt.strip().lower() == "exit":
            print("\nGoodbye!\n")
            break

        if prompt.strip().lower() == "delete":
            delete_chat_history(1)
            print("Chat history deleted.\n")
            continue

        reply = run_agent(prompt, 1)

        print(f"\nJarvis: {reply}\n")


if __name__ == "__main__":
    main()