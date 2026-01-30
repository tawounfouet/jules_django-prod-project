from pathlib import Path
import environ
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

if os.path.exists(BASE_DIR / '.env.dev'):
    environ.Env.read_env(BASE_DIR / '.env.dev')

from .base import *

DEBUG = True

# Email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
