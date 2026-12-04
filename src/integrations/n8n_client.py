import requests
from src.config import N8N_WEBHOOK_URL


def send_to_n8n(customer_query, approved_response):
    if not N8N_WEBHOOK_URL:
        print("n8n webhook URL is not configured.")
        return False

    payload = {
        "status": "APPROVED",
        "customer_query": customer_query,
        "approved_response": approved_response
    }

    try:
        response = requests.post(
            N8N_WEBHOOK_URL,
            json=payload,
            timeout=15
        )

        response.raise_for_status()

        print("Successfully sent approved response to n8n.")
        return True

    except requests.RequestException as error:
        print(f"Could not send data to n8n: {error}")
        return False