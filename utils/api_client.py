import requests
import allure
from typing import Dict, Any, Optional
from config.config import config

class APIClient:
    def __init__(self):
        self.base_url = config.BASE_URL
        self.timeout = config.API_TIMEOUT
        self.session = requests.Session()
        
    @allure.step("GET request to {endpoint}")
    def get(self, endpoint: str, params: Optional[Dict] = None, headers: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"Making GET request to {url}"):
            response = self.session.get(url, params=params, headers=headers, timeout=self.timeout)
            self._log_request_response(response)
            return response
    
    @allure.step("POST request to {endpoint}")
    def post(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None, headers: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"Making POST request to {url}"):
            response = self.session.post(url, data=data, json=json, headers=headers, timeout=self.timeout)
            self._log_request_response(response)
            return response
    
    @allure.step("PUT request to {endpoint}")
    def put(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None, headers: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"Making PUT request to {url}"):
            response = self.session.put(url, data=data, json=json, headers=headers, timeout=self.timeout)
            self._log_request_response(response)
            return response
    
    @allure.step("DELETE request to {endpoint}")
    def delete(self, endpoint: str, headers: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"Making DELETE request to {url}"):
            response = self.session.delete(url, headers=headers, timeout=self.timeout)
            self._log_request_response(response)
            return response
    
    def _log_request_response(self, response: requests.Response):
        allure.attach(f"{response.request.method} {response.url}", "Request URL", allure.attachment_type.TEXT)
        allure.attach(str(response.status_code), "Status Code", allure.attachment_type.TEXT)
        if response.request.body:
            allure.attach(str(response.request.body), "Request Body", allure.attachment_type.JSON)
        allure.attach(response.text, "Response Body", allure.attachment_type.JSON)