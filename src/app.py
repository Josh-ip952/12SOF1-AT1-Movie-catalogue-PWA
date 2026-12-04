import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

DATABASE = './src/database/movies.db'

# --- Check if dabatase is working
conn = sqlite3.connect("your_database.db")
print(conn.execute("PRAGMA integrity_check;").fetchall())


def init_db():
    with open('./src/sql/setup.sql', 'r') as sql_file:
        sql_script = sql_file.read()

    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()
        cursor.executescript(sql_script)

# Show the initial home page, and hyperlinks on banner


@app.route("/")
@app.route("/home.html")
def home_page():
    return render_template("/home.html")


@app.route('/catalogue.html')
def catalogue_page():
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM Movies")
        movies = cursor.fetchall()

    return render_template('catalogue.html', movies=movies)

# Handle dropdown menu requests from html


@app.route('/catalogue.html', methods=['GET', 'POST'])
def catalogue():
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()

        if request.method == 'POST':

            # Calculate the start year and end year based on request from dropdown menu
            def calculate_year(selected_year, query):
                try:
                    query += ''
                    years = selected_year.split('-')
                    return int(years[0]), int(years[1])
                except ValueError:
                    query += ''

            def calculate_rating_order(selected_rating):
                if selected_rating == 'Best_to_worst':
                    return 'DESC'
                elif selected_rating == 'Worst_to_best':
                    return 'ASC'
                else:
                    return 'DESC'  # Best to worst by default

            query = 'SELECT * FROM Movies'
            selected_year = request.form.get('year')
            selected_rating = request.form.get('rating')
            rating_order = calculate_rating_order(selected_rating)
            parameters = []

            # Calculate the range for SQL
            try:
                year_start = calculate_year(selected_year, query)[0]
                year_end = calculate_year(selected_year, query)[1]
                parameters = year_start, year_end
                query += f' WHERE Year BETWEEN ? AND ? ORDER BY rating {rating_order};'

            except TypeError:
                query += f' ORDER BY rating {rating_order};'

            cursor.execute(query, parameters)
            movies = cursor.fetchall()
            return render_template('catalogue.html', movies=movies)
        else:
            cursor.execute(
                "SELECT * FROM Movies")
            movies = cursor.fetchall()
            return render_template('catalogue.html', movies=movies)


if __name__ == '__main__':
    init_db()
    app.run(debug=True)  # !!! CHANGE BEFORE RELEASING
