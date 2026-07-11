from flask import Flask, render_template_string, send_from_directory
import pandas as pd
import os

app = Flask(__name__, static_folder="../export")

RULES_CSV = "../export/apriori_rules.csv"
PLOTS_DIR = "../export/plots"

TEMPLATE = """
<!doctype html>
<html>
<head>
  <title>Weapon Maintenance - FPM Results</title>
  <style>
    body{font-family: Arial; margin: 20px;}
    table{border-collapse: collapse; width: 100%;}
    th, td{border: 1px solid #ddd; padding: 8px; text-align:left;}
    th{background:#f4f4f4;}
    img{max-width:100%; height:auto;}
  </style>
</head>
<body>
  <h1>Frequent Pattern Mining — Weapon Maintenance</h1>
  <h2>Top association rules</h2>
  {% if rules is not none %}
  <table>
    <tr><th>Antecedents</th><th>Consequents</th><th>Support</th><th>Confidence</th><th>Lift</th></tr>
    {% for r in rules %}
      <tr>
        <td>{{ r.antecedents }}</td>
        <td>{{ r.consequents }}</td>
        <td>{{ '%.3f'|format(r.support) }}</td>
        <td>{{ '%.2f'|format(r.confidence) }}</td>
        <td>{{ '%.2f'|format(r.lift) }}</td>
      </tr>
    {% endfor %}
  </table>
  {% else %}
    <p>No rules file found.</p>
  {% endif %}

  <h2>Plots</h2>
  {% for p in plots %}
    <h3>{{ p }}</h3>
    <img src="/static/plots/{{ p }}" alt="{{ p }}">
  {% endfor %}
</body>
</html>
"""

@app.route("/")
def index():
    rules = None
    if os.path.exists(RULES_CSV):
        df = pd.read_csv(RULES_CSV)
        
        df2 = df.sort_values("confidence", ascending=False).head(20)
        df2 = df2[["antecedents","consequents","support","confidence","lift"]]
        rules = df2.to_dict(orient="records")
    plots = []
    pd_plot_dir = os.path.join("../export/plots")
    if os.path.isdir(pd_plot_dir):
        plots = [f for f in os.listdir(pd_plot_dir) if f.lower().endswith((".png",".jpg",".jpeg"))]
    return render_template_string(TEMPLATE, rules=rules, plots=plots)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
