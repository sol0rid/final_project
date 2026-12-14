import os
import pandas as pd

def load_data(path="data/mega13c.csv"):
    """Read the raw MEGA14C dataset and return only reliable mammoth dates."""
    if not os.path.exists(path):
        print(f"Data file not found: {path}")
        print("Download the data first")                                        #friendly remiander
        exit()

    df = pd.read_csv("data/mega13c.csv", sep=";", decimal=",")

    m = df[df["Genus"] == "Mammuthus"]                                              #Separated only mammoths data
    m = m[["Genus_Species", "δ13C", "δ15N", "Date", "Geolocation", "Latitude"] ]    #selected columns for further analysis

    m["δ13C"] = m["δ13C"].str.replace(",", ".").astype(float)           #Values were written as text 
    m["δ15N"] = m["δ15N"].str.replace(",", ".").astype(float)

    m.to_csv("data/mammoths.csv", index=False)                          #created a smaller file for convinience
    return m
     
