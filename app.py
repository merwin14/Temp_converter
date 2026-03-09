from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    r = ""
    if request.method == "POST":
        v = float(request.form["v"])
        f, t = request.form["f"], request.form["t"]
        c = v if f == "C" else (v - 32) * 5 / 9 if f == "F" else v - 273.15
        o = c if t == "C" else c * 9 / 5 + 32 if t == "F" else c + 273.15
        r = f'<div class="res">{v}° {f} = {round(o,2)}° {t}</div>'

    return f"""
    <html><head><style>
        * {{ margin:0; box-sizing:border-box; }}
        body {{ background:#0f0f1a; color:#eee; font-family:Arial;
               display:flex; justify-content:center; align-items:center; height:100vh; }}
        .card {{ background:#1a1a2e; padding:2.5rem; border-radius:16px;
                width:380px; box-shadow:0 0 40px rgba(233,69,96,0.15); }}
        h1 {{ text-align:center; color:#e94560; margin-bottom:1.5rem; font-size:1.6rem; }}
        input, select {{ padding:0.7rem; border:none; border-radius:8px;
                        background:#0f3460; color:#eee; font-size:1rem; }}
        input {{ width:100%; margin-bottom:1rem; }}
        .row {{ display:flex; gap:0.5rem; margin-bottom:1rem; align-items:center; }}
        .row select {{ flex:1; }}
        .arrow {{ color:#e94560; font-size:1.4rem; }}
        button {{ width:100%; padding:0.8rem; background:#e94560; color:#fff;
                 border:none; border-radius:8px; font-size:1.1rem; cursor:pointer;
                 transition:background 0.3s; }}
        button:hover {{ background:#ff6b81; }}
        .res {{ margin-top:1.2rem; text-align:center; padding:1rem;
               background:#0f3460; border-radius:8px; font-size:1.3rem; color:#53d8fb; }}
    </style></head><body>
    <div class="card">
        <h1>🌡️ Temp Converter</h1>
        <form method=POST>
            <input name=v type=number step=any placeholder="Enter temperature" required>
            <div class="row">
                <select name=f><option>C<option>F<option>K</select>
                <span class="arrow">→</span>
                <select name=t><option>F<option>C<option>K</select>
            </div>
            <button>Convert</button>
        </form>
        {r}
    </div>
    </body></html>"""

if __name__ == "__main__":
    app.run(debug=True, port=5001)
