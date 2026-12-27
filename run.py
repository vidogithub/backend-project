import os
from backend_app import create_app

app = create_app(os.environ.get("APP_CONFIG_NAME", "development"))

if __name__ == "__main__":
    app.run(port=5000)