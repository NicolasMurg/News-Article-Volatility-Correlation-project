#Requests Library
import requests
import numpy as np
response = requests.get("http://api.github.com")
response = requests.get("{Link to the website}")
"""
requests.get() asks the website within the parameters to send something to your laptop, and python will store it in
the response variable. and it stores a "Response Object" it contains everything the server has sent

"""
response.status_code #did the request work/return anything?
response.text #formats the reponse as a text in the form of a json or html
response.json() #Response gets converted to a python dictionary if it's in json format
response.headers #metadata about the response
response.url #final url request called

response = requests.get("http://api.github.com", timeout = 20) #Tells it to stop if the server fails to send info

"""
Below is what each status code from response.status_code means if returned.

|  Code | Meaning                                  |
| ----: | ---------------------------------------- |
| `200` | Success                                  |
| `201` | Successfully created something           |
| `400` | Your request was malformed               |
| `401` | Missing or invalid API key/login         |
| `403` | You are not allowed to access it         |
| `404` | URL or endpoint not found                |
| `429` | Too many requests; you were rate-limited |
| `500` | The website/API server has an error      |

"""

# consider: https://api.example.com/news?symbol=NVDA&limit=10
"""
It has different parts

https://                      which is the protocol
api.example.com               the website/server
/news                         endpoint/path
?symbol=NVDA&limit=10         query parameters

Instead of manually building the query parameters we can use
a dictionary called params
"""

url = "https://api.example.com/news"
params = {
    "symbol": "NVDA",
    "limit": 10
}

response = requests.get(url,params=params,timeout=20)
print(response.url)


#Most APIs return JSON which is formatted as such
{
    "symbol":"NVDA",
    "price": 185.42,
    "volume":30291000
}
#In Python it has the same format as a dictionary
#So we can ask the requests library to turn our response object
#Which is typically a JSON file, into a dictionary using

data = response.json()
#This will convert the json into a python dictionary

"""
| Method          | Meaning          | Common use                    |
| --------------- | ---------------- | ----------------------------- |
| `GET`           | Retrieve data    | Prices, news, webpages        |
| `POST`          | Send/create data | Submit forms, create accounts |
| `PUT` / `PATCH` | Update data      | Edit stored data              |
| `DELETE`        | Remove data      | Delete an item through an API |


"""

# Numpy library

a_Array = np.array([1,2,3]) # This is an array object it behaves similarly to a list except u can conduct math operations
A_list = [1,2,3] #Normal python list
"""
If you were to conduct a operation on a_Array like
a_Array * 2
it would double all the values inside
while,
A_list * 2
would produce a list with "A_list" iterated twice
"""

# there are also some array functions 
np.mean(a_Array)
np.std(a_Array)
np.min(a_Array)
np.max(a_Array)
np.sum(a_Array)
len(a_Array)
np.sqrt(a_Array)
np.log(a_Array)
np.abs(a_Array)
np.where(condition, If the condition Is true apply, Or Else apply From a_Array)
np.corrcoef(a_Array)
a_Array.shape
#(3,) 3 values and a 1 dimensional array

