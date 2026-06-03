import bcrypt

from src.database import (
    conn,
    cursor
)

# =====================================
# REGISTER
# =====================================

def register_user(

    username,

    email,

    password,

    role
):

    hashed = bcrypt.hashpw(

        password.encode(),

        bcrypt.gensalt()
    )

    try:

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

                username,

                email,

                hashed,

                role,

                0
            )
        )

        conn.commit()

        return True, "Registration submitted. Awaiting admin approval."

    except Exception as e:

        return False, str(e)

# =====================================
# LOGIN
# =====================================

def login_user(

    email,

    password
):

    cursor.execute(

        """

        SELECT *

        FROM users

        WHERE email=?

        """,

        (email,)
    )

    user = cursor.fetchone()

    if not user:

        return False, "User not found.", None

    if user[5] == 0:

        return False, "Awaiting admin approval.", None

    if bcrypt.checkpw(

        password.encode(),

        user[3]
    ):

        return True, "Login successful.", user[4]

    return False, "Invalid password.", None

# =====================================
# PENDING USERS
# =====================================

def get_pending_users():

    cursor.execute("""

    SELECT id,
           username,
           email,
           role

    FROM users

    WHERE approved=0

    """)

    return cursor.fetchall()


# =====================================
# APPROVE USER
# =====================================

def approve_user(user_id):

    cursor.execute("""

    UPDATE users

    SET approved=1

    WHERE id=?

    """,

    (user_id,)
    )

    conn.commit()


# =====================================
# GET ALL USERS
# =====================================

def get_all_users():

    cursor.execute("""

    SELECT id,
           username,
           email,
           role,
           approved

    FROM users

    ORDER BY id DESC

    """)

    return cursor.fetchall()


# =====================================
# DELETE USER
# =====================================

def delete_user(user_id):

    cursor.execute(

        """

        SELECT role

        FROM users

        WHERE id=?

        """,

        (user_id,)
    )

    user = cursor.fetchone()

    if user and user[0] == "admin":

        return False

    cursor.execute(

        """

        DELETE FROM users

        WHERE id=?

        """,

        (user_id,)
    )

    conn.commit()

    return True

# =====================================
# UPDATE ROLE
# =====================================

def update_role(

    user_id,

    new_role
):

    cursor.execute(

        """

        SELECT role

        FROM users

        WHERE id=?

        """,

        (user_id,)
    )

    user = cursor.fetchone()

    if user and user[0] == "admin":

        return False

    cursor.execute(

        """

        UPDATE users

        SET role=?

        WHERE id=?

        """,

        (

            new_role,

            user_id
        )
    )

    conn.commit()

    return True
# =====================================
# GET USER BY EMAIL
# =====================================

def get_user_by_email(email):

    cursor.execute(

        """

        SELECT *

        FROM users

        WHERE email=?

        """,

        (email,)
    )

    return cursor.fetchone()


# =====================================
# GET USER COUNT
# =====================================

def get_user_count():

    cursor.execute(

        """

        SELECT COUNT(*)

        FROM users

        """

    )

    return cursor.fetchone()[0]