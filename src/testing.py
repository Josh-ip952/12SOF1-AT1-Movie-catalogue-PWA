def calculate_year(selected_year, query):  
    try:
        query += ''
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


query = 'SELECT * FROM Movies'
selected_year = '1961-1970'
selected_rating = 'hol'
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

print(query, parameters)