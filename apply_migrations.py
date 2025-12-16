"""
Простой скрипт для применения миграций Alembic программно к sqlite:///./test.db
"""
from alembic import command
from alembic.config import Config
import os

cfg = Config(os.path.join(os.path.dirname(__file__), 'alembic.ini'))
command.upgrade(cfg, 'head')
print('Migrations applied')

