import requests
import json

def send_weather_data():
    # Target URL pointing to the local FastAPI Server endpoint
    url = "http://127.0.0.1:8000/calculate"
    
    # JSON payload containing exactly 5 different weather temperatures
    payload = {
        "temperatures": [23.5, 30.2, 18.0, 40.5, 33.1]
    }
    
    # Setting up the content-type header for JSON communication
    headers = {
        "Content-Type": "application/json"
    }
    
    print("Sending data payload to the Weather Server Service...")
    print(f"Sent Payload:\n{json.dumps(payload, indent=4)}")
    
    try:
        # Performing the HTTP POST request to transmit the data
        response = requests.post(url, json=payload, headers=headers)
        
        # Checking if the server responded with a successful status code
        if response.status_code == 200:
            print("\n--- JSON Response Received From Server ---")
            print(json.dumps(response.json(), indent=4))
        else:
            print(f"Connection failed. Server returned status code: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("\nError: Unable to connect to the Server Service.")
        print("Please verify that the FastAPI Server is actively running on port 8000!")

if __name__ == "__main__":
    # Executing the client data transmission function
    send_weather_data()