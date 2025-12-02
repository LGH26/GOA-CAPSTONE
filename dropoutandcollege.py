import matplotlib.pyplot as plt
# YEARS 1983 to 2002 for time are estimated
x_years = [1983, 1984, 1985, 1986, 1987, 1988, 1989, 
           1990, 1991, 1992, 1993, 1994, 1995, 1996, 
           1997, 1998, 1999, 2000, 2001, 2002, 2003, 
           2004, 2005, 2006, 2007, 2008, 2009, 2010, 
           2011, 2012, 2013, 2014, 2015, 2016, 2017, 
           2018, 2019, 2020, 2021, 2022]

y_drop = [13.7, 13.1, 12.6, 12.2, 12.6, 12.9, 12.6, 
          12.1, 12.5, 11, 11, 11.4, 12, 11.1, 11, 
          11.8, 11.2, 10.9, 10.7, 10.5, 9.6, 10.3, 
          9.4, 9.3, 8.8, 8, 8.1, 7.4, 7.1, 6.6, 6.8, 
          6.5, 5.9, 6.1, 5.8, 5.7, 5.2, 5.3, 5.1, 5]

y_college = [52.7, 55.2, 57.7, 53.8, 56.8, 58.9, 
             59.6, 60.1, 62.5, 61.9, 62.6, 61.9, 
             61.9, 65, 67, 65.6, 62.9, 63.3, 61.8, 
             65.2, 63.9, 66.7, 68.6, 66, 67.2, 68.6, 
             70.1, 68.1, 68.2, 66.2, 65.9, 68.4, 69.2, 
             69.8, 66.7, 69.1, 66.2, 62.7, 61.8, 62]
plt.figure(figsize=(12, 6))
plt.plot(x_years, y_drop, label='Dropout (%)', color='red', linestyle='--')
plt.plot(x_years, y_college, label='College Enrollment (%)', color='green', linestyle='-.')

plt.xlabel('Year')
plt.ylabel('% Value')
plt.title('Percentage of College Enrollment\nand Percentage of High School Dropouts from 1983 to 2022')
plt.grid(True)
plt.legend()
plt.xticks(x_years, rotation=45)
yticks = [5, 10, 15, 20, 25, 
          30, 35, 40, 45, 50, 55, 
          60, 65, 70]
plt.yticks(yticks, rotation=45)
plt.tight_layout()
plt.show()