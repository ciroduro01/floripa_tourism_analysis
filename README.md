# Tourist Experience Analysis: Mercado Público de Florianópolis

This project is a complete **End-to-End Data Pipeline** designed to extract, process, and visualize tourist sentiment and trends for the Mercado Público in Florianópolis, Brazil. By combining web scraping, relational database management, and Python-driven analysis, the project provides actionable insights into the visitor experience.

## Live Dashboard
**[View the Interactive Tableau Dashboard Here](https://public.tableau.com/views/TourismExperienceAnalysisMercadoPblicodeFlorianpolis/Dashboard1)**

The final dashboard allows users to explore the relationship between statistical category weights and the raw testimonials that drive them.

---

## Tech Stack
* **Extraction:** Python & Selenium (Web Scraping)
* **Storage:** PostgreSQL (Relational Database)
* **Processing:** Python & Pandas (Data Cleaning & Keyword-based Categorization)
* **Visualization:** Tableau Public

---

## Key Findings
**Gastronomy** is the primary driver of engagement, accounting for 70% of analyzed reviews.

**Logistics and Prices** (parking warnings and price checks) and **Tourism and Culture** provide secondary but vital context for the tourist experience.

---

## Project Structure
* `scraper_maps.py`: Automates the Edge browser to extract raw reviews from Google Maps using a decoupled driver path.
* `proyecto_floripa.py`: Cleans and loads raw CSV data into the PostgreSQL `floripa_reviews` table using secure credentials.
* `analisis.py`: The "Heart" of the project—automatically categorizes reviews into **Gastronomy**, **Logistics**, or **Culture** using keyword logic.
* `tableau.py`: Exports the finalized, categorized data for visualization.
* `floripa.sql`: Database schema including the `floripa_reviews` table and category distribution queries.
* `config_example.py`: A template for setting up local environment variables securely.

---

## Security Best Practices
This repository follows professional security standards by **decoupling configuration from logic**. Local paths (WebDriver) and sensitive database credentials (PostgreSQL) are stored in a private `config.py` file, which is excluded from version control via the `.gitignore` file.

---

## How to Run
1. **Clone the repo.**
2. **Setup the Database:** Execute the queries in `floripa.sql` in your PostgreSQL instance.
3. **Configure:** Rename `config_example.py` to `config.py` and fill in your local credentials and driver path.
4. **Execute the Pipeline:**

```bash
   python scraper_maps.py      # Extracts raw reviews
   python proyecto_floripa.py  # Loads CSV to PostgreSQL
   python analisis.py          # Runs categorization logic
   python tableau.py           # Exports final data for BI
```

---