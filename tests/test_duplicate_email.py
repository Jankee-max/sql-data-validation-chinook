def test_clientes_sin_email_duplicado(conn):
    duplicados = conn.execute(
        "SELECT Email, COUNT(*) FROM Customer GROUP BY Email HAVING COUNT(*) > 1"
    ).fetchall()
    assert duplicados == []