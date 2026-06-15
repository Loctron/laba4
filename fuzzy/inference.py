class InferenceEngine:

    def evaluate(self, rules, fuzz):

        output = {}

        for r in rules:

            condition = r["condition"]
            conclusion = r["conclusion"]

            activation = None

            for item in condition:
                mu = fuzz.get(item["variable"], {}).get(item["term"], 0.0)

                if activation is None:
                    activation = mu
                else:
                    op = item.get("op", "AND")

                    if op == "AND":
                        activation = min(activation, mu)
                    else:
                        activation = max(activation, mu)

            activation = activation or 0.0

            out_var = conclusion["variable"]
            out_term = conclusion["term"]

            output.setdefault(out_var, {})
            output[out_var][out_term] = max(
                output[out_var].get(out_term, 0.0),
                activation
            )

        return output