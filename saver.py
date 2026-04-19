import os
import json
from datetime import datetime

def save_json(url, content):
    os.makedirs("data", exist_ok=True)

    file_name = url.replace("https://","").replace("/","_")
    path = (f"data/{file_name}.json")

    data = {
        "url": url,
        "content": content,
        "timestamp": datetime.now().isoformat()
    }

    with open(path, "w") as f:
         json.dump(data, f, indent=2)