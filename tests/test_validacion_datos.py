def test_clientes_sin_email_nulo(conn):
    nulos = conn.execute("SELECT COUNT(*) FROM Customer WHERE Email IS NULL").fetchone()[0]
    assert nulos == 0