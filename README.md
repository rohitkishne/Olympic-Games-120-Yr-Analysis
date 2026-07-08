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

---

## 📊 Business Insights

### 1. Dataset Scale & Historical Coverage
- The dataset contains **271,116 athlete records** across **15 columns**, spanning **120 years** of Olympic history from **1896 to 2016**.
- A total of **66 unique sports** are represented, reflecting the growing diversity of Olympic competition over time.
- Out of 271,116 entries, only **39,783 medals** were awarded — meaning roughly **85% of athletes participated without winning a medal**, underscoring the extreme competitive nature of the Games.

### 2. Medal Distribution Across the Games
- **Gold medals: 13,372 | Silver medals: 13,116 | Bronze medals: 13,295** — an almost uniform distribution confirming consistent event structuring across editions.
- After removing **1,385 duplicate records**, the cleaned dataset retained **269,731 rows**, ensuring reliable analysis outcomes.

### 3. India's Olympic Performance
- India made its Olympic medal debut in **1900** with just **2 medals**, then surged significantly during the **Hockey Golden Era (1928–1952)**, peaking at **20 medals in 1948**.
- From the **1980s onward, India's medal count collapsed sharply** — dropping to as low as **1 medal in 1996, 2000, and 2004** — signaling the end of Hockey dominance and a lack of diversified sporting success.
- A **gradual recovery** is visible post-2004: **3 medals in 2008**, **6 in 2012**, and **2 in 2016**, suggesting emerging individual-sport champions (e.g., shooting, wrestling, boxing), but overall performance remains modest on the global stage.

### 4. Gender Participation Trend
- The Olympic movement has seen a **dramatic rise in female athlete participation** over the decades.
- Early Olympics (pre-1950) were heavily male-dominated, but the gender gap has narrowed consistently — reflecting global policy shifts and IOC mandates pushing for greater gender equity in sports.
- By the 2012–2016 editions, female participation levels were approaching near-parity with male participation in several disciplines.

### 5. Top 10 Countries by Total Medals
- The **USA, Soviet Union (URS), and Germany (GER)** historically dominate the all-time medal tally, commanding a disproportionate share of total medals.
- These nations benefit from long-standing sports infrastructure, early Olympic participation since the 1896 Games, and sustained government investment in elite athlete development.
- The concentration of medals among a small group of nations highlights a significant **geopolitical and economic disparity** in global sporting performance.

### 6. Athlete Physique by Sport
- Analysis of **Basketball, Gymnastics, Weightlifting, and Swimming** reveals clear sport-specific physical profiles:
  - **Basketball** athletes are significantly taller — median height well above 190 cm.
  - **Gymnastics** athletes are the shortest and lightest — physical build optimized for agility and flexibility.
  - **Weightlifting** athletes exhibit a broader weight distribution with moderate height.
  - **Swimming** athletes show a tall, lean physique — consistent with aerodynamic advantage in water.
- These findings validate that **physical selection pressures are sport-specific**, with elite athletes' bodies naturally aligning to the biomechanical demands of their discipline.

### 7. Average Age of Medal Winners Over Time
- The average age of medal winners has hovered around **25–26 years** (mean age across the entire dataset: ~25.6 years), reflecting peak physical performance windows.
- Historical trends show slight fluctuations tied to the introduction of new sports and events over different eras — some technical or precision-based sports (e.g., shooting, equestrian) tend to skew average winner age higher.
- The minimum recorded age is **10 years** and maximum is **97 years**, indicating the incredible breadth of human athletic achievement captured in this dataset.

---

## ✅ Conclusion

This 120-year Olympic Games analysis reveals the remarkable evolution of one of the world's most prestigious sporting events. The dataset of **271,116 athlete records** across **66 sports** captures a century of global competition, geopolitical rivalries, and social transformation.

**India's trajectory** tells a cautionary tale — a dominant Hockey powerhouse from the 1920s–1970s that saw a dramatic collapse after 1980, with only a slow and partial recovery in recent decades. The data underscores the urgent need for India to develop a broader, multi-sport athlete pipeline rather than relying on a single discipline.

**Gender participation trends** showcase one of the most progressive transformations in sport — from an almost entirely male-exclusive event in 1896 to near-equal male and female participation by 2016, reflecting global social change and proactive IOC policy.

**Medal dominance** remains concentrated among a handful of economically powerful nations — particularly the USA — indicating that sporting success at the Olympic level is deeply tied to national investment in sports infrastructure, science, and athlete development programs.

**Physiological analysis** across sports confirms that elite athletic performance is not one-size-fits-all. Sport-specific body composition requirements are evident and measurable, providing a scientific basis for talent identification and athlete training optimization programs.

Overall, this EDA provides a strong analytical foundation for sports federations, policymakers, and analysts seeking to understand Olympic trends, national performance patterns, and the evolving nature of global athletic competition.
