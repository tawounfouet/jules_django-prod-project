from pathlib import Path
import environ
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

if os.path.exists(BASE_DIR / '.env.stg'):
    environ.Env.read_env(BASE_DIR / '.env.stg')

from .base import *

DEBUG = env.bool('DEBUG', default=False)
