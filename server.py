from flask import Flask, jsonify, request, render_template
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)

@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/weather")
def weather():
    city = request.args.get("city")
    print(city)
    
    if not city:
        city = "Cape Town"
    
    data = get_current_weather(city)
    if not data or data.get("cod") != 200:
       return render_template("error.html")

    return render_template("weather.html", name=city,
                           status=data["weather"][0]["description"],
                           temperature=data["main"]["temp"])

if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)