class MembershipFunction:

    @staticmethod
    def trapezoidal(x, a, b, c, d):

        if x <= a or x >= d:
            return 0.0

        if a < x <= b:
            return (x - a) / (b - a) if b != a else 0.0

        if b < x <= c:
            return 1.0

        if c < x < d:
            return (d - x) / (d - c) if d != c else 0.0

        return 0.0