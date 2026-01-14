import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_synthetic_data(num_records=200):
    np.random.seed(42)
    fake_data = []
    
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        # Normal data generation
        customer_id = f"CUST_{i+1:05d}"
        age = int(np.random.normal(35, 12)) # Mean 35, SD 12
        age = max(18, min(90, age)) # Clip valid range
        
        income = np.random.normal(50000, 15000)
        spending_score = np.random.randint(1, 101)
        
        # Categories
        membership = random.choice(['Bronze', 'Silver', 'Gold', 'Platinum'])
        gender = random.choice(['M', 'F', 'Other'])
        
        # Dates
        join_date = start_date + timedelta(days=random.randint(0, 365))
        email = f"user_{i}@example.com"
        
        # INTRODUCING DATA QUALITY ISSUES
        
        # 1. Missing Values (Completeness)
        if random.random() < 0.05: # 5% missing email
            email = None
        if random.random() < 0.05: # 5% missing income
            income = np.nan
            
        # 2. Outliers (Anomalies)
        if random.random() < 0.02: # 2% extreme income outlier
            income = income * 10 # Massive income
        if random.random() < 0.02: # 2% invalid age
            age = 150 # Impossible age
            
        # 3. Inconsistency
        if random.random() < 0.02: # 2% invalid membership
            membership = "Unknown_Tier"
            
        fake_data.append({
            "customer_id": customer_id,
            "age": age,
            "gender": gender,
            "annual_income": income,
            "spending_score": spending_score,
            "membership_tier": membership,
            "join_date": join_date,
            "email": email
        })
        
    df = pd.DataFrame(fake_data)
    
    # Save to CSV
    output_path = "data/input/customers_synthetic.csv"
    df.to_csv(output_path, index=False)
    print(f"Generated {num_records} records to {output_path}")
    print("Sample data with anomalies created.")

if __name__ == "__main__":
    generate_synthetic_data()
