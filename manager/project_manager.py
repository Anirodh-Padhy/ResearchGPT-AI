from src.database import (
    conn,
    cursor
)

def create_project(

    project_name,

    team_id,

    description
):

    cursor.execute(

        """

        INSERT INTO research_projects (

            project_name,

            team_id,

            description

        )

        VALUES (?, ?, ?)

        """,

        (

            project_name,

            team_id,

            description
        )
    )

    conn.commit()

def load_projects(team_id):

    cursor.execute(

        """

        SELECT *

        FROM research_projects

        WHERE team_id=?

        """,

        (team_id,)
    )

    return cursor.fetchall()