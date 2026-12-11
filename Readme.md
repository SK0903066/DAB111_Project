# DAB111 Project: Palmer Penguins Website

A small Python project that stores the Palmer Penguins dataset in a SQLite database and shows it on a Flask website.

## What it does

1. **Data collection** downloads the dataset and saves it as a CSV file.
2. **Data processing** removes rows with missing values and fixes data types.
3. **Database** creates a SQLite database with one table (`penguins`) and inserts the records using `sqlite3`.
4. **Website** (Flask) has these pages:
   - **Home**: introduction, picture, summary boxes, a card for each species and a bar chart of average body mass.
   - **About**: data source and the definition of each variable.
   - **Data**: shows all records. You can search by any one column (text columns need the full word, number columns match any part of the number).
   - **Add record**: form to add a new penguin to the table (bonus feature).

## Dataset

344 penguins were recorded; after removing missing values 333 remain. There are 9 columns (`id`, `species`, `island`, `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g`, `sex`, `year`) with text, decimal and integer data types.

## Project structure

```
DAB111_Project/
├── data_collection/
│   └── collect_data.py
├── data_processing/
│   └── process_data.py
├── database/
│   └── create_database.py
├── website/
│   ├── app.py
│   ├── static/ (style.css and images/ with the logo, drawings and photos)
│   └── templates/ (base, home, about, data, add)
├── Readme.md
└── requirements.txt
```

## How to run

1. Install the packages:
   ```
   pip install -r requirements.txt
   ```
2. Build the data and database (run in this order from the main folder):
   ```
   python data_collection/collect_data.py
   python data_processing/process_data.py
   python database/create_database.py
   ```
3. Start the website:
   ```
   python website/app.py
   ```
4. Open http://127.0.0.1:5000 in your browser.

## Group member

- Sagar Kumar (ID: 0903066)

## Image credits

- Photos are free to use from [Pexels](https://www.pexels.com): Jay Moon, Heather Mallon, Hugo Sykes, W Warby, DSD, zfxmql and users 135445684 and 113472439.
- The logo and the small penguin drawings (page headings) were made for this project.
