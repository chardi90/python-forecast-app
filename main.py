'''Python Weather Forecast App using SheCodes API'''
from datetime import datetime
from rich import print
import requests


def display_forecast(city):
  '''Pulls forecast data from API to return current weather sentence.'''
  api_key = "a2t477eebb3f98daaa0d6cf85ob51907"
  api_url = f"https://api.shecodes.io/weather/v1/forecast?query={city}&key={api_key}&units=metric"
  api_response = requests.get(api_url, timeout=10)
  forecast_weather = api_response.json()
  # print(forecast_weather)
  forecasts = []
  today = datetime.today().date()
  for day in forecast_weather["daily"]:
    timestamp = day["time"]
    date = datetime.fromtimestamp(timestamp).date()
    if date == today:
      continue
    formatted_day = date.strftime("%A")
    celcius = day["temperature"]["day"]
    fahrenheit = get_fahrenheit(celcius)
    forecasts.append(f"[steel_blue bold]{formatted_day}:[/steel_blue bold] "
                     f"{round(celcius)}°C ({round(fahrenheit)}°F)")
  current_celcius = forecast_weather["daily"][0]["temperature"]["day"]
  current_fahrenheit = get_fahrenheit(current_celcius)
  weather = (
      f"\n[steel_blue]📍 Today in [bold magenta]{city}[/bold magenta]:[/steel_blue] "
      f"{round(current_celcius)}°C ({round(current_fahrenheit)}°F).\n")
  future_forecast = "[green bold]🌞 FORECAST:[/green bold]\n\n" + "\n".join(
      forecasts)
  return weather + "\n" + future_forecast


def get_fahrenheit(celcius):
  '''Converts celcius to fahrenheit.'''
  return celcius * 9 / 5 + 32


def credit():
  '''Footer coding credit'''
  return "\n[purple]This app was built by Clare Harding.[/purple]"


def welcome():
  '''Header welcome message'''
  return "[green bold]👋 Welcome to my weather app![/green bold]\n"


def rich_input(prompt_style, prompt_text):
  '''Prints a Rich-styled prompt and gets user input.'''
  print(f"[{prompt_style}]{prompt_text}[/{prompt_style}]", end=" ")
  return input()


print(welcome())
city_input = rich_input("bold steel_blue",
                        "Enter a city:").strip().capitalize()
if city_input:
  print(display_forecast(city_input))
  print(credit())
else:
  print("[red]Please enter a valid city name.[/red]")
