import pandas as pd
# from ydata_profiling import ProfileReport
from pathlib import Path

class Reporter:
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_report(self, df: pd.DataFrame, file_name: str):
        """Generates YData Profiling HTML report."""
        print("Skipping HTML Quality Report (ydata-profiling not installed)...")
        # profile = ProfileReport(df, title="Data Quality Report", minimal=True)
        # output_path = self.output_dir / f"{file_name}_report.html"
        # profile.to_file(output_path)
        # print(f"Report saved to {output_path}")

    def save_data(self, df: pd.DataFrame, filename: str):
        """Saves dataframe to CSV."""
        output_path = self.output_dir / filename
        df.to_csv(output_path, index=False)
        print(f"Saved data to {output_path}")

    def generate_summary(self, valid_count, invalid_count, outlier_count):
        """Simple text summary printed to console."""
        total = valid_count + invalid_count
        print("\n" + "="*30)
        print(" PIPELINE EXECUTION SUMMARY")
        print("="*30)
        print(f"Total Records Processed: {total}")
        print(f"Valid Records:           {valid_count}")
        print(f"Invalid Records:         {invalid_count}")
        print(f"Detected Outliers:       {outlier_count}")
        print(f"Data Quality Score:      {valid_count/total:.2%}")
        print("="*30 + "\n")

if __name__ == "__main__":
    # Test
    pass
