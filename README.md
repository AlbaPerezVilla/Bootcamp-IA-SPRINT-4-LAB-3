# Chatbot de posts para LinkedIn (Terminal + OpenAI Structured Outputs)

Este proyecto implementa un chatbot por terminal que genera posts de LinkedIn utilizando la API de OpenAI con **Structured Outputs** y **Pydantic** para garantizar respuestas estructuradas y validadas.

## Estructura del proyecto

```text
├── main.py
├── models/
│   ├── __init__.py
│   └── linkedin_post.py
├── core/
│   ├── __init__.py
│   ├── chatbot.py
│   └── api_client.py
├── requirements.txt
├── .env
└── README.md


# En la terminal de VS CODE

# 1. Ir al directorio del proyecto
cd "C:\Users\albap\OneDrive\Escritorio\Bootcamp IA\SPRINT 4\LAB 3\linkedin_chatbot"

# 2. Activar el entorno virtual
.\venv\Scripts\Activate.ps1

# 3. Instalar las dependencias
pip install -r requirements.txt
# Se instalará el modelo de open ai que se haya indicado en requirements

# 4. Ejecutar el chatbot
python main.py