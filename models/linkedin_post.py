# models_linkedin_post.py

"""
Modelo pydantic. Primer script necesario, en el resto se harán llamadas a este.
Se necesita un script __init__ para regular su funcionamiento. 
"""

from pydantic import BaseModel, Field, field_validator # BaseModel nos sirve para crear el módelo pydantic
from typing import List # Field nos sirve para validar campos


class LinkedinPost(BaseModel):
    """
    Modelo para realizar un post de LinkedIn generado por un chatbot.
    Compatible con Structured Outputs de la API de OpenAI.
    """

    # Titulo del post con validación
    title: str = Field(
        ...,
        min_length=5,
        max_length=120,
        description="Título atractivo y profesional para el post de LinkedIn."
    )

    # Contenido del post
    content: str = Field(
        ...,
        min_length=50,
        max_length=2500,
        description="Cuerpo del post, redactado en estilo profesional y cercano."
    )

    # Lista de hts que pueda llevar el post
    hashtags: List[str] = Field(
        ...,
        min_length=1,
        max_length=10,
        description="Lista de hashtags relevantes para el post."
    )

    # Categoría del contenido
    category: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Categoría del contenido, por ejemplo: 'IA', 'Carrera profesional', 'Marketing', etc."
    )

    # Validador para limpiar y organizar hts
    @field_validator("hashtags")
    @classmethod
    def validate_hashtags(cls, v: List[str]) -> List[str]:
        """
        Normaliza hashtags: elimina espacios, añade '#' si no lo tiene,
        y los devuelve en minúscula.
        """
        if not v:
            raise ValueError("Debe haber al menos un hashtag.")
        cleaned = []
        for h in v:
            h = h.strip()
            if not h:
                continue
            if not h.startswith("#"):
                h = "#" + h
            cleaned.append(h.lower())
        if not cleaned:
            raise ValueError("Los hashtags no pueden estar vacíos.")
        return cleaned

    # Validador genérico que elimina espacios sobrantes
    @field_validator("title", "content", "category")
    @classmethod
    def strip_whitespace(cls, v: str) -> str:
        return v.strip()
