# Enterprise Data Integrity & Automation Suite 📊

### **Project Overview**
This project is an automated **Data Engineering Pipeline** designed to solve common data inconsistency issues during large-scale corporate migrations. Inspired by real-world challenges in data management, this suite ensures **100% Data Integrity** by automating the cleansing, validation, and analytical reporting of complex datasets.

### **The Problem & Solution**
In environments like **Alumina**, manual data entry and legacy system transitions often lead to "dirty data" (missing values, duplicates, and formatting errors). This Python-based solution replaces hours of manual auditing with a robust, **Object-Oriented (OOP)** automation script that processes records in seconds.

### **Key Features**
* **Advanced Data Cleansing:** Automatically handles missing numerical data using statistical mean imputation.
* **Integrity Enforcement:** Validates primary data points (Names/IDs) and removes inconsistent or corrupt records.
* **Automated Audit Logging:** Generates a comprehensive `audit.log` to maintain system traceability and error tracking.
* **Visual Analytics:** Utilizes `Matplotlib` to generate departmental distribution charts, providing immediate executive-level insights.
* **Enterprise Export:** Produces verified, audit-ready **.xlsx** reports for stakeholder review.

### **Technical Stack**
* **Language:** Python 3.14
* **Core Libraries:** Pandas (Data Manipulation), Matplotlib (Visualization), Openpyxl (Excel Integration)
* **Design Pattern:** Object-Oriented Programming (OOP) for scalability and maintainability.

### **How to Use**
1.  Ensure you have the dependencies installed:
    ```bash
    pip install pandas matplotlib openpyxl
    ```
2.  Place your raw data in `company_data.csv`.
3.  Run the automation suite:
    ```bash
    python advanced_cleaner.py
    ```

---

### **About the Author**
**Deniz Can**
* **Program:** Computer Programming and Analysis (T177) @ George Brown College
* **Academic Standing:** GPA 3.63 / 4.00
* **Certifications:** Cisco Certified Support Technician (Cybersecurity)
* **Focus:** Full-Stack Development, Data Integrity, and Process Automation.

---
*Developed with a focus on Software Quality Assurance and System Optimization.*
