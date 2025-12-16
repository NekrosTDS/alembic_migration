from sqlalchemy import create_engine, inspect
from alembic.config import Config
import os

cfg = Config(os.path.join(os.path.dirname(__file__), 'alembic.ini'))
url = cfg.get_main_option('sqlalchemy.url') or 'sqlite:///./test.db'

engine = create_engine(url)

insp = inspect(engine)
if 'animals' not in insp.get_table_names():
    print('Table `animals` not found in DB at', url)
else:
    cols = insp.get_columns('animals')
    print('animals columns:')
    for c in cols:
        name = c.get('name')
        default = c.get('default')
        print(f"- {name} (default={default})")

