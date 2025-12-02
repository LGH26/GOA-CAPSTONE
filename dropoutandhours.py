import matplotlib.pyplot as plt
# YEARS 1983 to 2002 for time are estimated
x_years = [1983, 1984, 1985, 1986, 1987, 1988, 1989, 
           1990, 1991, 1992, 1993, 1994, 1995, 1996, 
           1997, 1998, 1999, 2000, 2001, 2002, 2003, 
           2004, 2005, 2006, 2007, 2008, 2009, 2010, 
           2011, 2012, 2013, 2014, 2015, 2016, 2017, 
           2018, 2019, 2020, 2021, 2022]

y_time = [13.7, 13.5, 13.3, 13.1, 12.9, 12.7, 12.5, 
          12.3, 12.1, 11.9, 11.7, 11.5, 11.3, 11.1, 
          10.9, 10.7, 10.6, 10.5, 10.5, 10.5, 8.8, 
          8.5, 8.2, 7.9, 6.8, 6.4, 6.5, 6.2, 6.1, 
          6.6, 6.5, 3.5, 6.8, 7.5, 7.5, 13.5, 13.5, 
          13.5, 13.5, 13.5]

y_drop = [13.7, 13.1, 12.6, 12.2, 12.6, 12.9, 12.6, 
          12.1, 12.5, 11, 11, 11.4, 12, 11.1, 11, 
          11.8, 11.2, 10.9, 10.7, 10.5, 9.6, 10.3, 
          9.4, 9.3, 8.8, 8, 8.1, 7.4, 7.1, 6.6, 6.8, 
          6.5, 5.9, 6.1, 5.8, 5.7, 5.2, 5.3, 5.1, 5]

x_estimated = x_years[:20]
y_estimated = y_time[:20]

x_actual = x_years[19:]
y_actual = y_time[19:]
plt.figure(figsize=(12, 6))
plt.plot(x_estimated, y_estimated, label='Estimated Hours', color='blue', linestyle=(5, (10, 3)))
plt.plot(x_actual, y_actual, label='Known Hours', color='blue', linestyle='-')
plt.plot(x_years, y_drop, label='Dropout (%)', color='red', linestyle='--')

plt.xlabel('Year')
plt.ylabel('Value')
plt.title('Hours High School Students Spend Weekly on Homework \nand Percentage of High School Dropouts from 1983 to 2022')
plt.grid(True)
plt.legend()
plt.xticks(x_years, rotation=45)
yticks = [0, 1, 2, 3, 4, 5, 
          6, 7, 8, 9, 10, 
          11, 12, 13, 14]
plt.yticks(yticks, rotation=45)
plt.tight_layout()
plt.show()