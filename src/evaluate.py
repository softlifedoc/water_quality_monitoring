import pandas as pd

class WaterQualityEvaluator:
    def __init__(self, safe_ph_range=(6.5, 8.5), safe_turbidity_max=5.0):
        self.safe_ph_min, self.safe_ph_max = safe_ph_range
        self.safe_turbidity_max = safe_turbidity_max

    def evaluate(self, row):
        
        if row['missing_flag']:
            if pd.isna(row['pH']) or row['pH'] == 0:  
                return "Unsafe (missing pH)"
            elif pd.isna(row['turbidity']) or row['turbidity'] == 0:  
                return "Unsafe (missing turbidity)"
        
        
        ph_safe = self.safe_ph_min <= row['pH'] <= self.safe_ph_max
        turbidity_safe = row['turbidity'] <= self.safe_turbidity_max
        if ph_safe and turbidity_safe:
            return "Safe"
        elif not ph_safe and turbidity_safe:
            return f"Unsafe (pH {'too high' if row['pH'] > self.safe_ph_max else 'too low'})"
        elif ph_safe and not turbidity_safe:
            return "Unsafe (turbidity too high)"
        else:
            return "Unsafe (pH and turbidity issues)"

    def evaluate_df(self, df):
        return df.apply(self.evaluate, axis=1)