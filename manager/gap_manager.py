from src.database import (
    conn,
    cursor
)

# =====================================
# SAVE GAP ANALYSIS
# =====================================

def save_gap_analysis(

    username,

    analysis
):

    cursor.execute(

        """

        INSERT INTO research_gaps (

            username,

            gap_analysis

        )

        VALUES (?, ?)

        """,

        (

            username,

            analysis
        )
    )

    conn.commit()

# =====================================
# LOAD GAP ANALYSIS
# =====================================

def load_gap_history(username):

    cursor.execute(

        """

        SELECT gap_analysis,
               created_at

        FROM research_gaps

        WHERE username=?

        ORDER BY created_at DESC

        """,

        (username,)
    )

    return cursor.fetchall()