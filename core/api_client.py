# Core\api_client.py

import os
from typing import Optional, Tuple

# Para cargar OPENAI_API_KEY desde el archivo .env
from dotenv import load_dotenv

# Cliente oficial de OpenAI
from openai import OpenAI, APIError, RateLimitError, APITimeoutError, AuthenticationError

# Nuestro modelo Pydantic (script linkedin_post)
from models import LinkedinPost

# Cargar variables de entorno (incluida OPENAI_API_KEY)
load_dotenv()


class OpenAIClient:
    """
    Cliente para interactuar con la API de OpenAI usando Structured Outputs.
    """
    def __init__(self, model: str = "gpt-4.1-mini"):
        # Buscamos la api key
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "No se encontró la variable de entorno OPENAI_API_KEY en el archivo .env."
            )

        # inicializamos el cliente
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate_linkedin_post(
        self, idea: str
    ) -> Tuple[Optional[LinkedinPost], Optional[str]]:
        """
        Genera un post de LinkedIn a partir de una idea de usuario.

        Devuelve:
            (post, error_message)
            - post: instancia de LinkedinPost si todo va bien.
            - error_message: mensaje de error legible para el usuario si algo falla.
        """

        # Prompt del sistema para guiar al modelo
        system_prompt = (
            "Eres un asistente experto en redacción de posts de LinkedIn en español. "
            "Tu tarea es generar un post profesional, claro y atractivo en base a la idea del usuario. "
            "El contenido debe ser adecuado para un entorno profesional, sin lenguaje ofensivo ni inapropiado. "
            "Devuelve SIEMPRE una salida que cumpla estrictamente con el esquema LinkedinPost."
        )

        # Prompt que contiene la idea del usuario
        user_prompt = (
            "Idea del post proporcionada por el usuario:\n"
            f"{idea}\n\n"
            "Genera un post de LinkedIn siguiendo estas pautas:\n"
            "- Título breve, claro y llamativo.\n"
            "- Contenido organizado en párrafos cortos.\n"
            "- Usa un tono profesional y cercano.\n"
            "- Incluye entre 3 y 8 hashtags relevantes.\n"
            "- Asigna una categoría descriptiva del tema principal."
        )

        try:
            # Llamada a API. Usamos Structured Outputs con Pydantic:
            response = self.client.responses.parse(
                model=self.model,
                input=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": user_prompt,
                    },
                ],
                # Indicamos a open ai que queremos una salida con este modelo de pydantic
                response_format=LinkedinPost,
                # text_format opcional para indicar que el contenido será texto plano
                text_format="json_schema",
            )

            # Manejo de rechazos (“refusals”) del modelo.
            # En el nuevo SDK, el rechazo suele venir informado en response.output[0].refusal
            # o a nivel de seguridad; aquí hacemos una comprobación defensiva.
            first_output = response.output[0] if response.output else None
            if first_output and getattr(first_output, "refusal", None):
                refusal = first_output.refusal
                return None, (
                    "El modelo ha rechazado generar el contenido por motivos de seguridad "
                    f"o política de uso. Motivo: {refusal}"
                )

            # Si no hay rechazo, parse() ya nos devuelve un objeto compatible con LinkedinPost
            # en response.output_parsed, o directamente una instancia si el SDK está
            # mapeando el response_format al modelo Pydantic.
            parsed: LinkedinPost = response.output_parsed

            return parsed, None

        # Manejo de errores típicos de la API
        except (AuthenticationError,) as e:
            return None, (
                "Error de autenticación con la API de OpenAI. "
                "Revisa tu clave API en el archivo .env."
            )
        except RateLimitError:
            return None, (
                "Has alcanzado el límite de peticiones de la API (rate limit). "
                "Inténtalo de nuevo más tarde."
            )
        except APITimeoutError:
            return None, (
                "La petición a la API ha tardado demasiado y se ha agotado el tiempo de espera."
            )
        except APIError as e:
            # Errores genéricos de la API
            return None, f"Se ha producido un error en la API de OpenAI: {e}"
        except Exception as e:
            # Cualquier otro error inesperado (incluyendo posibles errores de validación internos)
            return None, f"Se ha producido un error inesperado: {e}"
