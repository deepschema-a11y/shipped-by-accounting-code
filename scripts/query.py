"""query.py - the safe way to put user input in a query."""
import sqlite3

def find(conn, depot):
    return conn.execute("SELECT name FROM drivers WHERE depot = ?",
                        (depot,)).fetchall()

if __name__ == "__main__":
    c = sqlite3.connect(":memory:")
    c.execute("CREATE TABLE drivers(name TEXT, depot TEXT)")
    c.execute("INSERT INTO drivers VALUES ('Ana', 'Leeds')")
    print(find(c, "Leeds"), find(c, "x' OR '1'='1"))
