class MembershipFunction:

    @staticmethod
    def triangular(x, a, b, c):
        if x <= a or x >= c:
            return 0.0
        if a < x <= b:
            return (x - a) / (b - a) if b != a else 0.0
        if b < x < c:
            return (c - x) / (c - b) if c != b else 0.0
        return 0.0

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