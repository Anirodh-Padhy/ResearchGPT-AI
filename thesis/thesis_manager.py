from src.database import (
    conn,
    cursor
)

# =====================================
# SAVE DOCUMENT
# =====================================

def save_thesis_document(

    username,

    document_type,

    content
):

    cursor.execute(

        """

        INSERT INTO thesis_documents (

            username,

            document_type,

            document_content

        )

        VALUES (?, ?, ?)

        """,

        (

            username,

            document_type,

            content
        )
    )

    conn.commit()

# =====================================
# LOAD DOCUMENTS
# =====================================

def load_thesis_documents(username):

    cursor.execute(

        """

        SELECT document_type,
               document_content,
               created_at

        FROM thesis_documents

        WHERE username=?

        ORDER BY created_at DESC

        """,

        (username,)
    )

    return cursor.fetchall()