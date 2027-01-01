# Expense Analyzer

Upload a CSV of bank or UPI transactions and see where your money goes: spending by category, by month, and a downloadable categorized file.

## Try it without setup

1. Open the live demo: https://huggingface.co/spaces/bgbalaji/expense-analyzer
2. Download `sample_transactions.csv` from this repository, or use your own fake data.
3. Upload it, match the date, description and amount columns, and check the results.

## Run it on your own computer

1. Install Python 3.10 or newer.
2. Download this repository and open a terminal in its folder.
3. Install the libraries:
   `pip install -r requirements.txt`
4. Start the app:
   `streamlit run app.py`
5. Your browser opens the app. Upload your own CSV there.

## Preparing your CSV

Your bank or UPI app may export different column names. The app lets you choose which column is the date, description and amount, so you don't need to edit the file.

- Date: any common format (the app reads day-first dates such as 01-12-2026).
- Amount: numbers with or without commas or "Rs." are fine.

## Privacy

- Uploaded files are read into memory for the current session only. They are not saved to disk or a database.
- Real bank and UPI statements contain personal payment details. Use the fake sample for public demos.
- If you are uncomfortable uploading your statements to a hosted link, run the app on your own computer instead.

## Categories

Categories come from keyword rules in `app.py` (for example, "swiggy" → Food, "uber" → Travel). Anything unmatched is "Other". You can change any category in the app's table, and you can add your own keywords to `CATEGORY_RULES`.

## Files

- `app.py`: the Streamlit app
- `requirements.txt`: the libraries it needs
- `sample_transactions.csv`: fake data for testing
- `README.md`: this guide
