"""
Program Name: Lab16_joewidd-1.py
Author: Joe Widdifield
Purpose: Read Ohio's monthly unemployment rate (1976 - 2022) from the
         OHUR.csv file, convert the date strings into datetime objects,
         and plot the data as a time-series line chart with matplotlib.
         The finished plot is saved to ohio_unemployment.png.
Starter Code: None. Data file OHUR.csv was provided by the instructor and
              originally comes from FRED Economic Data
              (https://fred.stlouisfed.org/series/OHUR).
Date: 12/04/2026
"""

import csv
from datetime import datetime

import matplotlib.pyplot as plt

FILENAME = 'OHUR.csv'
OUTPUT_FILE = 'ohio_unemployment.png'


def read_unemployment_data(filename):
    """Read the CSV file and return lists of dates and unemployment rates."""
    dates = []
    rates = []

    with open(filename, newline='') as file:
        reader = csv.reader(file)
        header_row = next(reader)

        # Find the column positions by name using enumerate().
        for index, column_header in enumerate(header_row):
            if column_header == 'DATE':
                date_index = index
            elif column_header == 'OHUR':
                rate_index = index

        for row in reader:
            try:
                current_date = datetime.strptime(row[date_index], '%Y-%m-%d')
                rate = float(row[rate_index])
            except (ValueError, IndexError):
                # Skip any row with a missing or badly formatted value.
                continue
            dates.append(current_date)
            rates.append(rate)

    return dates, rates


def plot_unemployment(dates, rates, output_file):
    """Draw a time-series line plot of the data and save it as an image."""
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(dates, rates, color='tab:blue', linewidth=1.5)

    title = (f"Ohio Unemployment (by Month): "
             f"{dates[0].year} - {dates[-1].year}")
    ax.set_title(title, fontsize=16)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Unemp Rate', fontsize=12)
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()

    fig.savefig(output_file, bbox_inches='tight')
    plt.close(fig)


def main():
    """Read the unemployment data, then plot it and save the image."""
    dates, rates = read_unemployment_data(FILENAME)
    plot_unemployment(dates, rates, OUTPUT_FILE)


if __name__ == '__main__':
    main()
