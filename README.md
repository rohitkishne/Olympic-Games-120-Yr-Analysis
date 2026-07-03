# Olympic Games 120 Years Analysis

This project performs Exploratory Data Analysis (EDA) and data visualization on the historical Olympic Games dataset (covering 120 years). The goal is to gain insights into various trends such as country-wise medal tallies, gender participation over the years, physical attributes of athletes in different sports, and the average age of medal winners. 

## Project Structure

- **`Olympic_Games_120yr_Analysis.py`**: The main Python script that loads, cleans, and analyzes the Olympic dataset. It generates various visualizations using `matplotlib` and `seaborn`.
- **`logger_setup.py`**: A configuration script that sets up Python's `logging` module to track the progress of data analysis, data shapes, and summary statistics.
- **`Olympic_Analysis.log`**: The log file where all analysis summaries, data shapes, and EDA outputs are recorded.
- **`Raw Dataset/`**: A directory containing the raw data files:
  - `athlete_events.csv`: The main dataset with records of Olympic athletes and events.
  - `noc_regions.csv`: Additional data mapping National Olympic Committees (NOCs) to their respective regions.
- **`Graph/`**: A directory where all generated plots and visualizations are saved:
  - `India_medal_trend.png`: Trend of India's medal count over the years.
  - `gender_trend.png`: Gender participation trend across different Olympic years.
  - `height_by_sport.png`: Distribution of athletes' heights across select sports.
  - `top_countries_medals.png`: Top 10 countries by all-time total medals.
  - `winner_medal_age_trend.png`: Average age of medal winners over time.

## Key Questions Addressed
1. How is the trend of Medal counts for different countries (e.g., India)?
2. What is the gender participation trend over the Olympic years?
3. Which are the top 10 countries based on overall medal counts?
4. How do height and weight change according to different sports (e.g., Basketball, Gymnastics, Weightlifting, Swimming)?
5. What is the trend of the average age of medal winners over time?

## Technologies Used
- **Python**: Core programming language
- **pandas & numpy**: Data manipulation and numerical operations
- **matplotlib & seaborn**: Creating static and statistical visualizations
- **mplcursors**: Adding interactive tooltips to the plots
- **logging**: Tracking and saving analysis steps and EDA output 

## Visualizations

### Top 10 Countries by Medals
![Top 10 Countries by Medals](Graph/top_countries_medals.png)

### Gender Participation Trend
![Gender Participation Trend](Graph/gender_trend.png)

### Average Age of Medal Winners
![Average Age of Medal Winners](Graph/winner_medal_age_trend.png)

### Distribution of Heights by Sport
![Distribution of Heights by Sport](Graph/height_by_sport.png)

### India's Medal Trend
![India's Medal Trend](Graph/India_medal_trend.png)
