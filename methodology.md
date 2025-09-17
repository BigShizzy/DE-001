Objective

The goal of this project was to clean and prepare a large U.S. stock dataset for further analysis and modeling.

Steps Taken

* Data Loading

The raw dataset was too large to load at once.
We used chunked reading with pandas.read_csv(chunksize=100000) to process the data in manageable parts.

* Handling Missing Values

Missing values were detected across multiple columns.
Strategy:
     Numerical columns: Filled with the median value.
     Categorical columns: Filled with the mode (most frequent value).
Total missing values filled: 1,506,017,297.

* Removing Duplicates

Checked for duplicate rows across chunks.
Result: 0 duplicates removed (dataset was already unique).

* Data Validation

Ensured column consistency across all chunks.
Checked for invalid data types (e.g., numeric columns accidentally stored as strings).

* Saving Cleaned Data

Processed chunks were written incrementally into a final cleaned file:
     'data/clean/US_stocks_clean.csv'
A summary report was generated:
     'data/clean/cleaning_summary.txt'

* Logging and Monitoring

Each chunk’s progress was logged in the console.
Final statistics were recorded in the summary file.

Tools Used

Python 3.13
Pandas for data cleaning.
NumPy for numerical operations.
OS module to manage directories.