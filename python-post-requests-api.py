import requests
import json

# API endpoint and payload for POST request
url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "title": "API Challenge Day 9",
    "body": "Learning how POST requests work",
    "userId": 1
}


#create a session object
session = requests.Session()

# Set the content-type header to application/json for all requests in the session
session.headers.update({'Content-Type' : 'application/json'})

# posting to API endpoint, storing and neatly printing response
posting = session.post(url,json=payload,timeout=5)
working = json.dumps(posting.json(), indent=4)

#print status code and formatted response
print(posting.status_code)
print(working)
