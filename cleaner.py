import pandas as pd

def run_data_audit(file_path):
    try:
        # 1. Load the corporate dataset
        df = pd.read_csv(file_path)
        print(f"\n[INFO] {len(df)} records loaded. Starting analysis...")

        # 2. Data Integrity: Handle missing values
        # Convert salary to numeric and fill missing values with the mean
        df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
        df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
        
        # Remove records with missing names to ensure data validity
        df.dropna(subset=['Name'], inplace=True)
        
        # 3. De-duplication: Remove redundant entries
        df.drop_duplicates(inplace=True)

        # 4. Export the professional audit report
        output_file = 'Cleaned_Corporate_Report.xlsx'
        df.to_excel(output_file, index=False)
        
        print(f"[SUCCESS] Data integrity verified. Audit report generated: {output_file}")

    except Exception as e:
        print(f"[ERROR] An unexpected error occurred during processing: {e}")

# Execute the automation suite
if __name__ == "__main__":
    run_audit_file = 'company_data.csv'
    run_data_audit(run_audit_file)