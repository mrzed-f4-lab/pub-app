import sqlite3

def export_table(conn, table):
    # returns every row of the requested table
    return conn.execute("SELECT * FROM " + table).fetchall()
