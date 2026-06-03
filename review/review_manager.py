from src.database import conn, cursor

def save_review(username, review):

    cursor.execute(
        """
        INSERT INTO literature_reviews (
            username,
            review_text
        )
        VALUES (?, ?)
        """,
        (username, review)
    )

    conn.commit()

def load_reviews(username):

    cursor.execute(
        """
        SELECT review_text,
               created_at
        FROM literature_reviews
        WHERE username=?
        ORDER BY created_at DESC
        """,
        (username,)
    )

    return cursor.fetchall()