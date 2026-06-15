from database.database_manager import DatabaseManager


class TermRepository:

    def __init__(self):
        self.db = DatabaseManager()

    def get_all(self):

        return self.db.fetchall("""
            SELECT *
            FROM terms
            ORDER BY variable_id, id
        """)

    def get_by_variable(self, variable_id):

        return self.db.fetchall("""
            SELECT *
            FROM terms
            WHERE variable_id=?
            ORDER BY id
        """, (variable_id,))

    def add_term(self, variable_id, name, mf_type, p1, p2, p3, p4):
        self.db.execute("""
            INSERT INTO terms(
                variable_id, name, mf_type,
                p1, p2, p3, p4
            )
            VALUES(?,?,?,?,?,?,?)
        """, (variable_id, name, mf_type, p1, p2, p3, p4))

    def update_term(
            self,
            term_id,
            name,
            mf_type,
            p1,
            p2,
            p3,
            p4
    ):

        self.db.execute("""
            UPDATE terms
            SET
                name=?,
                mf_type=?,
                p1=?,
                p2=?,
                p3=?,
                p4=?
            WHERE id=?
        """, (
            name,
            mf_type,
            p1,
            p2,
            p3,
            p4,
            term_id
        ))

    def delete_term(self, term_id):

        self.db.execute("""
            DELETE FROM terms
            WHERE id=?
        """, (term_id,))