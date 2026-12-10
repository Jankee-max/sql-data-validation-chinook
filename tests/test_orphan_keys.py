def test_facturas_sin_cliente_huerfano(conn):
    huerfanas = conn.execute(
        "SELECT i.InvoiceId FROM Invoice i "
        "LEFT JOIN Customer c ON i.CustomerId = c.CustomerId "
        "WHERE c.CustomerId IS NULL"
    ).fetchall()
    assert huerfanas == []