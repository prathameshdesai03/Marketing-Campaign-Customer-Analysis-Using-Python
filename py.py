import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from statsmodels.stats.multicomp import pairwise_tukeyhsd

sns.set_theme(style="whitegrid")

# Load dataset
df = pd.read_csv("D:/marketing_campaign.csv")

# Impute missing Income values with column mean (24 missing rows)
df["Income"] = df["Income"].fillna(df["Income"].mean())

# Parse enrollment dates and optimize categorical/boolean dtypes
df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"], format="%d-%m-%Y")
df["Education"] = df["Education"].astype("category")
df["Marital_Status"] = df["Marital_Status"].astype("category")

bool_cols = [
    "AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3",
    "AcceptedCmp4", "AcceptedCmp5", "Complain"
]
for col in bool_cols:
    df[col] = df[col].astype(bool)

# Feature Engineering: Aggregate spend, purchase volume, household size, and campaign acceptance
mnt_cols = [
    "MntWines", "MntFruits", "MntMeatProducts",
    "MntFishProducts", "MntSweetProducts", "MntGoldProds"
]
purchase_cols = [
    "NumStorePurchases", "NumCatalogPurchases",
    "NumWebPurchases", "NumDealsPurchases"
]

df["Total_Spent"] = df[mnt_cols].sum(axis=1)
df["Total_Purchases"] = df[purchase_cols].sum(axis=1)
df["Total_Children"] = df["Kidhome"] + df["Teenhome"]
df["Total_Campaigns_Accepted"] = df[["AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3", "AcceptedCmp4", "AcceptedCmp5"]].sum(axis=1)

df.info()