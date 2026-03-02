import requests
import pandas as pd
base_URL = r"https://us-central1-dlthub-analytics.cloudfunctions.net/data_engineering_zoomcamp_api"
page = 1
per_page = 1000
all_entries = list()
while True:
    response = requests.get(base_URL, params = {"page": page, "per_page":per_page})
    entries = response.json()
    if entries:
        print('reading page', page)
        all_entries.extend(entries)
        page += 1
    else:
        break
df = pd.DataFrame(all_entries)
print("Question 1: What is the start date and end date of the dataset?")
start_date = df['Trip_Pickup_DateTime'].min()
end_date = df['Trip_Dropoff_DateTime'].max()
print(start_date, 'to', end_date)
print('')
print("Question 2: What proportion of trips are paid with credit card?")
nb_credit = (df['Payment_Type']=='Credit').sum()
print(f"{nb_credit*100/len(df)}%")
print('')
print("Question 3: What is the total amount of money generated in tips?")
print(df['Tip_Amt'].sum())