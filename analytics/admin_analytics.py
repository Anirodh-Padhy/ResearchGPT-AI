from src.database import cursor

def get_platform_stats():

    stats = {}

    cursor.execute(
        "SELECT COUNT(*) FROM users"
    )
    stats["users"] = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM research_papers"
    )
    stats["papers"] = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM research_chat_history"
    )
    stats["chats"] = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM literature_reviews"
    )
    stats["reviews"] = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM research_gaps"
    )
    stats["gaps"] = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM presentations"
    )
    stats["presentations"] = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM thesis_documents"
    )
    stats["thesis"] = cursor.fetchone()[0]

    return stats