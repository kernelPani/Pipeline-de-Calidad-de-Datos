import pandas as pd
import numpy as np

def create_manual_test_file():
    # Constructing a dataset with Specific, Known Scenarios for testing
    data = [
        # 1. PERFECT USERS (Baseline)
        {"customer_id": "CUST_001", "name": "Juan Perez", "age": 30, "gender": "M", "annual_income": 60000, "spending_score": 50, "membership_tier": "Gold", "email": "juan@example.com"},
        {"customer_id": "CUST_002", "name": "Maria Lopez", "age": 45, "gender": "F", "annual_income": 80000, "spending_score": 75, "membership_tier": "Platinum", "email": "maria@example.com"},
        
        # 2. VALIDATION ERRORS (Should show as 'Invalid Records' in App)
        {"customer_id": "CUST_003", "name": "Pedro Null", "age": 25, "gender": "M", "annual_income": 40000, "spending_score": 40, "membership_tier": "Bronze", "email": None}, # Missing Email
        {"customer_id": "CUST_004", "name": "Ana Invalid", "age": 200, "gender": "F", "annual_income": 50000, "spending_score": 60, "membership_tier": "Silver", "email": "ana@test.com"}, # Age 200 (Impossible)
        {"customer_id": "CUST_005", "name": "Luis Tier", "age": 35, "gender": "M", "annual_income": 45000, "spending_score": 30, "membership_tier": "SuperVIP", "email": "luis@test.com"}, # Invalid Tier
        
        # 3. OUTLIERS (Valid data, but suspicious - Should show in 'Outlier Detection')
        {"customer_id": "CUST_006", "name": "Richie Rich", "age": 50, "gender": "M", "annual_income": 4500000, "spending_score": 99, "membership_tier": "Platinum", "email": "richie@money.com"}, # Massive Income
        {"customer_id": "CUST_007", "name": "Baby Spender", "age": 18, "gender": "M", "annual_income": 120000, "spending_score": 95, "membership_tier": "Gold", "email": "baby@test.com"}, # High income for age
    ]
    
    # Add more normal data to make the outliers stand out
    for i in range(10, 50):
        data.append({
            "customer_id": f"CUST_{i}", 
            "name": f"User {i}", 
            "age": np.random.randint(20, 60), 
            "gender": "F", 
            "annual_income": np.random.randint(30000, 90000), 
            "spending_score": np.random.randint(20, 80), 
            "membership_tier": "Silver", 
            "email": f"user{i}@example.com"
        })

    df = pd.DataFrame(data)
    
    # Save as Excel
    output_path = "data/input/prueba_calidad.xlsx"
    df.to_excel(output_path, index=False)
    print(f"File created: {output_path}")

if __name__ == "__main__":
    create_manual_test_file()
