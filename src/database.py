import sqlite3
import bcrypt

conn = sqlite3.connect(
    "database/research.db",
    check_same_thread=False
)

cursor = conn.cursor()

# =====================================
# USERS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE,

    email TEXT UNIQUE,

    password BLOB,

    role TEXT,

    approved INTEGER DEFAULT 0
)

""")

# =====================================
# RESEARCH PAPERS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS research_papers (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    filename TEXT,

    filepath TEXT,

    extracted_text TEXT,

    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

# =====================================
# RESEARCH SESSIONS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS research_sessions (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    session_name TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

# =====================================
# WORKSPACE MEMORY
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS workspace_memory (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    content TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

# =====================================
# DEFAULT ADMIN ACCOUNT
# =====================================

cursor.execute(

    """

    SELECT *

    FROM users

    WHERE email=?

    """,

    ("admin@researchgpt.ai",)
)

admin = cursor.fetchone()

if not admin:

    hashed_password = bcrypt.hashpw(

        "admin123".encode(),

        bcrypt.gensalt()
    )

    cursor.execute(

        """

        INSERT INTO users (

            username,
            email,
            password,
            role,
            approved

        )

        VALUES (?, ?, ?, ?, ?)

        """,

        (

            "admin",

            "admin@researchgpt.ai",

            hashed_password,

            "admin",

            1
        )
    )

    conn.commit()

# =====================================
# RESEARCH CHAT HISTORY
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS research_chat_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    paper_name TEXT,

    question TEXT,

    answer TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

# =====================================
# LITERATURE REVIEWS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS literature_reviews (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    review_text TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

# =====================================
# RESEARCH GAPS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS research_gaps (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    gap_analysis TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

# =====================================
# PRESENTATIONS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS presentations (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    presentation_text TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

# =====================================
# THESIS DOCUMENTS
# =====================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS thesis_documents (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    document_type TEXT,

    document_content TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

cursor.execute("""

CREATE TABLE IF NOT EXISTS teams (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    team_name TEXT,

    owner TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

cursor.execute("""

CREATE TABLE IF NOT EXISTS team_members (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    team_id INTEGER,

    username TEXT

)

""")

conn.commit()

cursor.execute("""

CREATE TABLE IF NOT EXISTS research_projects (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    project_name TEXT,

    team_id INTEGER,

    description TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()