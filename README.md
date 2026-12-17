# A Commodity Search System for Online Shopping Using Web Mining

## 📌 Project Overview

The **Commodity Search System for Online Shopping Using Web Mining** is a web-based application designed to help users search for products and compare prices across different online shopping platforms.

The system uses manually collected product data to provide information such as product names, brands, categories, prices, customer ratings, reviews, and availability. It allows users to compare products, identify the lowest-priced options, and make better purchasing decisions.

The main objective of this project is to simplify online product searching and price comparison through a centralized platform.

## 🎯 Objectives

- To develop a centralized product search system.
- To compare product prices across different shopping websites.
- To identify the lowest-priced products.
- To display product ratings and customer reviews.
- To help users save time when searching for products.
- To organize manually collected shopping data in a structured database.

## ✨ Features

- **Product Search:** Search products using product names or brand names.
- **Price Comparison:** Compare product prices from different shopping websites.
- **Lowest Price Identification:** Find the lowest available price for a product.
- **Category Filtering:** Filter products based on categories.
- **Brand Filtering:** Find products from specific brands.
- **Sorting:** Sort products by price, rating, or collection date.
- **Product Details:** View product names, brands, prices, ratings, reviews, and availability.
- **CSV Import:** Upload manually collected product data using CSV files.
- **Database Storage:** Store imported product information in an SQLite database.
- **Product Links:** Visit the original shopping website through the provided product URL.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Pandas | CSV data processing |
| SQLite | Database management |
| HTML | Webpage structure |
| CSS | Website styling |
| CSV | Product dataset storage |

## 📂 Project Structure

```text
smart_commodity_search/
│
├── app.py
├── requirements.txt
├── README.md
├── products.db
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## 📊 Dataset Description

The system uses a manually collected product dataset stored in CSV format.

The dataset contains the following fields:

| Column | Description |
|---|---|
| Record_ID | Unique record identifier |
| Product_Name | Name of the product |
| Brand | Product brand |
| Category | Product category |
| Website_Name | Shopping website name |
| Product_Price_INR | Current product price |
| Original_Price_INR | Original listed price |
| Discount_Percentage | Product discount |
| Customer_Rating | Customer rating |
| Number_of_Reviews | Total customer reviews |
| Availability | Product availability |
| Product_URL | Original product link |
| Collection_Date | Date of data collection |
| Notes | Additional information |

**Dataset Collection:** Product information is collected manually from online shopping websites. The dataset is not generated using synthetic data. Prices and availability may change, so records should be checked and updated regularly.

## ⚙️ Installation and Setup

### Step 1: Download the Project

Download or clone this repository to your computer.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project

Open the extracted project folder in Visual Studio Code.

### Step 3: Install Required Libraries

Open the VS Code terminal and execute:

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Application

Execute the following command:

```bash
python app.py
```

### Step 5: Open the Website

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The Commodity Search System will now be available locally.

## 📥 How to Import Product Data

1. Prepare a CSV file containing the required product information.
2. Open the Commodity Search System in your browser.
3. Locate the CSV upload option.
4. Select your prepared CSV file.
5. Import the product records.
6. Search and compare the imported products.

Make sure the CSV file contains the required column names and valid product information.

## 🔍 How the System Works

1. Product information is collected manually from online shopping websites.
2. The collected information is organized into a CSV dataset.
3. Users upload the CSV file through the web application.
4. Pandas processes the uploaded dataset.
5. Product information is stored in the SQLite database.
6. Users search for products using the search interface.
7. The system displays matching products and their prices.
8. Users compare prices and identify suitable purchasing options.

## 🚀 Future Enhancements

- Automated product data collection from permitted sources.
- Historical price tracking.
- Price drop notifications.
- Machine learning-based price prediction.
- Product recommendation system.
- Advanced product matching across shopping platforms.
- Interactive price comparison charts.
- User accounts and personalized shopping preferences.

## 🎓 Applications

- Online shopping price comparison.
- Product research and analysis.
- Identifying affordable products.
- Comparing brands and shopping platforms.
- Supporting informed purchasing decisions.

## ⚠️ Limitations

- Product information depends on the accuracy of manually collected data.
- Prices and availability may change over time.
- The system currently depends on users uploading CSV datasets.
- Automated real-time price updates are not included in the current version.

## 👨‍💻 Project Information

**Project Title:** A Commodity Search System for Online Shopping Using Web Mining

**Project Type:** Python Web Application

**Domain:** Web Mining and Data Analysis

**Backend:** Python and Flask

**Database:** SQLite

**Frontend:** HTML and CSS

## 📜 License

This project is developed for educational and academic purposes. Product information belongs to its respective shopping platforms and brands.

---

**Developed as a project to simplify online product searching and price comparison using web technologies and structured product data.**
