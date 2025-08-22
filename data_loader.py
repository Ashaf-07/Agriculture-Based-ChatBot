# data_loader.py

import pandas as pd

weather_df = pd.read_csv("weather.csv") 

def search_data(query):
    """
    Returns insights from the weather dataset based on keywords in the query.
    You can expand this with more intelligent matching or ML.
    """
    query = query.lower()

    if "rain" in query:
        avg_rain = weather_df["Rainfall"].mean()
        return f"Average rainfall is {avg_rain:.2f} mm."
    
    elif "temperature" in query or "temp" in query:
        max_temp = weather_df["MaxTemp"].mean()
        min_temp = weather_df["MinTemp"].mean()
        return f"Average Max Temp: {max_temp:.1f}°C, Min Temp: {min_temp:.1f}°C."

    elif "humidity" in query:
        avg_humidity = weather_df["Humidity3pm"].mean()
        return f"Average humidity at 3PM is {avg_humidity:.1f}%."

    elif "pressure" in query:
        pressure = weather_df["Pressure3pm"].mean()
        return f"Average pressure at 3PM is {pressure:.1f} hPa."

    elif "wind" in query:
        wind_speed = weather_df["WindSpeed3pm"].mean()
        return f"Average wind speed at 3PM is {wind_speed:.1f} km/h."

    else:
        return "Sorry, I couldn't find relevant weather data for your question."
