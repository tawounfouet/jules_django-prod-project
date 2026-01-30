from pathlib import Path
import environ
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

if os.path.exists(BASE_DIR / '.env.prod'):
    environ.Env.read_env(BASE_DIR / '.env.prod')

from .base import *

DEBUG = False
