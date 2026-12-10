def test_total_invoice_matches_line_items(conn):
    mismatches = conn.execute(
        "SELECT i.InvoiceId, i.Total, ROUND(SUM(l.UnitPrice * l.Quantity), 2) "
        "FROM Invoice i JOIN InvoiceLine l ON i.InvoiceId = l.InvoiceId "
        "GROUP BY i.InvoiceId "
        "HAVING ROUND(i.Total, 2) != ROUND(SUM(l.UnitPrice * l.Quantity), 2)"
    ).fetchall()
    assert mismatches == []