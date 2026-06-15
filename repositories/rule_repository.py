import json

from database.database_manager import DatabaseManager


class RuleRepository:

    def __init__(self):
        self.db = DatabaseManager()

    def get_all(self):

        rows = self.db.fetchall("""
            SELECT *
            FROM rules
            ORDER BY id
        """)

        for row in rows:

            row["condition"] = json.loads(
                row["condition"]
            )

            row["conclusion"] = json.loads(
                row["conclusion"]
            )

        return rows

    def add_rule(
            self,
            condition,
            conclusion
    ):

        self.db.execute("""
            INSERT INTO rules(
                condition,
                conclusion
            )
            VALUES(?,?)
        """, (
            json.dumps(
                condition,
                ensure_ascii=False
            ),
            json.dumps(
                conclusion,
                ensure_ascii=False
            )
        ))

    def delete_rule(self, rule_id):

        self.db.execute("""
            DELETE FROM rules
            WHERE id=?
        """, (rule_id,))