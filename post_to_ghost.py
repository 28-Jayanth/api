import jwt
import requests
import json
from datetime import datetime, timedelta

GHOST_URL = "http://localhost:2368"

ADMIN_API_KEY = "68e47d471990e01a9cc49eb5:7de3c60dff9dcecd0e32d3e2b8476c3f2aa8931a06b1ff05c873b371e458518b"


try:
    key_id, secret = ADMIN_API_KEY.split(':')
except ValueError:
    print("Error")
    exit()

payload = {
    'iat': int(datetime.now().timestamp()),
    'exp': int((datetime.now() + timedelta(minutes=5)).timestamp()), 
    'aud': '/admin/' 
}


token = jwt.encode(
    payload,
    bytes.fromhex(secret),
    algorithm='HS256',
    headers={'kid': key_id}
)


#Blog Post
post_title = "My First Post from Python!"
post_content_html = """
<h1>Hello from a Python Script!</h1>
<p>This is a test post sent directly to the Ghost Admin API.</p>
"""


#API Request
post_creation_url = f"{GHOST_URL}/ghost/api/admin/posts/"


headers = {
    'Authorization': f'Ghost {token}'
}


body = {
    "posts": [{
        "title": post_title,
        "html": post_content_html,
        "status": "published",  
        "tags": ["python", "api-test"] 
    }]
}

# POST
try:
    response = requests.post(post_creation_url, json=body, headers=headers)
    response.raise_for_status()  

    print("Success! Post has been created.")

except requests.exceptions.HTTPError as err:
    print(f"HTTP Error: {err}")
    print(f"Response Content: {err.response.text}")
except requests.exceptions.RequestException as err:
    print(f"Request Error: {err}")