from src.database import (
    conn,
    cursor
)

# =====================================
# SAVE PRESENTATION
# =====================================

def save_presentation(

    username,

    presentation
):

    cursor.execute(

        """

        INSERT INTO presentations (

            username,

            presentation_text

        )

        VALUES (?, ?)

        """,

        (

            username,

            presentation
        )
    )

    conn.commit()

# =====================================
# LOAD PRESENTATIONS
# =====================================

def load_presentations(username):

    cursor.execute(

        """

        SELECT presentation_text,
               created_at

        FROM presentations

        WHERE username=?

        ORDER BY created_at DESC

        """,

        (username,)
    )

    return cursor.fetchall()