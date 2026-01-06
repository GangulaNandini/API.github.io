import requests
from tabulate import tabulate


def weather_api_example():
    print("\n--- Weather API Example ---")
    url_weather = (
        "https://api.openweathermap.org/data/2.5/weather?q=India&units=metric&appid=d87918804295987727af4fb06a19ab50"
    )

    try:
        response = requests.get(url_weather, timeout=10)
        response.raise_for_status()
        data = response.json()

        weather_info = {
            "City": data["name"],
            "Temperature (°C)": data["main"]["temp"],
            "Feels Like (°C)": data["main"]["feels_like"],
            "Humidity (%)": data["main"]["humidity"],
            "Weather": data["weather"][0]["description"].title(),
        }

        print(tabulate(weather_info.items(), headers=["Field", "Value"]))

    except requests.exceptions.RequestException as error:
        print("Error fetching Weather API:", error)


def remote_api_example():
    print("\n--- Remote API Examples ---")

    # Agify API
    url_age = "https://api.agify.io?name=michael"
    try:
        response = requests.get(url_age, timeout=10)
        response.raise_for_status()
        data = response.json()
        print("\nAgify API Response:")
        print(tabulate(data.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as error:
        print("Error fetching Agify API:", error)

    # CoinGecko API
    url_crypto = (
        "https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-VeQ6vkNkmZyBpegUGbe9YM4c"
    )
    try:
        response = requests.get(url_crypto, timeout=10)
        response.raise_for_status()
        crypto_data = response.json()
        print("\nCoinGecko API Response:")
        print(
            tabulate(
                crypto_data["bitcoin"].items(),
                headers=["Currency", "Price"],
            )
        )
    except requests.exceptions.RequestException as error:
        print("Error fetching CoinGecko API:", error)

    # COVID-19 API
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid, timeout=10)
        response.raise_for_status()
        covid_data = response.json()
        print(
            f"\nCOVID-19 Global Cases: {covid_data['cases']:,}, "
            f"Deaths: {covid_data['deaths']:,}"
        )
    except requests.exceptions.RequestException as error:
        print("Error fetching COVID-19 API:", error)


def api_from_command_line():
    try:
        post_id = int(input("Enter a post ID (1-100): "))
        url = (
            "https://jsonplaceholder.typicode.com/posts/"
            f"{post_id}"
        )
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        post = response.json()
        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"]))
    except ValueError:
        print("Invalid input. Please enter a number.")
    except requests.exceptions.RequestException as error:
        print("Error fetching post:", error)


def api_limits_example():
    print("\n--- API Limits Example ---")
    max_requests_per_minute = 5
    current_requests = 3

    print(
        f"Max requests allowed per minute: "
        f"{max_requests_per_minute}"
    )

    if current_requests < max_requests_per_minute:
        print("You can make more requests.")
    else:
        print("Request limit reached. Please wait.")


def api_for_js_spa():
    print("\n--- API in JavaScript SPA ---")

    html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>
    <h2>Bitcoin Price in USD</h2>
    <div id="price">Loading...</div>

    <script>
        fetch(
            'https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-VeQ6vkNkmZyBpegUGbe9YM4c'
        )
            .then(response => response.json())
            .then(data => {
                document.getElementById('price').innerText =
                    'Bitcoin Price USD: ' + data.bitcoin.usd;
            })
            .catch(error => {
                document.getElementById('price').innerText =
                    'Error fetching data';
                console.error(error);
            });
    </script>
</body>
</html>
"""

    with open("spa_api_demo.html", "w", encoding="utf-8") as file:
        file.write(html_content)

    print("SPA demo HTML file created: spa_api_demo.html")


if __name__ == "__main__":
    print("\n===== ENHANCED REAL-TIME API INTEGRATION DEMO =====")
    weather_api_example()   # ✅ ADD THIS
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    print("\n===== DEMO COMPLETED =====")
