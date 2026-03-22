import pandas as pd
import matplotlib.pyplot as plt
import logging
import os

# Setup professional logging
logging.basicConfig(filename='audit.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

class DataIntegritySuite:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):
        """Loads the corporate dataset (CSV or Excel)."""
        if self.file_path.endswith('.csv'):
            self.df = pd.read_csv(self.file_path)
        else:
            self.df = pd.read_excel(self.file_path)
        logging.info(f"Dataset loaded successfully with {len(self.df)} records.")

    def clean_records(self):
        """Performs advanced cleaning and integrity checks."""
        # 1. Standardize column names
        self.df.columns = [col.strip().capitalize() for col in self.df.columns]
        
        # 2. Handle missing Salary data using mean imputation
        self.df['Salary'] = pd.to_numeric(self.df['Salary'], errors='coerce')
        avg_salary = self.df['Salary'].mean()
        self.df['Salary'] = self.df['Salary'].fillna(avg_salary)
        
        # 3. Drop rows without a valid Name (Primary key simulation)
        initial_count = len(self.df)
        self.df.dropna(subset=['Name'], inplace=True)
        
        # 4. Remove duplicate entries
        self.df.drop_duplicates(inplace=True)
        
        logging.info(f"Cleaning complete. Records removed: {initial_count - len(self.df)}")

    def generate_visual_insights(self):
        """Generates a visualization of the data distribution."""
        plt.figure(figsize=(10, 6))
        self.df['Department'].value_counts().plot(kind='bar', color='skyblue')
        plt.title('Employee Distribution by Department')
        plt.xlabel('Department')
        plt.ylabel('Number of Employees')
        plt.savefig('department_distribution.png')
        logging.info("Visualization generated: department_distribution.png")

    def export_report(self):
        """Exports the final verified dataset to Excel."""
        output_name = "Final_Verified_Report.xlsx"
        self.df.to_excel(output_name, index=False)
        print(f"\n[SUCCESS] Audit complete. Files generated: {output_name}, audit.log, and .png charts.")

# Main Execution
if __name__ == "__main__":
    # Ensure you have 'company_data.csv' in the same folder
    suite = DataIntegritySuite('company_data.csv')
    suite.load_data()
    suite.clean_records()
    suite.generate_visual_insights()
    suite.export_report()