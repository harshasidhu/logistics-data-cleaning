# Logistics Data Cleaning and Analysis

**Author:** J. HarshaVardhan
**Task:** Week 1, Data Collection and Cleaning Strategies in Logistics

## What this project is
I used Python to load, check and clean two logistics datasets from the public DataCo Smart Supply Chain data on Kaggle. For each problem I found, I fixed it and then ran a check to prove the fix worked. All the steps and reasons are written up in the report in the `reports` folder.

## Datasets
| File | What it is | Size |
|---|---|---|
| `DataCoSupplyChainDataset.csv` | Orders: shipping, delivery, customer and product details | 180,519 rows, 53 columns |
| `tokenized_access_logs.csv` | Website visit logs | 469,977 rows, 8 columns |
| `DescriptionDataCoSupplyChain.csv` | Description of the order columns (used as a reference) | 52 rows |

The data files are **not** included in this repository because they are large. Download them from Kaggle (search "DataCo Smart Supply Chain") and put them in `data/raw/`. Check the licence on the Kaggle page before sharing the data.

## Project structure
```
data/
  raw/           original files (never edited)
  processed/     cleaned files
notebooks/
  01_load_and_preview.ipynb    cleaning the orders file
  02_logs.ipynb                cleaning the website logs
src/
  data_loader.py               loads both files and prints a preview
reports/
  Week 1 report (Word document)
```

## How to run
1. Install Python and the packages: `pip install pandas matplotlib jupyter`
2. Put the three CSV files in `data/raw/`.
3. Run the preview script from the project folder: `python src/data_loader.py`
4. Open the notebooks in VS Code or Jupyter and run the cells in order.

Note: the orders file is saved in Latin-1 encoding, so it must be loaded with `encoding="latin-1"`.

## What I cleaned

**Orders file**
- Fixed the file encoding so it would load.
- Moved values back to the right columns in 3 rows.
- Restored 75,508 zipcodes that had lost their leading zeros.
- Changed Spanish country names to English (102 names).
- Removed extra spaces in region, category and department names.
- Dropped 5 duplicate columns and 7 empty, constant or private columns.
- Repaired 96 coordinates with a missing minus sign and flagged 131 more.
- Filled 8 missing last names with "Unknown".
- Converted the date columns from text to dates.
- Checked shipping days and money columns: the mismatches I found were not real errors, so I did not change them.

**Logs file**
- Removed 3,249 duplicate rows.
- Removed trailing spaces from the `Department` column.
- Converted `Date` to a real date and checked that `Hour` and `Month` agree with it.
- Made a readable copy of the web address (`page_path`).
- Replaced the visitor IP address with a hashed `visitor_id`.

## Results
| | Before | After |
|---|---|---|
| Orders: rows / columns | 180,519 / 53 | 180,519 / 42 |
| Orders: columns with empty cells | 4 | 0 |
| Logs: rows / columns | 469,977 / 8 | 466,728 / 9 |
| Logs: duplicate rows | 3,249 | 0 |

## Limits
- I worked in notebooks and did not write automated tests.
- 131 coordinates are still wrong and are only flagged, not fixed.
- The website logs are only indirectly related to logistics.
- Removing duplicates in the logs may remove a few real repeat visits.

