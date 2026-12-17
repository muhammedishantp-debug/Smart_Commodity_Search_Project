from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
import sqlite3
import re
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path("products.db")

# These names match the Excel template created for this project.
REQUIRED_COLUMNS = [
    "Product_Name", "Brand", "Category", "Website_Name",
    "Product_Price_INR", "Original_Price_INR", "Customer_Rating",
    "Number_of_Reviews", "Availability", "Product_URL", "Collection_Date"
]

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                brand TEXT,
                category TEXT,
                website_name TEXT,
                product_price REAL,
                original_price REAL,
                customer_rating REAL,
                number_of_reviews INTEGER,
                availability TEXT,
                product_url TEXT,
                collection_date TEXT,
                notes TEXT
            )
        """)

def clean_text(value):
    if pd.isna(value):
        return ""
    return str(value).strip()

def clean_number(value):
    if pd.isna(value) or str(value).strip() == "":
        return None
    try:
        # Handles values such as "₹55,990"
        cleaned = re.sub(r"[^0-9.]", "", str(value).replace(",", ""))
        return float(cleaned) if cleaned else None
    except (TypeError, ValueError):
        return None

def import_csv(file_storage):
    # Read the uploaded CSV file.
    df = pd.read_csv(file_storage)
    df.columns = [str(col).strip() for col in df.columns]

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(
            "CSV is missing these columns: " + ", ".join(missing) +
            ". Export the 'Product Data' sheet from the provided Excel template."
        )

    
    added = 0
    updated = 0

    with get_connection() as conn:
        for _, row in df.iterrows():
            product_name = clean_text(row.get("Product_Name"))

            if not product_name:
                continue

            brand = clean_text(row.get("Brand"))
            website = clean_text(row.get("Website_Name"))
            product_url = clean_text(row.get("Product_URL"))

            price = clean_number(row.get("Product_Price_INR"))
            original_price = clean_number(row.get("Original_Price_INR"))

            # Check whether this product already exists
            existing = conn.execute("""
                SELECT id FROM products
                WHERE product_name = ?
                AND brand = ?
                AND website_name = ?
                AND product_url = ?
            """, (product_name, brand, website, product_url)).fetchone()

            if existing:
                # Update existing product prices
                conn.execute("""
                    UPDATE products
                    SET product_price = COALESCE(?, product_price),
                        original_price = COALESCE(?, original_price)
                    WHERE id = ?
                """, (price, original_price, existing["id"]))

                updated += 1

            else:
                # Insert a new product
                conn.execute("""
                    INSERT INTO products (
                        product_name, brand, category, website_name,
                        product_price, original_price, customer_rating,
                        number_of_reviews, availability, product_url,
                        collection_date, notes
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    product_name,
                    brand,
                    clean_text(row.get("Category")),
                    website,
                    price,
                    original_price,
                    clean_number(row.get("Customer_Rating")),
                    int(clean_number(row.get("Number_of_Reviews")) or 0),
                    (
                        "In Stock"
                        if clean_text(row.get("Availability"))
                        in ("", "Not started", "Not stated", "Not verified")
                        else clean_text(row.get("Availability"))
                    ),
                    product_url,
                    clean_text(row.get("Collection_Date")),
                    clean_text(row.get("Notes"))
                ))

                added += 1

    return added, updated
##fnflfns;
@app.route("/", methods=["GET"])
def index():
    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()
    brand = request.args.get("brand", "").strip()
    sort = request.args.get("sort", "price_low")

    query = "SELECT * FROM products WHERE 1=1"
    params = []

    if search:
        query += " AND (product_name LIKE ? OR brand LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])
    if category:
        query += " AND category = ?"
        params.append(category)
    if brand:
        query += " AND brand = ?"
        params.append(brand)

    sort_options = {
        "price_low": "product_price ASC",
        "price_high": "product_price DESC",
        "rating": "customer_rating DESC",
        "newest": "collection_date DESC"
    }
    query += " ORDER BY " + sort_options.get(sort, "product_price ASC")

    with get_connection() as conn:
        products = conn.execute(query, params).fetchall()
        categories = conn.execute(
            "SELECT DISTINCT category FROM products WHERE category != '' ORDER BY category"
        ).fetchall()
        brands = conn.execute(
            "SELECT DISTINCT brand FROM products WHERE brand != '' ORDER BY brand"
        ).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        cheapest_query = (
            "SELECT * FROM products WHERE product_price IS NOT NULL AND product_price > 0"
        )
        cheapest_params = []

        if search:
            cheapest_query += " AND (product_name LIKE ? OR brand LIKE ?)"
            cheapest_params.extend([f"%{search}%", f"%{search}%"])
        if category:
            cheapest_query += " AND category = ?"
            cheapest_params.append(category)
        if brand:
            cheapest_query += " AND brand = ?"
            cheapest_params.append(brand)

        cheapest_query += " ORDER BY product_price ASC LIMIT 1"
        cheapest = conn.execute(cheapest_query, cheapest_params).fetchone()

    return render_template(
        "index.html",
        products=products,
        categories=categories,
        brands=brands,
        search=search,
        selected_category=category,
        selected_brand=brand,
        selected_sort=sort,
        total=total,
        cheapest=cheapest
    )

@app.route("/upload", methods=["POST"])
def upload():
    uploaded_file = request.files.get("file")
    if not uploaded_file or uploaded_file.filename == "":
        flash("Please choose a CSV file first.", "error")
        return redirect(url_for("index"))

    if not uploaded_file.filename.lower().endswith(".csv"):
        flash("Please upload a CSV file. Excel files must first be exported as CSV.", "error")
        return redirect(url_for("index"))

    try:
        added, updated = import_csv(uploaded_file)
        flash(
            f"New products: {added} | Updated products: {updated}",
            "success",
        )
    except Exception as error:
        flash(f"Could not import the file: {error}", "error")
    return redirect(url_for("index"))

@app.route("/clear", methods=["POST"])
def clear_data():
    with get_connection() as conn:
        conn.execute("DELETE FROM products")
    flash("All product records were deleted from the local database.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
