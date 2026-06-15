from fuzzy.fuzzification import Fuzzifier
from fuzzy.inference import InferenceEngine
from fuzzy.defuzzification import Defuzzifier
from fuzzy.membership import MembershipFunction

class FuzzyController:

    def __init__(self, vr, tr, rr):
        self.vr = vr
        self.tr = tr
        self.rr = rr

        self.fuzz = Fuzzifier()
        self.inf = InferenceEngine()
        self.defz = Defuzzifier()

    def run(self, inputs):

        fuzz = {}

        for name, val in inputs.items():
            for v in self.vr.get_all():
                if v["name"] == name:
                    terms = self.tr.get_by_variable(v["id"])
                    fuzz[name] = self.fuzz.fuzzify(v, val, terms)

        print("FUZZ =", fuzz)
        print(self.rr.get_all())
        agg = self.inf.evaluate(self.rr.get_all(), fuzz)

        print("AGG =", agg)
        print("RULES =", self.rr.get_all())
        
        if not agg:
            return fuzz, {}, 0.0, {}

        out_var = list(agg.keys())[0]

        surface = self.build_surface(agg[out_var], out_var)

        result = self.defz.centroid(surface)

        return fuzz, agg, result, surface
    
    def build_surface(self, fuzzy_output, var_name):

        var = next(v for v in self.vr.get_all() if v["name"] == var_name)
        terms = self.tr.get_by_variable(var["id"])

        surface = {}

        for t in terms:

            activation = fuzzy_output.get(t["name"], 0.0)

            for x in range(int(var["min_value"]), int(var["max_value"]) + 1):

                mu = MembershipFunction.trapezoidal(
                    x,
                    t["p1"], t["p2"], t["p3"], t["p4"]
                )

                clipped = min(mu, activation)

                surface[x] = max(surface.get(x, 0.0), clipped)
        
        print("max mu =", max(surface.values()))
        print("nonzero =", sum(1 for v in surface.values() if v > 0))
        print("FUZZY OUTPUT =", fuzzy_output)
        return surface