import os

from src.database import (
    conn,
    cursor
)

from uploads.pdf_processor import (
    extract_pdf_text
)

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

# =====================================
# SAVE PAPER
# =====================================

def save_paper(
    username,
    uploaded_file
):

    filepath = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(
        filepath,
        "wb"
    ) as f:

        f.write(
            uploaded_file.getbuffer()
        )

    try:

        paper_text = extract_pdf_text(
            filepath
        )

    except Exception as e:

        paper_text = ""

        print(
            f"PDF Extraction Error: {e}"
        )

    cursor.execute(

        """

        INSERT INTO research_papers (

            username,
            filename,
            filepath,
            extracted_text

        )

        VALUES (?, ?, ?, ?)

        """,

        (

            username,

            uploaded_file.name,

            filepath,

            paper_text
        )
    )

    conn.commit()

    # =====================================
    # EXTRACT PDF TEXT
    # =====================================

    paper_text = extract_pdf_text(
        filepath
    )

    # =====================================
    # SAVE TO DATABASE
    # =====================================

    cursor.execute(

        """

        INSERT INTO research_papers (

            username,

            filename,

            filepath,

            extracted_text

        )

        VALUES (?, ?, ?, ?)

        """,

        (

            username,

            uploaded_file.name,

            filepath,

            paper_text
        )
    )

    conn.commit()
    
# =====================================
# LOAD PAPERS
# =====================================

def load_papers(username):

    cursor.execute(

        """

        SELECT id,
               filename,
               filepath,
               upload_date

        FROM research_papers

        WHERE username=?

        ORDER BY upload_date DESC

        """,

        (username,)
    )

    return cursor.fetchall()

# =====================================
# DELETE PAPER
# =====================================

def delete_paper(paper_id):

    cursor.execute(

        """

        SELECT filepath

        FROM research_papers

        WHERE id=?

        """,

        (paper_id,)
    )

    result = cursor.fetchone()

    if result:

        filepath = result[0]

        if os.path.exists(filepath):

            os.remove(filepath)

    cursor.execute(

        """

        DELETE FROM research_papers

        WHERE id=?

        """,

        (paper_id,)
    )

    conn.commit()