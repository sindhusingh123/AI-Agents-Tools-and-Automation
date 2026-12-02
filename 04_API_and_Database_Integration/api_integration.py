# AI Agent using an External API

import requests

def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return None

def ai_agent(task):
    print("Understanding task...")

    if task == "get_information":
        print("Deciding to use API...")
        
        print("Calling external API...")
        data = fetch_data()

        print("Processing result...")

        if data:
            print("Title:", data["title"])
            print("Content:", data["body"])
        else:
            print("Unable to fetch data.")

        print("Task completed!")

ai_agent("get_information")
