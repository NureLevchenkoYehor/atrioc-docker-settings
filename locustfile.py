from locust import HttpUser, task, between

class AtriocUser(HttpUser):
    wait_time = between(1, 3)
    token = None

    def on_start(self):
        response = self.client.post("/auth/login", json={
            "login": "admin",
            "password": "admin123!" 
        })
        
        if response.status_code == 200:
            self.token = response.json().get("accessToken")
        else:
            print(f"Auth error: {response.status_code}, {response.text}")

    @task(2)
    def get_devices(self):
        headers = {}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        
        self.client.get("/devices?take=20&skip=0", headers=headers, name="/devices")

    @task(1)
    def get_device_models(self):
        headers = {}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        
        self.client.get("/device-models?take=100&skip=0", headers=headers, name="/device-models")