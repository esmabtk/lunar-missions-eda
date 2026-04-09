# Lunar Missions EDA: Every Mission to the Moon (1958-2026)

An exploratory data analysis of **140 missions** sent to the Moon from Earth, covering 68 years of space exploration across 8 countries.

## Dataset

| Detail | Value |
|--------|-------|
| Total missions | 140 |
| Date range | 1958 - 2026 |
| Countries | 8 |
| Crewed missions | 10 |
| Source | [Wikipedia: List of missions to the Moon](https://en.wikipedia.org/wiki/List_of_missions_to_the_Moon), [The Planetary Society](https://www.planetary.org/space-missions/every-moon-mission) |
| File | lunar_missions.csv (15 columns, 140 rows) |

---

## EDA Process

### Step 1: Data inspection

Before any analysis, we checked the data quality:

- **Missing values:** 0
- **Duplicates:** 0
- **Data types:** 2 numeric columns (mission_number, year), 13 text columns
- **Date conversion:** launch_date converted from text to datetime, then split into year, month, day, and day_name

### Step 2: Data cleaning

Russia and USSR were merged into a single entity since they represent the same space program. USSR (56) + Russia (1) = USSR (57).

![Missions by country before and after merge](chart_horizontal.png)

---

## Research Questions and Findings

### Q1: How many missions did each country send?

| Country | Missions | Success rate |
|---------|----------|-------------|
| USA | 60 | 68% |
| USSR | 57 | 32% |
| China | 9 | 100% |
| Japan | 7 | 71% |
| India | 3 | 67% |
| Europe | 2 | 100% |
| South Korea | 1 | 100% |
| Israel | 1 | 0% |

**Finding:** The Space Race was remarkably even in volume (USA 60 vs USSR 57), but the USA had a much higher success rate (68% vs 32%). China stands out with a perfect 100% record across 9 missions.

![Success rate per country](chart_success_rate_by_country.png)

---

### Q2: What is the overall success rate?

| Outcome | Count | Percentage |
|---------|-------|-----------|
| Success | 78 | 55.7% |
| Failure | 55 | 39.3% |
| Partial Failure | 7 | 5.0% |

**Finding:** Just over half of all lunar missions succeeded. The high failure rate is driven by the early Space Race era when technology was immature.

![Success vs failure](chart_success_vs_failure.png)

---

### Q3: How has the success rate changed over time?

| Decade | Missions | Success rate |
|--------|----------|-------------|
| 1950s | 13 | 15% |
| 1960s | 63 | 40% |
| 1970s | 23 | 74% |
| 1980s | 0 | no missions |
| 1990s | 7 | 100% |
| 2000s | 8 | 100% |
| 2010s | 9 | 78% |
| 2020s | 17 | 71% |

**Finding:** Success rate improved from 15% in the 1950s to 100% in the 1990s-2000s. The slight drop in the 2010s-2020s is due to new players attempting their first landings.

---

### Q4: What types of missions were most common?

| Mission type | Count | Percentage |
|-------------|-------|-----------|
| Orbiter | 42 | 30.0% |
| Lander | 32 | 22.9% |
| Flyby | 23 | 16.4% |
| Impactor | 14 | 10.0% |
| Sample Return | 13 | 9.3% |
| Crewed Landing | 7 | 5.0% |
| Crewed Orbiter | 3 | 2.1% |
| Rover | 3 | 2.1% |
| Relay Satellite | 2 | 1.4% |

**Finding:** Orbiters were the most common (30%) because they are the safest. Crewed landings represent only 5% of all missions.

![Pie charts](chart_pie_charts.png)

---

### Q5: Which day of the week were missions launched?

**Finding:** Most missions launched on weekdays. Launch operations require full ground crew support, making weekday launches the standard practice.

![Launches by weekday](chart_launches_by_weekday.png)

---

### Q6: What were the biggest gaps between missions?

#### All missions

| Rank | Gap |
|------|-----|
| Max gap | 11.5 years (1978-1990) |
| Gap 1 | 3.6 years |
| Gap 2 | 3.1 years |
| Gap 3 | 3.1 years |
| Gap 4 | 3.0 years |
| Min gap | 1.6 years |

**Finding:** The longest gap between any missions was 11.5 years (1978-1990). Interest shifted to space stations and planetary probes. Japan broke the silence with Hiten in 1990.

![Longest gaps](chart_gaps.png)

#### The two great pauses

| Gap type | Duration |
|----------|----------|
| Between any missions (1978-1990) | 11.5 years |
| Between crewed missions (1972-2026) | 53.5 years |

**Finding:** While unmanned missions resumed after 11.5 years, it took **53.5 years** for humans to return to lunar vicinity. Apollo 17 (December 1972) was the last crewed mission until Artemis II (April 2026). That is nearly two full human generations without a person traveling to the Moon.

![The two great pauses](chart_great_pauses.png)

---

### Q7: What are the key milestones?

| Year | Milestone | Mission | Country |
|------|-----------|---------|---------|
| 1959 | First to reach Moon | Luna 2 | USSR |
| 1959 | First flyby | Luna 3 | USSR |
| 1966 | First orbit | Luna 10 | USSR |
| 1966 | First soft landing | Luna 9 | USSR |
| 1968 | First crewed orbit | Apollo 8 | USA |
| 1969 | First crewed landing | Apollo 11 | USA |
| 1970 | First rover | Luna 17 | USSR |
| 1970 | First sample return | Luna 16 | USSR |
| 2019 | First far side landing | Chang'e 4 | China |
| 2023 | First Indian landing | Chandrayaan-3 | India |
| 2024 | First Japanese landing | SLIM | Japan |
| 2024 | First private landing | IM-1 | USA |
| 2024 | First far side sample return | Chang'e 6 | China |
| 2026 | Crewed flyby after 53 years | Artemis II | USA |

**Finding:** The USSR dominated early milestones (6 out of 8 firsts). In the modern era, China leads with far-side firsts. 2024 was remarkable with three countries achieving lunar firsts.

![Milestones timeline](chart_milestones.png)

---

### Q8: When did each country explore the Moon?

**Finding:** USA and USSR started in 1958 and dominated until the mid-1970s. After a 14-year gap, Japan restarted exploration in 1990. China entered in 2007 and is the most consistent modern player. The 2020s have the most diverse participation ever.

![Country timelines](chart_country_timelines.png)

---

### Q9: Were crewed missions more successful?

| Type | Total | Success | Success rate |
|------|-------|---------|-------------|
| Crewed | 10 | 9 | 90.0% |
| Uncrewed | 130 | 69 | 53.1% |

**Finding:** Crewed missions had 90% success vs 53% for uncrewed. By the time humans fly, the technology is already proven by many test flights. The only crewed failure was Apollo 13, and even that crew returned safely.

![Crewed vs uncrewed](chart_crewed_vs_uncrewed.png)

---

### Q10: Which years had the most activity?

**Finding:** Peak years were in the mid-1960s with 10+ missions per year. Modern years average 3-5 missions.

![Busiest years](chart_busiest_years.png)

---

### Q11: Which years had the most failures?

**Finding:** The worst years for failures coincided with the early Space Race, when both superpowers were pushing untested technology at a rapid pace.

![Worst years](chart_worst_years.png)

---

## Key Conclusions

1. **The 1960s were the golden age** — 63 out of 140 missions (45%) in one decade, driven by the Space Race
2. **Success rate improved dramatically** — from 15% (1950s) to nearly 100% (1990s-2000s)
3. **The 14-year lunar gap (1976-1990)** — no missions to the Moon for over a decade
4. **The 53-year crewed gap (1972-2026)** — no humans traveled to the Moon between Apollo 17 and Artemis II
5. **China is the new lunar power** — 9 missions, 100% success rate, first far-side landing and sample return
6. **Commercial era has begun** — private companies attempting landings since 2022 with mixed results
7. **Humans returned in 2026** — Artemis II ended the longest gap in crewed space exploration history
8. **Space Race was even in volume** — USA (60) vs USSR (57), but USA had double the success rate

---

## Tools Used

- **Python 3** with pandas and matplotlib
- **Cursor** as the code editor

## Charts

| File | Description |
|------|-------------|
| chart_horizontal.png | Missions by country (horizontal bars) |
| chart_vertical.png | Missions by country (vertical bars) |
| chart_launches_by_weekday.png | Launches by day of week |
| chart_success_vs_failure.png | Mission outcomes |
| chart_success_rate_by_country.png | Success rate per country |
| chart_pie_charts.png | Proportional analysis (4 pie charts) |
| chart_milestones.png | Key milestones timeline |
| chart_gaps.png | Top 10 longest gaps between missions |
| chart_great_pauses.png | 11.5 year gap vs 53.5 year crewed gap |
| chart_busiest_years.png | Top 10 busiest years |
| chart_worst_years.png | Years with most failures |
| chart_country_timelines.png | Country exploration timelines |
| chart_crewed_vs_uncrewed.png | Crewed vs uncrewed comparison |

## Files

| File | Description |
|------|-------------|
| eda.py | Full analysis script |
| lunar_missions.csv | Original dataset (140 missions, 15 columns) |
| lunar_missions_clean.csv | Cleaned dataset with date columns added |
| README.md | This report |

## Author

Yuri Sidorov | [GitHub](https://github.com/newstler)

*Dataset: 140 missions, 1958-2026. Sources: Wikipedia, The Planetary Society.*
