import requests
import os
import uuid
from dotenv import load_dotenv

load_dotenv()

class LLM:
	def __init__(self):
		self.auth_url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
		self.api_url = "https://gigachat.devices.sberbank.ru/api/v1/chat/completions"
		self.auth_key = os.getenv("GIGACHAT_AUTH_KEY")
		self.access_token = None
		self._get_access_token()
	
	def _get_access_token(self):
		headers = {
			'Content-Type': 'application/x-www-form-urlencoded',
			'Accept': 'application/json',
			'RqUID': str(uuid.uuid4()),
			'Authorization': f'Basic {self.auth_key}'
		}
		
		payload = {
			'scope': 'GIGACHAT_API_PERS'
		}

		response = requests.post(self.auth_url, headers=headers, data=payload, verify=False)
		data = response.json()
		
		if 'access_token' in data:
			self.access_token = data['access_token']

	
	def generate(self, prompt):
		if not self.access_token:
			self._get_access_token()
			
		headers = {
			'Authorization': f'Bearer {self.access_token}',
			'Content-Type': 'application/json',
		}

		payload = {
			"model": "GigaChat",
			"messages": [
				{"role": "user", "content": prompt}
			],
			"temperature": 0.7,
			"max_tokens": 500
		}

		response = requests.post(self.api_url, headers=headers, json=payload, verify=False)
		data = response.json()
		
		return data["choices"][0]["message"]["content"]
