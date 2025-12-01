# Core\chatbot

from typing import Optional

# Modelo Pydantic
from models import LinkedinPost

# Conexión a la API
from .api_client import OpenAIClient


class LinkedinChatbot:
    """
    Lógica principal del chatbot de terminal para generar posts de LinkedIn.
    """
    def __init__(self, model: str = "gpt-4.1-mini"):
        self.client = OpenAIClient(model=model)

    def ask_user_idea(self) -> Optional[str]:
        """
        Solicita al usuario la idea del post por terminal.
        Devuelve la cadena de texto o None si el usuario quiere salir.
        """
        print("\nEscribe la idea de tu post de LinkedIn (o 'salir' para terminar):")
        idea = input("> ").strip()

        if idea.lower() in {"salir", "exit", "q"}:
            return None
        if not idea:
            print("La idea no puede estar vacía. Inténtalo de nuevo.")
            return self.ask_user_idea()
        return idea

    def generate_and_show_post(self, idea: str) -> None:
        """
        Llama al cliente de OpenAI para generar el post y lo muestra por pantalla.
        """
        print("\nGenerando tu post de LinkedIn...\n")

        post, error = self.client.generate_linkedin_post(idea)

        if error:
            print("Ha ocurrido un problema:")
            print(error)
            return

        if not post:
            print("No se ha podido generar el post por un motivo desconocido.")
            return

        self._print_post(post)

    def _print_post(self, post: LinkedinPost) -> None:
        """
        Muestra el contenido del post de forma organizada en la terminal.
        """
        print("========================================")
        print("            POST GENERADO")
        print("========================================\n")

        print("📝 Título:")
        print(post.title)
        print("\n📄 Contenido:")
        print(post.content)
        print("\n🏷️  Categoría:")
        print(post.category)
        print("\n🔖 Hashtags:")
        print(" ".join(post.hashtags))
        print("\n========================================\n")

