import requests

URL = "http://localhost:3001/api/chat"


def ask_backend(message):

    try:

        response = requests.post(
            URL,
            json={
                "message": message
            },
            timeout=30
        )

        data = response.json()

        return data.get("reply", "No reply.")

    except Exception as e:

        return f"Backend error: {e}"