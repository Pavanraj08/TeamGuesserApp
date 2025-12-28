import requests

# Fetch 10 questions. Using 'multiple' type to support shuffling answers as requested.
# Or 'boolean' if we want simple True/False.
# User mentioned "shuffle answers", so multiple choice is likely intended.
PARAMETERS = {
    "amount": 10,
    "type": "multiple", 
}

def get_data():
    response = requests.get("https://opentdb.com/api.php", params=PARAMETERS)
    response.raise_for_status()
    data = response.json()
    return data["results"]

question_data = get_data()
