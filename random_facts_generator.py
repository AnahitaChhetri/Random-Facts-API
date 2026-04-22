import requests

url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

def get_facts():
    facts=requests.get(url)
    if facts.status_code==200:
        data=facts.json()
        print(f"Did you know?: {data['text']}")

    else:
        print("Error retrieving fact! Try again.")

while True:
    user_input=input("Press 'enter' for a random fact, or press 'q' to quit!")
    if user_input=='q':
        print("Thank you for using the Random Fact Generator!")
        break
    else:
        get_facts()