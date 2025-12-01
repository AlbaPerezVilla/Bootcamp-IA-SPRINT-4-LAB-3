# core\main.py

from core import LinkedinChatbot


def main() -> None:
    """
    Punto de entrada de la aplicación.
    Inicia el chatbot y gestiona el bucle principal.
    """
    print("========================================")
    print("   Chatbot de posts para LinkedIn")
    print("   (usando OpenAI Structured Outputs)")
    print("========================================")

    chatbot = LinkedinChatbot(model="gpt-4.1-mini")

    while True:
        idea = chatbot.ask_user_idea()
        if idea is None:
            print("\nSaliendo del chatbot. Chao!")
            break

        chatbot.generate_and_show_post(idea)


if __name__ == "__main__":
    main()
