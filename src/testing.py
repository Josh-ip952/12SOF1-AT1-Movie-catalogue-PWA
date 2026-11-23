def calculate_year(selected_year):
    years = selected_year.split('-')
    return int(years[0]), int(years[1])

print(calculate_year('1961-1970')[0])
print(calculate_year('1961-1970')[1])