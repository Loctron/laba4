from fuzzy.membership import MembershipFunction

class Fuzzifier:

    def fuzzify(self, var, value, terms):

        res = {}

        for t in terms:

            mu = MembershipFunction.trapezoidal(
                value,
                t["p1"], t["p2"], t["p3"], t["p4"]
            )

            res[t["name"]] = float(mu)

        return res