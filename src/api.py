import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

'''respond=requests.get(url)
print(respond.json())
'''

data={
    "id": 1,
    "title": "Updated Title",
    "body": "Updated Body",
    "userId": 1}
respond=requests.put(url,json=data )
print(respond.status_code)
print(respond.json())




