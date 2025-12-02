import matplotlib.pyplot as plt

x_years = [
    1983, 1984, 1985, 1986, 1987, 1988, 1989, 
    1990, 1991, 1992, 1993, 1994, 1995, 1996, 
    1997, 1998, 1999, 2000, 2001, 2002, 2003, 
    2004, 2005, 2006, 2007, 2008, 2009, 2010, 
    2011, 2012, 2013, 2014, 2015, 2016, 2017, 
    2018, 2019, 2020, 2021, 2022
]

y_sat_math = [
    494, 497, 500, 500, 501, 501, 502, 
    501, 500, 501, 503, 504, 506, 508, 
    511, 512, 511, 514, 514, 516, 519, 
    518, 520, 518, 514, 514, 514, 515, 
    514, 514, 514, 513, 511, 508, 527, 
    531, 528, 523, 528, 521
]
y_sat_read = [
    503, 504, 509, 509, 507, 505, 504, 
    500, 499, 500, 500, 499, 504, 505, 
    505, 505, 505, 505, 506, 504, 507, 
    508, 508, 503, 501, 500, 499, 500, 
    497, 496, 496, 497, 495, 494, 533, 
    536, 531, 528, 533, 529
]

y_time = [
    13.7, 13.5, 13.3, 13.1, 12.9, 12.7, 12.5, 
    12.3, 12.1, 11.9, 11.7, 11.5, 11.3, 11.1, 
    10.9, 10.7, 10.6, 10.5, 10.5, 10.5, 8.8, 
    8.5, 8.2, 7.9, 6.8, 6.4, 6.5, 6.2, 6.1, 
    6.6, 6.5, 3.5, 6.8, 7.5, 7.5, 13.5, 13.5, 
    13.5, 13.5, 13.5
]
y_drop = [
    13.7, 13.1, 12.6, 12.2, 12.6, 12.9, 12.6, 
    12.1, 12.5, 11, 11, 11.4, 12, 11.1, 11, 
    11.8, 11.2, 10.9, 10.7, 10.5, 9.6, 10.3, 
    9.4, 9.3, 8.8, 8, 8.1, 7.4, 7.1, 6.6, 6.8, 
    6.5, 5.9, 6.1, 5.8, 5.7, 5.2, 5.3, 5.1, 5
]
y_college = [
    52.7, 55.2, 57.7, 53.8, 56.8, 58.9, 
    59.6, 60.1, 62.5, 61.9, 62.6, 61.9, 
    61.9, 65, 67, 65.6, 62.9, 63.3, 61.8, 
    65.2, 63.9, 66.7, 68.6, 66, 67.2, 68.6, 
    70.1, 68.1, 68.2, 66.2, 65.9, 68.4, 69.2, 
    69.8, 66.7, 69.1, 66.2, 62.7, 61.8, 62
]

x_estimated = x_years[:20]
y_estimated = y_time[:20]
x_actual = x_years[19:]
y_actual = y_time[19:]
fig, axs = plt.subplots(3, 1, figsize=(14, 18), constrained_layout=True)
axs[0].plot(x_estimated, y_estimated, label='Estimated Hours', color='blue', linestyle=(5, (10, 3)))
axs[0].plot(x_actual, y_actual, label='Known Hours', color='blue', linestyle='-')
axs[0].plot(x_years, y_drop, label='Dropout (%)', color='red', linestyle='--')

axs[0].set_xlabel('Year')
axs[0].set_ylabel('Value')
axs[0].set_title('Hours High School Students Spend Weekly on Homework \nand Percentage of High School Dropouts from 1983 to 2022')
axs[0].grid(True)
axs[0].legend()
axs[0].set_xticks(x_years[::2])
axs[0].tick_params(axis='x', rotation=45)
yticks = [0, 1, 2, 3, 4, 5, 
          6, 7, 8, 9, 10, 
          11, 12, 13, 14]
axs[0].set_yticks(yticks)
axs[0].tick_params(axis='y', rotation=0)

axs[1].plot(x_years, y_drop, label='Dropout (%)', color='red', linestyle='--')
axs[1].plot(x_years, y_college, label='College Enrollment (%)', color='green', linestyle='-.')
axs[1].set_xlabel('Year')
axs[1].set_ylabel('% Value')
axs[1].set_title('Percentage of College Enrollment\nand Percentage of High School Dropouts from 1983 to 2022')
axs[1].grid(True)
axs[1].legend()
axs[1].set_xticks(x_years[::2])
axs[1].tick_params(axis='x', rotation=0)
yticks = [5, 10, 15, 20, 25, 
          30, 35, 40, 45, 50, 55, 
          60, 65, 70]
axs[1].set_yticks(yticks)
axs[1].tick_params(axis='y', rotation=0)

axs[2].plot(x_years, y_sat_math, label='SAT Math Scores', color='red', linestyle='--')
axs[2].plot(x_years, y_sat_read, label='SAT Reading Scores', color='blue', linestyle=(5, (10, 3)))
axs[2].set_xlabel('Year')
axs[2].set_ylabel('SAT Score')
axs[2].set_title('Average SAT Scores in Reading and Math from 1983 to 2022')
axs[2].grid(True)
axs[2].legend()
axs[2].set_xticks(x_years)
axs[2].tick_params(axis='x', rotation=45)

plt.subplots_adjust(hspace=0.5, wspace=0.3)
plt.show()