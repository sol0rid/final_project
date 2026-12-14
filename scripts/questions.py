import pandas as pd
import matplotlib.pyplot as plt


def q1_age_summary(m):
    print("Oldest: ", m["Date"].max())
    print("Youngest: ", m["Date"].min())
    print("Avarage_age: ", m["Date"].mean().round())

def q2_top3_and_bottom3_by_age(m):
    print("Top 3 OLDEST mammoths found in this dataset: \n", m.nlargest(3, "Date")[["Genus_Species", "Date", "Geolocation"]])
    print("Top 3 YOUNGEST mammoths found in this dataset: \n", m.nsmallest(3, "Date")[["Genus_Species", "Date", "Geolocation"]])

def q3_dN15_mean_for_selected_species(m):
    woolly = m[m["Genus_Species"] == "Mammuthus primigenius"]
    columbian = m[m["Genus_Species"] == "Mammuthus columbi"]

    print(f"  Woolly mammoth (M. primigenius): {len(woolly)}") #піраховує скільки рядків 
    print(f"  Columbian mammoth (M. columbi):  {len(columbian)}")

    print("Mean isotope values for them: \n" , m[(m["Genus_Species"] == "Mammuthus primigenius") | (m["Genus_Species"] == "Mammuthus columbi")].groupby("Genus_Species")[["δ13C", "δ15N"]].mean().round(2))

def q4_how_many_is_older(m):
    print("How many mammoths are older than 10000 BC: ", round((m["Date"] > 10000).mean() * 100), "- out of ", m["Date"].value_counts().sum())

def q5_corr_age_vs_diet(m):
    print("Correlation between mammoth's age and its diet: ", m["Date"].corr(m["δ15N"]).round(5))  

def q6_corr_geo_vs_diet(m):
    woolly = m[m["Genus_Species"] == "Mammuthus primigenius"]

    print("Correlation between mammoth's geolocation and its diet (δ15N): ", woolly["Latitude"].corr(woolly["δ15N"]).round(5))
    print("Correlation between mammoth's geolocation and its diet (δ13C): ", woolly["Latitude"].corr(woolly["δ13C"]).round(5)) 
    
def q7_last_survivors(m):
    print("Youngest mammoth date per gep: \n", m.groupby("Geolocation")["Date"].min().sort_values())

