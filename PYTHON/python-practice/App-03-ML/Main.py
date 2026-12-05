import pandas as pd
import matplotlib.pyplot as plt
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


# 1. Load Dataset
df = pd.read_csv("Bengaluru_House_Data.csv")

# 2. Perform EDA
# Data anlysis using PANDA
print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())

# 3. Check Missing Values
print(df.isnull().sum())

# 4. Check Duplicate Records
print(df.duplicated().sum())

df = df.drop_duplicates()
print(df)


# 5. Data Cleaning

# Extract BHK from size
df["bhk"] = df["size"].str.extract(r"(\d+)").astype(float)

# Convert total_sqft to numeric
df["total_sqft"] = pd.to_numeric(df["total_sqft"], errors="coerce")

# Fill missing values
df = df.dropna(subset=["location", "bhk"])
df["bath"] = df["bath"].fillna(df["bath"].median())
df["balcony"] = df["balcony"].fillna(0)
df["total_sqft"] = df["total_sqft"].fillna(df["total_sqft"].median())


# 6. Select Features
x = df[[
    "area_type",
    "location",
    "total_sqft",
    "bhk",
    "bath",
    "balcony"
]]

y = df["price"]


# 7. Convert categorical columns into numerical
x = pd.get_dummies(
    x,
    columns=["area_type", "location"],
    dtype=int
)


# 8. Split Dataset
x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

print("X Train:", x_train.shape)
print("X Test:", x_test.shape)


# 9. Create Model
model = LinearRegression()

# 10. Train Model
model.fit(x_train, y_train)


# 11. Predictions
y_predict = model.predict(x_test)

result = pd.DataFrame({
    "Actual Price": y_test,
    "Predicted Price": y_predict
})

print(result)


# 12. New House Prediction
new_house = pd.DataFrame({
    "area_type": ["Super built-up  Area"],
    "location": ["Whitefield"],
    "total_sqft": [5000],
    "bhk": [7],
    "bath": [7],
    "balcony": [2]
})

# Convert categorical data
new_house = pd.get_dummies(
    new_house,
    columns=["area_type", "location"],
    dtype=int
)

# Match training columns
new_house = new_house.reindex(
    columns=x_train.columns,
    fill_value=0
)

predicted_price = model.predict(new_house)

print("Predicted House Price:", predicted_price[0], "Lakhs")
## save model

with open("house_price_model.pkl", "wb") as file:
    pickle.dump(model, file)