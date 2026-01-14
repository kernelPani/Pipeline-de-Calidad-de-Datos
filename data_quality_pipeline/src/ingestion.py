import pandas as pd
from pathlib import Path
import re

class DataLoader:
    def __init__(self, input_dir: str):
        self.input_dir = Path(input_dir)
        if not self.input_dir.exists():
            raise FileNotFoundError(f"Directory {input_dir} not found.")

    def _standardize_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Converts columns to snake_case and removes special characters."""
        df.columns = (df.columns
                      .str.lower()
                      .str.replace(r'[^\w\s]', '', regex=True)
                      .str.replace(r'\s+', '_', regex=True))
        return df

    def load_file(self, filename: str) -> pd.DataFrame:
        """Loads CSV or Excel file."""
        file_path = self.input_dir / filename
        if not file_path.exists():
            raise FileNotFoundError(f"File {filename} not found in {self.input_dir}")
            
        print(f"Loading {filename}...")
        
        if file_path.suffix == '.csv':
            df = pd.read_csv(file_path)
        elif file_path.suffix in ['.xls', '.xlsx']:
            df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_path.suffix}")

        df = self._standardize_columns(df)
        print(f"Loaded {len(df)} records. Columns: {list(df.columns)}")
        return df

if __name__ == "__main__":
    # Test
    loader = DataLoader("data/input")
    df = loader.load_file("customers_synthetic.csv")
    print(df.head())
