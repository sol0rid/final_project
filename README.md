# Oral exam date: December 18
 
# Final Project
Final project for the Programming Basics course (KSE 2026).
 
The project looks at Ice Age mammoths: how old the dated mammoth remains are, where they were found, where mammoths survived the longest, etc.

I was especially curious about isotops dC13 and dN15 content in their bones, because from what I know, it can tell a lot about where a particular animal lived, what was its diet, where was its place in food chain and many more cool information.
 
## How to run the project
 
```bash
git clone <link to this repository>
cd final_project
python -m venv .venv
source .venv/Scripts/activate        # Git Bash on Windows
pip install -r requirements.txt
python scripts/main.py
```

## About data
The data comes from MEGA14C, a published database of radiocarbon dates
from Ice Age mammal bones in Eurasia and North America
(Herrando-Pérez et al., *Scientific Data*, 2026,
https://doi.org/10.1038/s41597-026-06562-3).

One row is one radiocarbon date of one bone or tooth sample.

For this project I kept only mammoths. 

Also I kept only the columns that would need for data analysis. Here is a list of them and what each of them means:

Genus_Species           = Just species name,
Date                    = Radiocarbon age in years BP,
δ13C                    =  Carbon stable isotope ratio in bone collagen. Shows what kind of plants were at the base of the animal's 
                        diet and what its habitat was like. 
δ15N                    = Nitrogen stable isotope ratio in bone collagen. Grows with each step up the food chain, so it shows 
                        the animal's trophic level. It is also higher in dry environments.
Geolocation             = Broad area where the bone was found

## Answers to the questions
 
### Question 1. What are the oldest, the youngest and the mean age of the mammoths?
 
| Statistic | Age (years BP) |
|---|---|
| Oldest | 62,600 |
| Youngest | 3,770 |
| Mean | 27,174 |
| Median | 25,060 |
 
Dates older than ~50,000 BP are at the limit of the radiocarbon method, so the oldest values
mean "older than the method can measure precisely", not an exact age.
 
### Question 2. Which are the 3 oldest and the 3 youngest mammoths?
 
| | Species | Age (years BP) | Region |
|---|---|---|---|
| Oldest 1 | *M. primigenius* | 62,600 | Chaunsky, Chukotka |
| Oldest 2 | *M. primigenius* | 61,600 | Bilibinsky, Chukotka |
| Oldest 3 | *M. primigenius* | 60,400 | Anadyrsky, Chukotka |
| Youngest 1 | *M. primigenius* | 3,770 | Chukotka (Wrangel Island) |
| Youngest 2 | *M. primigenius* | 3,803 | Chukotka (Wrangel Island) |
| Youngest 3 | *M. primigenius* | 3,860 | Chukotka (Wrangel Island) |
 
All six are woolly mammoths from Chukotka. The youngest ones come from Wrangel Island in the Arctic Ocean.
 
### Question 3. How many dates are there for the woolly and the Columbian mammoth, and what are their mean δ13C and δ15N?
 
| Species | Number of dates | Mean δ13C (n) | Mean δ15N (n) |
|---|---|---|---|
| Woolly mammoth (*M. primigenius*) | 615 | −20.75 (418) | 8.03 (130) |
| Columbian mammoth (*M. columbi*) | 63 | −18.86 (21) | 11.48 (12) |
 
(n) = how many mammoths have this isotope value.
 
The Columbian mammoth has a higher δ13C. It lived further south in North America, in a warmer climate,
where grasses with a different photosynthesis type (C4 grasses) were more common.
Its δ15N is also higher, but it is based on only 12 samples.
 
### Question 4. How many mammoth dates are younger than 10,000 BP?
 
**87 dates (11.2% of all mammoth dates)** are younger than 10,000 BP, which is after the end of the last Ice Age.
Almost all of them come from two islands: Wrangel Island (Chukotka) and St. Paul Island (Alaska).
 
### Question 5. Are the age and δ15N related?
 
The correlation between age and δ15N is **−0.06** (164 mammoths with δ15N).
This is very close to 0, so there is **no relationship**: the trophic level of mammoths' diet
did not change noticeably over time.
 
### My research question 1. Does geolocation affect the isotope values of woolly mammoths?
 
I used only woolly mammoths, so that the difference between species does not mix with the difference between regions.
 
| Geolocation | Mean δ13C (n) | Mean δ15N (n) | Std of δ15N |
|---|---|---|---|
| E_Beringia | −20.80 (76) | 6.91 (39) | 1.16 |
| Europe | −19.98 (136) | 8.26 (54) | 1.44 |
| Russia/Siberia | −20.77 (64) | 9.07 (29) | 1.74 |
| W_Beringia | −21.57 (127) | 8.74 (6) | 0.84 |
 
(Regions with fewer than 5 δ15N values are not shown in the table.)
 
The clearest difference is in δ15N: mammoths from E_Beringia (Alaska and Yukon) have about **2‰ lower δ15N**
than mammoths from Russia/Siberia, and the spread inside each region is smaller than this difference
(1.2–1.7‰). This **suggests** that geolocation is related to δ15N, but I did not check it with a statistical test,
and some regions have few samples.
 
I also used latitude as a number: the correlation of latitude with δ13C is **−0.27** and with δ15N is **−0.11**,
so both relationships are weak.
 
### My research question 2. Where did mammoths survive the longest?
 
Youngest mammoth date in each broad area:
 
| Geolocation | Youngest date (years BP) |
|---|---|
| W_Beringia (Wrangel Island) | 3,770 |
| E_Beringia (St. Paul Island) | 4,750 |
| USA | 9,060 |
| Russia/Siberia | 10,085 |
| Europe | 11,352 |
| Canada | 17,696 |
| Arabia/Asia | 33,120 |
 
On the mainland, mammoths disappeared around 10,000–11,000 years BP, but on isolated islands
they survived for thousands of years longer: on St. Paul Island until ~4,750 BP and on Wrangel Island until ~3,770 BP.
 
## Plots
 
| Plot | File |
|---|---|
| Histogram of mammoth ages | `results/age_histogram.png` |
| Bar chart of the youngest date per region | `results/youngest_by_region.png` |
| Scatter plot of age vs δ15N | `results/age_vs_δ15N.png` |
| Scatter plot of latitude vs δ13C | `results/geo_vs_δ13C.png` |
| Scatter plot of latitude vs δ15N | `results/geo_vs_δ15N.png` |
 
## Conclusions

- The dataset covers mammoths from more than 60,000 to about 3,800 years BP.
- Woolly mammoths are by far the best studied species (615 of 777 dates).
- The Columbian mammoth had a different isotope signal (higher δ13C), which fits its warmer, more southern habitat.
- Mammoth δ15N did not change with time, but it differs between regions (lower in Alaska and Yukon).
- Mammoths disappeared from the mainland at the end of the last Ice Age, but survived on Wrangel and St. Paul islands for thousands of years longer.

## Problems

- Isotope columns were read as text. In other animals these columns contain text such as `NA`, `?` or `mtDNA`, 
so pandas read the whole column as text. After keeping only mammoths, I replaced the decimal comma with a dot and converted the values to numbers.