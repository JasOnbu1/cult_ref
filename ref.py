import uuid
import random
import requests
import threading

class WhitelistManager:
    def __init__(self):
        self.base_url = "https://api.getwaitlist.com/api/v1/signup"
        self.email_domains = [
            "animoca.xyz",
            "mavmail.xyz",
            "wibucrypto.pro",
            "nodepayy.xyz",
        ]
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36"
        }

    def get_uuid(self):
        payload = {
            "location": "https://fomo.family/waitlist?ref_id=523LELM0N",
            "waitlist_id": "24484",
            "referrer": "523LELM0N",
            "widget_type": "WIDGET_1"
        }
        try:
            response = requests.post("https://api.getwaitlist.com/api/v1/widget_heartbeats", headers=self.headers, json=payload)
            data = response.json()
            uuid_value = data.get("uuid")
            print(f"UUID: {uuid_value}")
            return uuid_value
        except Exception as e:
            print(f"Request failed: {e}")
            return None

    def generate_random_email(self):
        """Generates a random email based on predefined domains."""
        random_email = f"{uuid.uuid4().hex[:8]}@{random.choice(self.email_domains)}"
        print(f"Generated email: {random_email}")
        return random_email

    def get_random_proxy(self):
        """Returns a predefined proxy for the request."""
        proxy = "http://294bd202b34acc12ddc2__cr:62481497e022aeb8@148.251.5.30:823"
        return {
            "http": proxy,
            "https": proxy
        }

    def register_whitelist(self):
        """Registers a user with a generated email, UUID, and proxy."""
        email = self.generate_random_email()
        proxy = self.get_random_proxy()
        uuid_value = self.get_uuid()

        if not uuid_value:
            print("Failed to get UUID. Skipping this registration.")
            return

        payload = {
            "waitlist_id": 24484,
            "referral_link": "https://fomo.family/waitlist?ref_id=523LELM0N",
            "heartbeat_uuid": uuid_value,
            "widget_type": "WIDGET_1",
            "email": email,
            "answers": [{"question_value": "What is your X/Twitter username? (optional)", "answer_value": ""}]
        }

        try:
            response = requests.post(self.base_url, json=payload, proxies=proxy, headers=self.headers)
            if response.status_code == 200:
                print("Signup successful!")
            else:
                print(f"Signup failed! Status Code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")

def run_threads():
    """Runs 10 threads for concurrent registration."""
    threads = []
    whitelist_manager = WhitelistManager()

    for _ in range(10):
        thread = threading.Thread(target=whitelist_manager.register_whitelist)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

# Execute threading function
if __name__ == "__main__":
    run_threads()
