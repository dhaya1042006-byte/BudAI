import requests

URL = "http://localhost:3001/api/chat"


def ask_backend(message):

    try:

        response = requests.post(
            URL,
            json={"message": message},
            timeout=30
        )

        print("Status:", response.status_code)
        print("Raw Response:", response.text)

        try:
            data = response.json()
            print("JSON:", data)
            if "reply" in data and data["reply"]:
                return data["reply"]
            if "error" in data and data["error"]:
                err_str = str(data["error"])
                if "429" in err_str or "quota" in err_str.lower() or "resource_exhausted" in err_str.lower():
                    return "I reached my Gemini API rate limit for today. Please try again in a few moments or update your API key in backend/.env."
                return f"Backend error: {err_str}"
        except Exception:
            pass

        return "I'm sorry, I couldn't get a proper response from the backend."

    except requests.exceptions.ConnectionError:
        return "Backend server is not running. Please start the backend server."
    except Exception as e:
        return f"Backend connection error: {e}"
