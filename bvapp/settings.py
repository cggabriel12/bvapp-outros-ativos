import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get("BVAPP_SECRET_KEY", "bvapp-lab06b-demonstracao-local")
DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
ROOT_URLCONF = "bvapp.urls"
STATIC_URL = "/static/"
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Fortaleza"

INSTALLED_APPS = ["django.contrib.messages", "ativos"]
MIDDLEWARE = [
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]
MESSAGE_STORAGE = "django.contrib.messages.storage.cookie.CookieStorage"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": ["django.contrib.messages.context_processors.messages"],
        },
    },
]

ARQUIVO_ATIVOS = BASE_DIR / "dados" / "ativos.json"
USUARIO_DEMONSTRACAO = "carlos.teste"
