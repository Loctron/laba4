from database.database_manager import DatabaseManager


class VariableRepository:

    def __init__(self):
        self.db = DatabaseManager()

    def get_all(self):

        return self.db.fetchall("""
            SELECT *
            FROM variables
            ORDER BY id
        """)

    def get_by_id(self, variable_id):

        return self.db.fetchone("""
            SELECT *
            FROM variables
            WHERE id = ?
        """, (variable_id,))

    def add_variable(
            self,
            name,
            variable_type="input",
            min_value=0,
            max_value=100
    ):

        return self.db.execute("""
            INSERT INTO variables(
                name,
                variable_type,
                min_value,
                max_value
            )
            VALUES(?,?,?,?)
        """, (
            name,
            variable_type,
            min_value,
            max_value
        ))

    def update_variable(
            self,
            variable_id,
            name,
            variable_type,
            min_value,
            max_value
    ):

        self.db.execute("""
            UPDATE variables
            SET
                name=?,
                variable_type=?,
                min_value=?,
                max_value=?
            WHERE id=?
        """, (
            name,
            variable_type,
            min_value,
            max_value,
            variable_id
        ))

    def delete_variable(self, variable_id):

        self.db.execute("""
            DELETE FROM variables
            WHERE id=?
        """, (variable_id,))