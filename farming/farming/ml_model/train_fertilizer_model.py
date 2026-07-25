import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("fertilizer.csv")

# Remove spaces from column names
df.columns = df.columns.str.strip()

le_soil = LabelEncoder()
le_crop = LabelEncoder()
le_fert = LabelEncoder()

df['Soil Type'] = le_soil.fit_transform(df['Soil Type'])
df['Crop Type'] = le_crop.fit_transform(df['Crop Type'])
df['Fertilizer Name'] = le_fert.fit_transform(df['Fertilizer Name'])

X = df[
    [
        'Temparature',
        'Humidity',
        'Moisture',
        'Soil Type',
        'Crop Type',
        'Nitrogen',
        'Potassium',
        'Phosphorous'
    ]
]

y = df['Fertilizer Name']

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, 'fertilizer_model.pkl')
joblib.dump(le_soil, 'soil_encoder.pkl')
joblib.dump(le_crop, 'crop_encoder.pkl')
joblib.dump(le_fert, 'fert_encoder.pkl')

print("Model Saved Successfully")