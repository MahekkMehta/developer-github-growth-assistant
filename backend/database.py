import sqlite3

DB = "github_history.db"


def create_table():

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS analysis (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT,

            followers INTEGER,

            repos INTEGER,

            growth_score INTEGER,

            portfolio_score INTEGER

        )
    """)

    conn.commit()

    conn.close()


def save_analysis(
    username,
    followers,
    repos,
    growth_score,
    portfolio_score
):

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO analysis (

            username,
            followers,
            repos,
            growth_score,
            portfolio_score

        )

        VALUES (?, ?, ?, ?, ?)
        """,

        (
            username,
            followers,
            repos,
            growth_score,
            portfolio_score
        )
    )

    conn.commit()

    conn.close()


def get_history():

    conn = sqlite3.connect(DB)

    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM analysis
        ORDER BY id DESC
    """)

    rows = cur.fetchall()

    conn.close()

    return rows