# Fraud Detection Project

## About
This application uses a machine learning model to assess whether a transaction may be fraudulent. It evaluates transaction duration, transfer type, amount, and the sender's and recipient's balances before and after the transaction.

**Made by:** Akash Krishna Chaudhary

**GitHub:** [Fraud Detection Project](https://github.com/chaudharyaakash1111/Fraud-Detection-Project)

## Project structure
```text
.
├── app.py
├── assets/
│   └── image.png
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── credit_fraud.pkl
│   ├── credit_fraud_portable.json
│   ├── Dockerfile
│   ├── LICENSE
│   └── predictor.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements and installation
Use Python 3.12 or newer. From the repository root, create and activate a virtual environment, then install all frontend and backend dependencies with one command:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Run locally
Open two terminals in the repository root and activate the same virtual environment in both.

Start the FastAPI backend:
```bash
uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

Start the Streamlit frontend:
```bash
streamlit run app.py
```

Open the Streamlit URL printed in the terminal. The frontend calls `http://127.0.0.1:8000/predict`; the API documentation is at `http://127.0.0.1:8000/docs`. If the API is unavailable, the frontend falls back to the portable model at `backend/credit_fraud_portable.json`. The original scikit-learn model is retained at `backend/credit_fraud.pkl`; the portable export avoids scikit-learn version incompatibilities. Set `FRAUD_API_URL` to use another prediction endpoint.

To run the backend in Docker instead:
```bash
docker build -t fraud-detection-api -f backend/Dockerfile .
docker run --rm -p 8000:8000 fraud-detection-api
```

## Example transactions
Enter the values below in the Streamlit sidebar. The fraud flag is calculated automatically from the amount.

| Input | Legitimate payment | Fraudulent transfer |
|---|---:|---:|
| Sender ID | `sender-100` | `sender-200` |
| Recipient ID | `merchant-100` | `recipient-200` |
| Duration (`step`) | `1` | `10` |
| Type (`types`) | `3` (Payment) | `4` (Transfer) |
| Amount | `100` | `100000` |
| Sender balance before | `1000` | `100000` |
| Sender balance after | `900` | `0` |
| Recipient balance before | `500` | `0` |
| Recipient balance after | `600` | `0` |
| Expected prediction | `not fraudulent` | `fraudulent` |
