from src.ingestion import DataLoader
from src.validation import DataValidator
from src.detection import OutlierDetector
from src.reporting import Reporter
import sys

def main():
    print("Starting Data Quality Pipeline...")
    
    # Configuration
    INPUT_DIR = "data/input"
    OUTPUT_DIR = "data/output"
    FILENAME = "customers_synthetic.csv"
    
    # 1. Ingestion
    try:
        loader = DataLoader(INPUT_DIR)
        df = loader.load_file(FILENAME)
    except Exception as e:
        print(f"Ingestion failed: {e}")
        return

    # 2. Validation
    validator = DataValidator()
    valid_df, invalid_df = validator.validate(df)
    
    # 3. Outlier Detection (only on valid data)
    # Define numeric columns for detection
    numeric_cols = ["age", "annual_income", "spending_score"]
    
    detector = OutlierDetector(contamination=0.05)
    
    if not valid_df.empty:
        processed_df = detector.detect(valid_df, numeric_cols)
        
        # Split outliers for reporting
        outliers_df = processed_df[processed_df["is_outlier"] == True]
    else:
        processed_df = valid_df
        outliers_df = valid_df # empty

    # 4. Reporting
    reporter = Reporter(OUTPUT_DIR)
    
    # Save results
    reporter.save_data(processed_df, "clean_data_with_outlier_flags.csv")
    reporter.save_data(invalid_df, "invalid_records.csv")
    reporter.save_data(outliers_df, "outliers_detected.csv")
    
    # Generate HTML Profile (on the full original dataset to show 'before' state, or processed? 
    # Usually better to profile the input data to warn about issues)
    # Let's profile the input df
    try:
        reporter.generate_report(df, "input_data_quality")
    except Exception as e:
        print(f"Report generation skipped/failed: {e}")

    # Summary
    reporter.generate_summary(
        valid_count=len(valid_df),
        invalid_count=len(invalid_df),
        outlier_count=len(outliers_df)
    )

if __name__ == "__main__":
    main()
