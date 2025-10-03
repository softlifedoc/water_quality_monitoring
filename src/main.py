
from load_data import load_data
from clean_data import clean_data
from evaluate import WaterQualityEvaluator
import pandas as pd

def main():
    df = load_data('data/sensor_data.csv')
    df_cleaned = clean_data(df)
    evaluator = WaterQualityEvaluator()
    results = []
    for index, row in df_cleaned.iterrows():
        result = evaluator.evaluate(row)
        results.append(result)
        print(f"Sensor {row['sensor_id']} at {row['location']}: {result}")
    df_cleaned['safety_status'] = results
    df_cleaned.to_csv('data/results.csv', index=False)

if __name__ == "__main__":
    main()