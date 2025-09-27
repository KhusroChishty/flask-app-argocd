from flask import Flask
import os
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")
redis_port = int(os.getenv("REDIS_PORT", 6379))
app_message = os.getenv("APP_MESSAGE", "Hello from Flask!")

cache = redis.Redis(host=redis_host, port=redis_port)

@app.route("/")
def home():
    count = cache.incr("hits")
    return f"{app_message} — This page has been visited {count} times."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)