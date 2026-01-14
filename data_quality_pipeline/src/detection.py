import pandas as pd
from sklearn.ensemble import IsolationForest
import numpy as np

class OutlierDetector:
    def __init__(self, method="isolation_forest", contamination=0.05):
        self.method = method
        self.contamination = contamination
        self.model = IsolationForest(contamination=contamination, random_state=42)

    def detect(self, df: pd.DataFrame, numeric_cols: list) -> pd.DataFrame:
        """
        Adds an 'is_outlier' column to the dataframe.
        """
        print(f"Running outlier detection on {numeric_cols}...")
        
        # Fill NaNs for detection (IsolationForest doesn't handle NaNs natively in older versions)
        # Using simple mean imputation for detection purposes only
        X = df[numeric_cols].fillna(df[numeric_cols].mean())
        
        if self.method == "isolation_forest":
            # Predictions: -1 for outliers, 1 for inliers
            preds = self.model.fit_predict(X)
            
            # Map to boolean: True if outlier (-1)
            is_outlier = preds == -1
            
            df_out = df.copy()
            df_out["is_outlier"] = is_outlier
            
            # Identify which outliers are significant
            num_outliers = is_outlier.sum()
            print(f"Detected {num_outliers} outliers.")
            
            return df_out
            
        else:
            raise NotImplementedError(f"Method {self.method} not implemented.")

if __name__ == "__main__":
    # Test
    data = {"col1": [1, 2, 3, 100], "col2": [1, 2, 3, 200]} # 100 and 200 are outliers
    df = pd.DataFrame(data)
    detector = OutlierDetector(contamination=0.25) # Expect 1 out of 4 to be outlier
    res = detector.detect(df, ["col1", "col2"])
    print(res)
