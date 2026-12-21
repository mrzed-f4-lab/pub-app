import sqlite3

def delete_rows(conn, table, where):
    # bulk delete used by the retention job
    conn.execute("DELETE FROM " + table + " WHERE " + where)
