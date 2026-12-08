from flask import Flask, render_template, request
import numpy as np
from scipy import stats

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            raw = request.form.get("weights", "").strip()
            target = float(request.form.get("target", "500"))
            alpha = float(request.form.get("alpha", "0.05"))

            values = [float(x.strip()) for x in raw.replace("\n", ",").split(",") if x.strip()]
            data = np.array(values, dtype=float)

            if len(data) < 2:
                raise ValueError("Please enter at least 2 sample measurements.")
            if not np.all(np.isfinite(data)):
                raise ValueError("Measurements must be valid numbers.")
            if not 0 < alpha < 1:
                raise ValueError("Significance level must be between 0 and 1.")

            n = len(data)
            mean = float(np.mean(data))
            sd = float(np.std(data, ddof=1))
            se = sd / np.sqrt(n)

            # Two-sided one-sample t-test: H0: population mean = target
            t_stat, p_value = stats.ttest_1samp(data, popmean=target)
            df = n - 1
            critical_t = float(stats.t.ppf(1 - alpha / 2, df))
            margin = critical_t * se
            ci_low, ci_high = mean - margin, mean + margin

            # Simulated sampling distribution of sample means (illustrative)
            rng = np.random.default_rng(42)
            simulated = rng.normal(loc=mean, scale=sd, size=(3000, n)).mean(axis=1)
            hist, edges = np.histogram(simulated, bins=24)
            centers = ((edges[:-1] + edges[1:]) / 2).tolist()

            decision = "Reject H₀" if p_value < alpha else "Fail to reject H₀"
            explanation = (
                "The sample provides statistically significant evidence that the mean differs from the target."
                if p_value < alpha else
                "The sample does not provide enough statistical evidence that the mean differs from the target."
            )

            result = {
                "n": n, "mean": mean, "sd": sd, "se": se,
                "target": target, "t_stat": float(t_stat),
                "p_value": float(p_value), "alpha": alpha,
                "decision": decision, "explanation": explanation,
                "ci_low": float(ci_low), "ci_high": float(ci_high),
                "measurements": data.tolist(),
                "hist_labels": centers, "hist_values": hist.tolist(),
                "sample_labels": [f"Sample {i+1}" for i in range(n)],
                "sample_values": data.tolist()
            }
        except Exception as exc:
            error = str(exc)

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
