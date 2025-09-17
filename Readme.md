# US Stocks Data Cleaning Project

This project provides a robust pipeline for cleaning large-scale US stock market datasets.  
It handles missing values, removes duplicates, and ensures the data is structured for analysis.  
The pipeline is optimized for memory efficiency by processing data in **chunks**.

---

##  Project Structure
W1D3/
   data/
    raw/ # Raw datasets (input)
        US_stocks_raw.csv
    clean/ # Cleaned datasets (output)
        US_stocks_clean.csv
        cleaning_summary.txt

    docs/ # Documentation
     introduction.md
     methodology.md
     data_description.md
     results.md
     references.md

    clean_data.py # Data cleaning script
    requirements.txt # Project dependencies
    README.md # Project overview (this file)

    
---

##  Requirements

Install dependencies with:

```bash
pip install -r requirements.txt

Main dependencies:

* Python 3.10+

* pandas

* numpy

* tqdm

* colorama

* Usage

Place your raw dataset inside the data/raw/ folder.
Example: data/raw/US_stocks_raw.csv

* Run the cleaning script:
           python clean_data.py
* The cleaned dataset and summary report will be saved to:
          data/clean/US_stocks_clean.csv
          data/clean/cleaning_summary.txt

Results

* Final cleaned rows: 613,450
* Missing values filled: 1,506,017,297
* Duplicates removed: 0
* Detailed results are available in docs/results.md

Documentation

Full documentation is in the docs/ folder:
* Introduction
* Methodology
* data description
* Results
* References

Author
  Oluwaseye Ogunfowora
  Data Scientist & Web Developer 

  License
      ## License
      This project is licensed under the MIT License  see the [LICENSE](LICENSE) file for details.  
     © 2025 [Vanguard AI]. All rights reserved.

