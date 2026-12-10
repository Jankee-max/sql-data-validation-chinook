import sqlite3
from pathlib import Path

import pytest

DB_PATH = Path(__file__).parent.parent / "data" / "Chinook_Sqlite.sqlite"


@pytest.fixture
def conn():
    conexion = sqlite3.connect(DB_PATH)
    yield conexion
    conexion.close()

def test_clientes_sin_email_duplicado(conn):
    duplicados = conn.execute(
        "SELECT Email, COUNT(*) FROM Customer GROUP BY Email HAVING COUNT(*) > 1"
    ).fetchall()
    assert duplicados == []