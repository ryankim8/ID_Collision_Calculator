import re

from flask import Flask, render_template, request

app = Flask(__name__)

# Format symbols: # = digit (0-9). Max 10 digits.
PRESETS = {
    "numeric4": "####",
    "Social Security Number": "#########",
    "custom": "",
}

VALID_FORMAT = re.compile(r"^#{0,10}$")


@app.route("/", methods=["GET", "POST"])
def index():
    selected = "numeric4"
    id_format = PRESETS[selected]
    error = None

    if request.method == "POST":
        selected = request.form.get("id_format", "numeric4")
        previous = request.form.get("previous", "")
        typed = request.form.get("format", "")

        if selected == "custom":
            # Custom: keep whatever the user typed.
            id_format = typed
        elif selected != previous:
            # A new preset was picked: autofill its format.
            id_format = PRESETS.get(selected, "")
        elif typed != PRESETS.get(selected):
            # Same preset, but the user edited the format: treat it as custom.
            selected = "custom"
            id_format = typed
        else:
            id_format = typed

        if not VALID_FORMAT.match(id_format):
            error = "Format can only contain #, up to 10 digits."

        # print("Selected:", selected, "ID Format:", id_format, "Error:", error)

    return render_template(
        "index.html", selected=selected, id_format=id_format, error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
