import csv
from datetime import datetime
import statistics

# --- Column indices (change here if your input order differs) ---
DATE_COL = 0
MIN_COL  = 1
MAX_COL  = 2


DEGREE_SYMBOL = u"\N{DEGREE SIGN}C"


def format_temperature(temp):
    """Takes a temperature and returns it in string format with the degrees
        and Celcius symbols.

    Args:
        temp: A string representing a temperature.
    



    Returns:
        A string contain the temperature and "degrees Celcius."
    """
    return f"{temp}{DEGREE_SYMBOL}"
temp_string = format_temperature (36) 



def convert_date(iso_string):
    """Converts and ISO formatted date into a human-readable format.

    Args:
        iso_string: An ISO date string.
    Returns:
        A date formatted like: Weekday Date Month Year e.g. Tuesday 06 July 2021
    """
    
    date_object = datetime.fromisoformat(iso_string)
    return date_object.strftime("%A %d %B %Y")

def convert_f_to_c(temp_in_fahrenheit):
    """Converts a temperature from Fahrenheit to Celcius.

    Args:
        temp_in_fahrenheit: float representing a temperature.
    Returns:
        A float representing a temperature in degrees Celcius, rounded to 1 decimal place.
    """
    temp_in_fahrenheit = float(temp_in_fahrenheit)
    temp_celsius = (temp_in_fahrenheit - 32) * 5/9
    return round(temp_celsius, 1)


def calculate_mean(weather_data):
    """Calculates the mean value from a list of numbers.

    Args:
        weather_data: a list of numbers.
    Returns:
        A float representing the mean value.
    """
    if not weather_data:
        return 0
    numbers = [float(x) for x in weather_data]
    return statistics.mean(numbers) #command to calculate mean value of data
#weather_data = [25.3, 13, 33.6] #random weather data to use


def load_data_from_csv(csv_file):
    """Reads a csv file and stores the data in a list.

    Args:
        csv_file: a string representing the file path to a csv file.
    Returns:
        A list of lists, where each sublist is a (non-empty) line in the csv file.
    """
    
    new_list = [] #to store rows from csv
    

    #Open the file safely using 'with' so it closes automatically afterward
    with open(csv_file, mode='r', encoding='utf-8') as file:

    #Use csv.reader to handle commas and quotes properly
        reader = csv.reader(file)

        #skip the header row 
        next(reader)

        #Loop through each row
        for row in reader:
            #ignore empty rows
            if len(row) == 0:
                continue

            # Convert only numeric columns (keep the first as a string)
            # Use float() in case there are decimal numbers
            converted_row = [row[0]] + [float(x) for x in row[1:]]

            new_list.append(converted_row)


            

    #Return the full list of lists
    return new_list



def find_min(weather_data):
    """Calculates the minimum value in a list of numbers.
    
    Args:
        weather_data: A list of numbers.
    Returns:
        The minimum value and it's position in the list. (In case of multiple matches, return the index of the *last* example in the list.)
    """
    if not weather_data:
        return ()
    numbers = [float(x) for x in weather_data]
    minimum = min(numbers)
    position = len(numbers) - 1 - numbers[::-1].index(minimum)

    return minimum, position




def find_max(weather_data):
    """Calculates the maximum value in a list of numbers.

    Args:
        weather_data: A list of numbers.
    Returns:
        The maximum value and it's position in the list. (In case of multiple matches, return the index of the *last* example in the list.)
    """
    if not weather_data:
        return ()
    numbers = [float(x) for x in weather_data]

    maximum = max(numbers)
    position = len(numbers) - 1 - numbers[::-1].index(maximum)

    return maximum, position


def generate_summary(weather_data):
    """Outputs a summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
    #guard clause for empty input
    if not weather_data:
        return "0 Day Overview\n No data provided."
    
    #split columns into separate typed lists

    dates = []
    min_temps = []
    max_temps = []
    
    
    for row in weather_data:
        #unpack with clear intent; cats numbers to float once 
        date_str = row[DATE_COL]
        min_t = convert_f_to_c(float(row[MIN_COL]))
        max_t = convert_f_to_c(float(row[MAX_COL]))
        

        dates.append(date_str)
        min_temps.append(min_t)
        max_temps.append(max_t)
        

    lowest_min, min_idx = find_min(min_temps)
    highest_max, max_idx = find_max(max_temps)

    #Averages (rounded to 1 decimal place)
    avg_min = round(calculate_mean(min_temps), 1)
    avg_max = round(calculate_mean(max_temps), 1)
    

    #Convert the dates of extremes to human-readable form
    min_date_str = convert_date(dates[min_idx]) if min_idx >= 0 else "N/A"
    max_date_str = convert_date(dates[max_idx]) if max_idx >= 0 else "N/A"

    #Build and return the final multi-line summary
    day_count = len(weather_data)
    summary = (
        f"{day_count} Day Overview\n"
        f"  The lowest temperature will be {lowest_min:.1f}°C, and will occur on {min_date_str}.\n"
        f"  The highest temperature will be {highest_max:.1f}°C, and will occur on {max_date_str}.\n"
        f"  The average low this week is {avg_min:.1f}°C.\n"
        f"  The average high this week is {avg_max:.1f}°C.\n"
        
    )
    return summary







def generate_daily_summary(weather_data):
    """Outputs a daily summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
    daily_summary = ""
    for row in weather_data:
        date_str = row[DATE_COL]
        min_t = convert_f_to_c(float(row[MIN_COL]))
        max_t = convert_f_to_c(float(row[MAX_COL]))

        #convert date intp human-readable format
        readable_date = convert_date(date_str)

        #format temp with C
        formatted_min = format_temperature(min_t)
        formatted_max = format_temperature(max_t)

        #daily summary
        daily_summary += (
            f"---- {readable_date} ----\n"
            f"  Minimum Temperature: {formatted_min}\n"
            f"  Maximum Temperature: {formatted_max}\n\n"
        )

    return daily_summary 
    

