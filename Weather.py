from Fetch import fetch

weather_schema = {
    "name" : "get_weather_forecast",
    "description" : "Gets user latitude, longitude, and timezone which is then used to call a weather api to get a weekly forecast",
    "parameters" : {},
    "required" : []
}

async def get_weather_forecast() -> dict:

    # get the location for the weather api
    response = await fetch("http://ip-api.com/json/")

    # print(json.dumps(response, indent=2))

    lat = response["lat"]
    lon = response["lon"]
    timezone = response["timezone"]

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,rain,wind_speed_10m&timezone={timezone}"

    weather_response = await fetch(weather_url)

    return weather_response