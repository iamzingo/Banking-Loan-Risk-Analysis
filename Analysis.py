import pandas as pd
df = pd.read_csv("loan_applicants.csv")

print(df.isnull().sum()) #Check for missing values in each column 
#If value missing we have 2 ops:
# 1. Drop the rows with missing values (if the number of missing values is small)
# 2. Use median to fill the missing values

print("Duplicates found:",df.duplicated().sum()) #Check for duplicate rows (for us it's 0 duplicate value)
df['application_date'] = pd.to_datetime(df['application_date'])#Converted Date column from str to datetime format

#Classification
def classify_applicant(row):
    credit = row['credit_score']
    income = row['income']

    if credit >= 750 and income >= 60000:
        return "Low Risk"
    elif credit >= 650 and income >= 30000:
        return "Medium Risk"
    elif credit >= 550 and income >= 15000:
        return "High Risk"
    else:
        return "Ineligible"
    
#Apply function to the DataFrame
df['risk_category'] = df.apply(classify_applicant, axis=1)
print(df['risk_category'].value_counts())
print(df[['applicant_name','credit_score','income','risk_category']].head(10))

#Loan eligibility flag
def eligible(row):
    if row['risk_category'] == "Ineligible":
        return "No"
    else:
        return "Yes"
df['loan_eligible'] = df.apply(eligible, axis=1)
print(df['loan_eligible'].value_counts())

#pip install mysql-connector-python sqlalchemy pymysql (in cmd)
#after creating db and table in MySQL, we can use below code to insert data into MySQL database

from sqlalchemy import create_engine
from urllib.parse import quote_plus
user = "root"
password = quote_plus("Iamzingo@280903") #quote_plus encode @ symbol safely
host = "localhost"
db = "banking_db"

engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}/{db}",
                       connect_args={"connect_timeout":10})

df.to_sql(
    name = "loan_applicants",
    con=engine,
    if_exists="append", 
    index = False
)
print("Data loaded to MySQL successfully!")
