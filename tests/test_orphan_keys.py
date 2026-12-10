import sqlite3
from pathlib import Path

import pytest

DB_PATH = Path(__file__).parent.parent / "data" / "Chinook_Sqlite.sqlite"


@pytest.fixture
def conn():
    conexion = sqlite3.connect(DB_PATH)
    yield conexion
    conexion.close()


def test_facturas_sin_cliente_huerfano(conn):
    huerfanas = conn.execute(
        "SELECT i.InvoiceId FROM Invoice i "
        "LEFT JOIN Customer c ON i.CustomerId = c.CustomerId "
        "WHERE c.CustomerId IS NULL"
    ).fetchall()
    assert huerfanas == []