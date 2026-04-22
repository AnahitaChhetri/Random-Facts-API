import requests

url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

def get_facts():
    random_fact=requests.get(url)
    if random_fact.status_code==200:
        data=random_fact.json()
        print(f"Did you know?{data['text']}")
    else:
        print("Error! Error :0! Please try again :(")
    
while True:
    user_response=input("Press 'enter' to get a random fact, or press 'q' to quit!: ").lower()

    if user_response=="q":
        print("Thank you for using this app! Hope to see you again! :)")
        break
    else:
        get_facts()