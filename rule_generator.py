class RuleGenerator:

    def __init__(self):
        self.terms = [
            "ОЧЕНЬ НИЗКАЯ",
            "НИЗКАЯ",
            "СРЕДНЯЯ",
            "ВЫСОКАЯ",
            "ОЧЕНЬ ВЫСОКАЯ"
        ]

    def generate(self):

        rules = []

        for i, a in enumerate(self.terms):
            for j, b in enumerate(self.terms):

                # классическая матрица Мамдани (обратная зависимость)
                k = 4 - max(i, j)

                conclusion = self.terms[k]

                rules.append((a, b, conclusion))

        return rules