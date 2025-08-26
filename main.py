import requests
from twilio.rest import Client

account_sid = 'ACd0500f93599d0957027eb8aba0296197'
auth_token = '9d874e157717ab58d416b2f9a44265ee'

api_key = "44cdb32e80f3d08fbb40bd5c58a82d79"

MY_LAT = 49.4737056 # Your latitude
MY_LONG = 11.112419 # Your longitude

parameter = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": api_key,
    "cnt": 4,
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast", params=parameter)
print(response.status_code)
data = response.json()
will_rain = False
for hour_data in data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) > 700:
        will_rain = True

if will_rain:

    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body="It will be raining so bring an umbrella.",
        from_='whatsapp:+14155238886',
        to='whatsapp:+491636978878'
    )




