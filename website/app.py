# Flask website to view, search and add penguin records
import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
db_file = os.path.join(os.path.dirname(__file__), "..", "database", "penguins.db")

# columns the user can search by (shown in the dropdown)
columns = {
    "species": "Species",
    "island": "Island",
    "bill_length_mm": "Bill length (mm)",
    "bill_depth_mm": "Bill depth (mm)",
    "flipper_length_mm": "Flipper length (mm)",
    "body_mass_g": "Body mass (g)",
    "sex": "Sex",
    "year": "Year",
}

# columns that hold text, these need an exact match
# (otherwise searching "male" would also show "female")
text_columns = ["species", "island", "sex"]

# picture shown on the home page card for each species
species_images = {
    "Adelie": "adelie.jpg",
    "Chinstrap": "chinstrap.jpg",
    "Gentoo": "gentoo.jpg",
}

species_list = ["Adelie", "Chinstrap", "Gentoo"]
island_list = ["Biscoe", "Dream", "Torgersen"]
sex_list = ["female", "male"]


def get_rows(sql, values=()):
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, values).fetchall()
    conn.close()
    return rows


@app.route("/")
def home():
    # numbers for the summary boxes
    total = get_rows("SELECT COUNT(*) AS n FROM penguins")[0]["n"]
    species_count = get_rows("SELECT COUNT(DISTINCT species) AS n FROM penguins")[0]["n"]
    island_count = get_rows("SELECT COUNT(DISTINCT island) AS n FROM penguins")[0]["n"]
    years = get_rows("SELECT MIN(year) AS first, MAX(year) AS last FROM penguins")[0]

    # number of penguins and average body mass for each species
    species_rows = get_rows("""
        SELECT species, COUNT(*) AS n, ROUND(AVG(body_mass_g)) AS avg_mass,
               ROUND(AVG(flipper_length_mm)) AS avg_flipper
        FROM penguins GROUP BY species ORDER BY species
    """)

    # the heaviest species is used as 100% for the bar chart
    max_mass = max(r["avg_mass"] for r in species_rows)

    return render_template("home.html", total=total, species_count=species_count,
                           island_count=island_count, years=years,
                           species_rows=species_rows, max_mass=max_mass,
                           images=species_images)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/data")
def data():
    column = request.args.get("column", "")
    value = request.args.get("value", "").strip()

    if column in columns and value != "":
        if column in text_columns:
            # ignore upper/lower case, but the whole word must match
            sql = "SELECT * FROM penguins WHERE LOWER(" + column + ") = LOWER(?) ORDER BY id"
            rows = get_rows(sql, (value,))
        else:
            # numbers: show anything that contains the typed value
            sql = "SELECT * FROM penguins WHERE " + column + " LIKE ? ORDER BY id"
            rows = get_rows(sql, ("%" + value + "%",))
    else:
        column = ""
        value = ""
        rows = get_rows("SELECT * FROM penguins ORDER BY id")

    return render_template("data.html", rows=rows, columns=columns,
                           column=column, value=value)


@app.route("/add", methods=["GET", "POST"])
def add():
    error = None

    if request.method == "POST":
        species = request.form["species"]
        island = request.form["island"]
        sex = request.form["sex"]

        try:
            bill_length = float(request.form["bill_length_mm"])
            bill_depth = float(request.form["bill_depth_mm"])
            flipper = int(request.form["flipper_length_mm"])
            mass = int(request.form["body_mass_g"])
            year = int(request.form["year"])
        except ValueError:
            error = "Please fill in every field with valid numbers."
        else:
            if species not in species_list or island not in island_list or sex not in sex_list:
                error = "Please choose a valid species, island and sex."
            elif bill_length <= 0 or bill_depth <= 0 or flipper <= 0 or mass <= 0:
                error = "Measurements must be greater than 0."

        if error is None:
            conn = sqlite3.connect(db_file)
            conn.execute("""
                INSERT INTO penguins (species, island, bill_length_mm, bill_depth_mm,
                                      flipper_length_mm, body_mass_g, sex, year)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (species, island, bill_length, bill_depth, flipper, mass, sex, year))
            conn.commit()
            conn.close()
            return redirect(url_for("data", added=1))

    return render_template("add.html", error=error, species=species_list,
                           islands=island_list, sexes=sex_list)


if __name__ == "__main__":
    app.run(debug=True)
