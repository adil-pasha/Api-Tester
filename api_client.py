import requests
from config import BASE_URL

class APIClient:

    def request(self, method, endpoint, data=None):
        url = f"{BASE_URL}{endpoint}"

        if method == "GET":
            return requests.get(url)

        elif method == "POST":
            return requests.post(url, json=data)

        elif method == "PUT":
            return requests.put(url, json=data)

        elif method == "DELETE":
            return requests.delete(url)