from src.database import (
    conn,
    cursor
)

# =====================================
# SAVE CHAT
# =====================================

def save_chat(

    username,

    paper_name,

    question,

    answer
):

    cursor.execute(

        """

        INSERT INTO research_chat_history (

            username,

            paper_name,

            question,

            answer

        )

        VALUES (?, ?, ?, ?)

        """,

        (

            username,

            paper_name,

            question,

            answer
        )
    )

    conn.commit()

# =====================================
# LOAD CHAT
# =====================================

def load_chat_history(username):

    cursor.execute(

        """

        SELECT paper_name,
               question,
               answer,
               created_at

        FROM research_chat_history

        WHERE username=?

        ORDER BY created_at DESC

        """,

        (username,)
    )

    return cursor.fetchall()