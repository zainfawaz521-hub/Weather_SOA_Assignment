from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

# Initializing the FastAPI application for the server service
app = FastAPI(title="Weather Server Service")

# Defining the expected JSON data structure using Pydantic
class WeatherData(BaseModel):
    temperatures: List[float]

# Creating the POST endpoint for weather calculations
@app.post("/calculate")
def calculate_weather_metrics(data: WeatherData):
    # Checking if the client sent exactly 5 temperature values
    if len(data.temperatures) != 5:
        return {"error": "Please provide exactly 5 temperature values."}
    
    # Extracting the list of temperatures
    temps = data.temperatures
    
    # Computing the required statistical metrics
    avg_temp = sum(temps) / len(temps)
    min_temp = min(temps)
    max_temp = max(temps)
    
    # Returning the computed data as a structured JSON response
    return {
        "status": "success",
        "calculations": {
            "average": round(avg_temp, 2),
            "minimum": min_temp,
            "maximum": max_temp
        }
    }