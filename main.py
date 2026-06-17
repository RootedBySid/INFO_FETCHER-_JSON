import json 
import requests

username=input("Enter username  to search")

url=f"https://api.github.com/users/{username}"


def fetch_info(user):
    info=response.json()
    print(info["name"] )
    print(info["followers"] )
    print(info["public_repos"] )

try:
    response=requests.get(url)
except (requests.exceptions.ConnectionError ,requests.exceptions.Timeout):
    print("ERROR:EITHER NO INTERNET OR TIMEOUT")
else:
    if response.status_code==200:
        fetch_info(username)
    else:
        print("user not found")        
    