import requests
import openpyxl
import pandas as pd

def fetch_data():
    
    response = requests.get("https://api.figshare.com/v2/articles/27826200")
    response.raise_for_status()

    for f in response.json()["files"]:
        if f["name"].endswith(".xlsx"):
            file = requests.get(f["download_url"])
            with open("data/megafauna.xlsx", "wb") as out:
                out.write(file.content)

    df = pd.read_excel("data/megafauna.xlsx", sheet_name="MEGA14C_raw")
    df.to_csv("data/mega13c.csv", sep=";", decimal=",", index=False)            #to csv because i decided that it would be easier to work with
    print("Data saved to data/mega13c.csv")


fetch_data()