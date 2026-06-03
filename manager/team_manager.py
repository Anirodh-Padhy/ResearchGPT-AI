from src.database import (
    conn,
    cursor
)

def create_team(

    team_name,

    owner
):

    cursor.execute(

        """

        INSERT INTO teams (

            team_name,

            owner

        )

        VALUES (?, ?)

        """,

        (

            team_name,

            owner
        )
    )

    conn.commit()

def get_teams(owner):

    cursor.execute(

        """

        SELECT *

        FROM teams

        WHERE owner=?

        """,

        (owner,)
    )

    return cursor.fetchall()