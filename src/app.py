import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

DATABASE = './src/database/movies.db'


# Show the initial page
def init_db():
    with open('./src/sql/setup.sql', 'r') as sql_file:
        sql_script = sql_file.read()

    with sqlite3.connect('./src/database/movies.db') as connection:
        cursor = connection.cursor()
        cursor.executescript(sql_script)



@app.route('/')
def main():
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM Movies")
        movies = cursor.fetchall()

    return render_template('catalogue.html', movies=movies)

# Handle dropdown menu requests from html


@app.route('/', methods=['GET', 'POST'])
def catalogue():
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()

        if request.method == 'POST':
            
            # Calculate the start year and end year based on request from dropdown menu
            def calculate_year(selected_year):  
                global query          
                try:
                    query += f' WHERE Year BETWEEN {year_start} AND {year_end}'
                    years = selected_year.split('-')
                    return int(years[0]), int(years[1])
                except ValueError:
                    query += f' WHERE Year IS NOT NULL'

            def calculate_rating_order(selected_rating):
                
                if selected_rating == 'Best_to_worst':
                    return 'DESC'
                elif selected_rating == 'Worst_to_best':
                    return 'ASC'
                else:
                    return 'DESC' # Best to worst by default

#query = f"SELECT * FROM Movies WHERE Year BETWEEN {year_start} AND {year_end} ORDER BY Rating {rating_order};"
            query = 'SELECT * FROM Movies'
            selected_year = request.form.get('year')
            selected_rating = request.form.get('rating')

            # Calculate the range for SQL
            year_start = calculate_year(selected_year)[0]
            year_end = calculate_year(selected_year)[1]
            rating_order = calculate_rating_order(selected_rating)

            query += f" ORDER BY Rating {rating_order}"
            print(query)
              
            cursor.execute(query)
            movies = cursor.fetchall()
            return render_template('catalogue.html', movies=movies)
        else:
            cursor.execute(
                "SELECT * FROM Movies")
            movies = cursor.fetchall()
            return render_template('catalogue.html', movies=movies)


if __name__ == '__main__':
    app.run(debug=True)  # !!! CHANGE BEFORE RELEASING
