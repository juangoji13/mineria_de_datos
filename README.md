
# University Admissions & Retention Dashboard


- `app.py` - Streamlit dashboard
- `university_student_data.csv` - dataset (place into repo root)
- `requirements.txt` - Python dependencies
- `colab_instructions.md` - steps to run analysis in Google Colab
- `SUMMARY_ONE_PAGE.pdf` - one-page summary with findings and suggested actions


1. Create a Python environment and install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Put `university_student_data.csv` in the same folder as `app.py`.
3. Run Streamlit:
   ```bash
   streamlit run app.py
   ```

1. Push this repository to GitHub (include all files and the CSV).
2. Go to https://streamlit.io/cloud and connect your GitHub account.
3. Create a new app and point it to the repository and branch containing `app.py`.
4. Deploy — Streamlit Cloud will install dependencies from `requirements.txt` automatically.


See `colab_instructions.md` for a ready-to-run Colab script that loads the CSV, performs EDA, and creates the requested charts.

# Authors
- Ronald Rodriguez
- Jose Delgado
- Javier Pineda
- Juan Gonzalez 
