SMART INDUSTRIAL QUALITY ANALYZER

Files:
- app.py                 Python Flask application and statistical calculations
- templates/index.html  Interactive website, input form and graphs
- requirements.txt      Required Python libraries

Run on a computer:
1. Install Python 3.
2. Open terminal in this project folder.
3. Run: pip install -r requirements.txt
4. Run: python app.py
5. Open the local address shown in the terminal (usually http://127.0.0.1:5000).

For an online Python environment:
- Upload the project files to a Python hosting environment that supports Flask.
- Install requirements.txt and run app.py.
- The chart library is loaded from a CDN, so internet is needed to display charts.

Mathematical method:
- One-sample, two-sided Student's t-test.
- H0: population mean equals the target mean.
- H1: population mean differs from the target mean.
- The sampling-distribution histogram is simulated for learning purposes.

Important:
This is an educational demonstration, not a certified industrial inspection system.
A non-significant test does not prove that every product meets specification.
