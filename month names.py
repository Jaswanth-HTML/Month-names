import datetime
import calendar

def year_names():
    current_year = datetime.datetime.now().year
    print(f"Year: {current_year}\n")

    print("Months of the Year:")
    for month in range(1, 13):
        print(calendar.month_name[month])

year_names()
