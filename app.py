import os
from pathlib import Path

import requests
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
API_URL = os.getenv("FRAUD_API_URL", "http://127.0.0.1:8000/predict")
TRANSACTION_TYPES = {
    0: "Cash in",
    1: "Cash out",
    2: "Debit",
    3: "Payment",
    4: "Transfer",
}

st.title("Credit Card Fraud Detection Web App")

st.image(APP_DIR / "assets" / "image.png")

st.write("""
## About
This application uses a machine learning model to assess whether a transaction may be fraudulent. It evaluates transaction duration, transfer type, amount, and the sender's and recipient's balances before and after the transaction.

**Made by:** Akash Krishna Chaudhary

**GitHub:** [Fraud Detection Project](https://github.com/chaudharyaakash1111/Fraud-Detection-Project)
""")


st.sidebar.header('Input Features of The Transaction')

sender_name = st.sidebar.text_input("""Input Sender ID""")
receiver_name = st.sidebar.text_input("""Input Receiver ID""")
step = st.sidebar.slider("""Number of Hours it took the Transaction to complete: """)
types = st.sidebar.selectbox(
    "Transaction type",
    options=tuple(TRANSACTION_TYPES),
    format_func=TRANSACTION_TYPES.get,
)
x = TRANSACTION_TYPES[types]
    
amount = st.sidebar.number_input("Amount in $", min_value=0, max_value=10_000_000)
oldbalanceorg = st.sidebar.number_input(
    "Sender balance before transaction", min_value=0, max_value=10_000_000
)
newbalanceorg = st.sidebar.number_input(
    "Sender balance after transaction", min_value=0, max_value=10_000_000
)
oldbalancedest = st.sidebar.number_input(
    "Recipient balance before transaction", min_value=0, max_value=10_000_000
)
newbalancedest = st.sidebar.number_input(
    "Recipient balance after transaction", min_value=0, max_value=10_000_000
)
isflaggedfraud = int(amount >= 200_000)


if st.button("Detection Result"):
    if not sender_name.strip() or not receiver_name.strip():
        st.error("Please enter both the sender and receiver IDs.")
    else:
        values = {
            "step": step,
            "types": types,
            "amount": amount,
            "oldbalanceorig": oldbalanceorg,
            "newbalanceorig": newbalanceorg,
            "oldbalancedest": oldbalancedest,
            "newbalancedest": newbalancedest,
            "isflaggedfraud": isflaggedfraud
        }


        st.markdown(
            f"### Transaction details\n\n"
            f"- **Sender ID:** {sender_name}\n"
            f"- **Recipient ID:** {receiver_name}\n"
            f"- **Duration:** {step} hours\n"
            f"- **Transaction type:** {x}\n"
            f"- **Amount:** ${amount}\n"
            f"- **Sender balance before:** ${oldbalanceorg}\n"
            f"- **Sender balance after:** ${newbalanceorg}\n"
            f"- **Recipient balance before:** ${oldbalancedest}\n"
            f"- **Recipient balance after:** ${newbalancedest}\n"
            f"- **System fraud flag:** {isflaggedfraud}"
        )

        api_error = None
        try:
            response = requests.post(
                API_URL,
                json=values,
                timeout=15
            )
            response.raise_for_status()
            prediction = response.json()
        except requests.exceptions.RequestException as exc:
            api_error = exc
        else:
            if (
                not isinstance(prediction, list)
                or len(prediction) != 1
                or not isinstance(prediction[0], str)
            ):
                api_error = ValueError("The prediction API returned an unexpected response.")

        if api_error is not None:
            st.warning("The prediction API could not be used; trying the bundled local model.")
            try:
                from backend.predictor import predict_transaction

                result = predict_transaction(values)
            except (ImportError, OSError, ValueError, AttributeError, EOFError, TypeError) as exc:
                st.error(
                    "The local model fallback failed. Install the dependencies in "
                    "requirements.txt and check the bundled model."
                )
                st.caption(f"API error: {api_error}; local model error: {exc}")
            else:
                st.success(
                    f"The '{x}' transaction between {sender_name} and {receiver_name} "
                    f"is {result} (local model)."
                )
        else:
            st.success(
                f"The '{x}' transaction between {sender_name} and {receiver_name} "
                f"is {prediction[0]}."
            )
