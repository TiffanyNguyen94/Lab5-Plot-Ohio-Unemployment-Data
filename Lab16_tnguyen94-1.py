"""
Program: Lab 16, Ohio Unemployment Data Plot
Author: Tiffany Nguyen
Purpose: A program that reads the OHRU.csv file, which contains Ohio's unemployment rate since 1976
Date: December 5, 2026
"""

import matplotlib.pyplot as plt
import csv
from datetime import datetime

filename = 'OHUR.csv'

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    for index, column_header in enumerate(header_row):
        print(index, column_header)

    dates = []
    rates = []

    for row in reader:
        try:
            current_date = datetime.strptime(row[0], '%Y-%m-%d')
            rate = float(row[1])
        except (ValueError, IndexError):
            continue
        else:
            dates.append(current_date)
            rates.append(rate)


plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, rates, color='blue')

ax.set_title("Ohio Unemployment (by Month): 1976 - 2022",
             fontsize=18)
ax.set_xlabel("Date", fontsize=12)
ax.set_ylabel("Unemp Rate", fontsize=12)
ax.tick_params(labelsize=12)

fig.savefig('ohio_unemployment.png', dpi=300,
            bbox_inches='tight')
plt.show()


    