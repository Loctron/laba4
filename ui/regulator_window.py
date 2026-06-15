from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
import matplotlib.pyplot as plt

from fuzzy.membership import MembershipFunction


class RegulatorWindow(QWidget):

    def __init__(self, controller):
        super().__init__()

        self.controller = controller

        self.reliability = QLineEdit()
        self.harm = QLineEdit()

        self.btn = QPushButton("Рассчитать")
        self.res = QLabel()

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("НАДЁЖНОСТЬ"))
        layout.addWidget(self.reliability)

        layout.addWidget(QLabel("ВРЕД"))
        layout.addWidget(self.harm)

        layout.addWidget(self.btn)
        layout.addWidget(self.res)

        self.btn.clicked.connect(self.run)

    # =========================
    # MAIN
    # =========================
    def run(self):

        try:
            inputs = {
                "НАДЁЖНОСТЬ": float(self.reliability.text()),
                "ВРЕД": float(self.harm.text())
            }
        except ValueError:
            return

        fuzz, agg, result, surface = self.controller.run(inputs)

        self.res.setText(f"Result: {result:.2f}")

        if not surface:
            return

        self.draw_mamdani(result)

    # =========================
    # PLOT MAMDANI STYLE
    # =========================
    def draw_mamdani(self, centroid_x):

        var_id = next(
            v["id"]
            for v in self.controller.vr.get_all()
            if v["name"] == "РИСК"
        )

        terms = self.controller.tr.get_by_variable(var_id)

        x_range = range(0, 101)

        plt.figure(figsize=(10, 6))

        # =========================
        # 1. ORIGINAL MEMBERSHIP FUNCTIONS
        # =========================
        for t in terms:

            xs = []
            ys = []

            for x in x_range:
                mu = MembershipFunction.trapezoidal(
                    x, t["p1"], t["p2"], t["p3"], t["p4"]
                )
                xs.append(x)
                ys.append(mu)

            plt.plot(xs, ys, linestyle="--", alpha=0.4, label=t["name"])

        # =========================
        # 2. RULE CLIPPED AREAS
        # =========================
        # пересчитываем fuzzy output
        fuzz, agg, result, _ = self.controller.run({
            "НАДЁЖНОСТЬ": float(self.reliability.text()),
            "ВРЕД": float(self.harm.text())
        })

        fuzzy_output = agg.get("РИСК", {})

        for t in terms:

            activation = fuzzy_output.get(t["name"], 0.0)

            clipped_x = []
            clipped_y = []

            for x in x_range:

                mu = MembershipFunction.trapezoidal(
                    x, t["p1"], t["p2"], t["p3"], t["p4"]
                )

                clipped = min(mu, activation)

                clipped_x.append(x)
                clipped_y.append(clipped)

            plt.fill_between(
                clipped_x,
                clipped_y,
                alpha=0.25
            )

        # =========================
        # 3. AGGREGATION
        # =========================
        agg_surface = self.controller.build_surface(
            fuzzy_output,
            "РИСК"
        )

        xs = sorted(agg_surface.keys())
        ys = [agg_surface[x] for x in xs]

        plt.plot(xs, ys, linewidth=3, color="black", label="AGGREGATION")

        # =========================
        # 4. CENTROID
        # =========================
        plt.axvline(
            centroid_x,
            color="red",
            linestyle="--",
            linewidth=2,
            label=f"Centroid = {centroid_x:.2f}"
        )

        # =========================
        # STYLE 
        # =========================
        plt.title("Fuzzy Inference System")
        plt.xlabel("X")
        plt.ylabel("μ(x)")
        plt.grid(True, alpha=0.3)
        plt.legend()

        plt.show()