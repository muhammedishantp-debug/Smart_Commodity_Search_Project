SMART COMMODITY SEARCH SYSTEM
=============================

This is the first working version of the project. It searches and displays
real product records that you manually collect. It does not generate fake
products and it does not scrape shopping websites.

1. INSTALL PYTHON
   Install Python 3 from https://www.python.org/downloads/
   During installation on Windows, select "Add Python to PATH".

2. OPEN THE PROJECT
   Extract this ZIP file.
   Open the extracted "smart_commodity_search" folder in VS Code.

3. OPEN THE VS CODE TERMINAL
   In VS Code choose Terminal > New Terminal.

4. INSTALL REQUIRED LIBRARIES
   Run:
       python -m pip install -r requirements.txt

5. START THE WEBSITE
   Run:
       python app.py

6. OPEN THE WEBSITE
   Open this address in your browser:
       http://127.0.0.1:5000

7. ADD YOUR REAL MANUALLY COLLECTED DATA
   - Open the Excel template you received.
   - Enter real product listings in the "Product Data" sheet.
   - Save your work.
   - In Excel choose File > Save As.
   - Choose "CSV UTF-8 (Comma delimited) (*.csv)".
   - Save the CSV file.
   - On the website use "Import your manually collected data" to upload it.

IMPORTANT:
- Export only the "Product Data" sheet as CSV.
- Uploading the same CSV more than once will add duplicate records.
- Each product listing on each website should be a separate row.
- For price history, add a new row for each date you collect a price.
- Keep the product URL and actual collection date for verification.
- Follow each shopping website's terms when collecting information.

PROJECT FILES
-------------
app.py              Flask backend and database operations
templates/index.html Website page
static/style.css    Website styling
requirements.txt    Python libraries
products.db         Created automatically when you run app.py
