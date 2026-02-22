import numpy as np
import pandas as pd
import joblib

model = joblib.load('artifacts/model.joblib')

def preprocess_input(input_dict):
    df = pd.DataFrame([input_dict])
    df.columns = df.columns.str.replace(' ','_').str.lower()

    physical_activity_map = {'high':0,'medium':1,'low':4}
    stress_level_map = {'high':4,'medium':1,'low':0}
    bmi_category_map = {'normal':0,'overweight':1,'underweight':2,'obesity':3}
    smoking_status_map = {'no smoking':0,'occasional':1,'regular':2}
    insurance_plan_map = {'bronze':1,'silver':2,'gold':3}
    medical_history_map = {
        "no disease": 0,
        "thyroid": 1,
        "high blood pressure": 2,
        "diabetes": 3,
        "heart disease": 4,
    }

    df['physical_activity'] = df['physical_activity'].str.lower().map(physical_activity_map)
    df['stress_level'] = df['stress_level'].str.lower().map(stress_level_map)
    df['life_style_risk_score'] = df['physical_activity']+df['stress_level']
    df.drop(['physical_activity','stress_level'],axis=1)

    df['bmi_category'] = df['bmi_category'].str.lower().map(bmi_category_map)
    df['smoking_status'] = df['smoking_status'].str.lower().map(smoking_status_map)
    df['insurance_plan'] = df['insurance_plan'].str.lower().map(insurance_plan_map)

    if df['medical_history'].str.contains(' & ').iloc[0]:
        df[['disease_1','disease_2']] = df['medical_history'].str.lower().str.split(' & ',expand=True)
        df['disease_1'] = df['disease_1'].map(medical_history_map)
        df['disease_2'] = df['disease_2'].map(medical_history_map).fillna(0)
        df['medical_history_score'] = df['disease_1']+df['disease_2']
        df = df.drop(['medical_history','disease_1','disease_2'],axis=1)
    else:
        df['medical_history_score'] = df['medical_history'].str.lower().map(medical_history_map)
        df = df.drop(['medical_history'],axis=1)

    return df

def predict(input_dict):
    df = preprocess_input(input_dict)
    prediction = model.predict(df)
    return prediction
    