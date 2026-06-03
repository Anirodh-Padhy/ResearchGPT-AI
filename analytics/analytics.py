import pandas as pd
from src.database import cursor

def get_paper_analytics():

    cursor.execute(
        """
        SELECT username,
               COUNT(*)
        FROM research_papers
        GROUP BY username
        """
    )

    return pd.DataFrame(
        cursor.fetchall(),
        columns=[
            "User",
            "Paper Count"
        ]
    )

def get_chat_analytics():

    cursor.execute(
        """
        SELECT paper_name,
               COUNT(*)
        FROM research_chat_history
        GROUP BY paper_name
        """
    )

    return pd.DataFrame(
        cursor.fetchall(),
        columns=[
            "Paper",
            "Questions"
        ]
    )

def get_review_count():

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM literature_reviews
        """
    )

    result = cursor.fetchone()

    return result[0] if result else 0

def get_gap_count():

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM research_gaps
        """
    )

    result = cursor.fetchone()

    return result[0] if result else 0