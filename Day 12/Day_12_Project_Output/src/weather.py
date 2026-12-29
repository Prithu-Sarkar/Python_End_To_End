import requests


def get_temperature(city: str) -> float:
    """Fetch the temperature of a city from a weather API."""
    response = requests.get(
        "https://api.example.com/weather",
        params={"city": city},
        timeout=5,
    )
    response.raise_for_status()
    return response.json()["temperature"]
