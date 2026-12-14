import os
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)

def plot_age_histogram(m):
    fig, ax = plt.subplots()
    ax.hist(m["Date"], bins=30)
    ax.set_xlabel("Radiocarbon age (years BP)")
    ax.set_ylabel("Number of dates")
    ax.set_title("Distribution of mammoth ages")
    fig.savefig("results/age_histogram.png", dpi=150, bbox_inches="tight")


def plot_youngest_by_region(m):
    young = m.groupby("Geolocation")["Date"].min().sort_values()
    fig, ax = plt.subplots()
    ax.bar(young.index, young.values)
    ax.set_xlabel("Geolocation")
    ax.set_ylabel("Youngest date (years BP)")
    ax.set_title("Where did mammoths survive longest?")
    plt.xticks(rotation=30)
    fig.savefig("results/youngest_by_region.png", dpi=150, bbox_inches="tight")

def plot_age_vs_diet(m):
    fig, ax = plt.subplots() 
    ax.scatter(m["Date"], m["δ15N"])
    ax.set_xlabel("Date (years BC)")      
    ax.set_ylabel("δ15N")
    ax.set_title("Age vs δ15N")
    plt.show()
    fig.savefig("results/age_vs_δ15N.png", dpi=150, bbox_inches="tight")

def plot_latitude_vs_diet(m):
    woolly = m[m["Genus_Species"] == "Mammuthus primigenius"]
    fig, ax = plt.subplots() 
    ax.scatter(woolly["Latitude"], woolly["δ15N"])
    ax.set_xlabel("Latitude")      
    ax.set_ylabel("δ15N")
    ax.set_title("Latitude vs δ15N")
    plt.show()
    fig.savefig("results/geo_vs_δ15N.png", dpi=150, bbox_inches="tight")

    fig, ax = plt.subplots() 
    ax.scatter(woolly["Latitude"], woolly["δ13C"])
    ax.set_xlabel("Latitude")      
    ax.set_ylabel("δ13C")
    ax.set_title("Latitude vs δ13C")
    plt.show()
    fig.savefig("results/geo_vs_δ13C.png", dpi=150, bbox_inches="tight")