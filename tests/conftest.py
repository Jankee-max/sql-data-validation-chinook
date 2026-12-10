import sqlite3
from pathlib import Path

import pytest

DB_PATH = Path(__file__).parent.parent / "data" / "Chinook_Sqlite.sqlite"


@pytest.fixture
def conn():
    conexion = sqlite3.connect(DB_PATH)
    yield conexion
    conexion.close()