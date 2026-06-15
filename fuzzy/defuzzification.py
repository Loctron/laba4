class Defuzzifier:

    def centroid(self, data):
        if not data:
            return 0.0

        xs = sorted(data.keys())
        ys = [data[x] for x in xs]

        num = sum(x * y for x, y in zip(xs, ys))
        den = sum(ys)

        return num / den if den else 0.0