# NoticeBridge

A Sarvam Year-End Hackathon prototype that helps students read campus announcements in Indian languages while keeping the source text visible. It flags missing hyperlinks instead of silently dropping them.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
python -m unittest -v
```
Enter your Sarvam API key privately in the app, or set SARVAM_API_KEY. Never commit the key. The integration calls the official Sarvam Mayura /translate endpoint. Unit tests use a fake translator; live translation requires a valid subscription key.

Day 1: source/translation side-by-side workflow, input validation, link-loss detection and unit tests. AI-assisted development. Live API validation and additional accessibility features are next.
