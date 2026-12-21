import sqlite3

def export_table(conn, table):
    """Return every row of the requested table (used by the nightly export)."""
    return conn.execute("SELECT * FROM " + table).fetchall()
