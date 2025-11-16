"""
HTTP controller for Job1 (extract sales data into raw layer).
"""

import os
from flask import Flask, request
from flask import typing as flask_typing
from dotenv import load_dotenv
from job1.bll.sales_api import save_sales_to_local_disk
load_dotenv()

AUTH_TOKEN = os.getenv("AUTH_TOKEN")
if not AUTH_TOKEN:
    raise RuntimeError("AUTH_TOKEN environment variable is not set")

app = Flask(__name__)

@app.post("/")
def main() -> flask_typing.ResponseReturnValue:
    """
    POST body example:
    {
        "date": "2022-08-09",
        "raw_dir": "D:/path/to/raw/sales/2022-08-09"
    }
    """
    try:
        if not request.json:
            return {"error": "JSON body required"}, 400

        date = request.json.get("date")
        raw_dir = request.json.get("raw_dir")

        if not date or not raw_dir:
            return {"error": "date and raw_dir are required"}, 400

        print("AUTH_TOKEN:", AUTH_TOKEN)
        print("Saving to raw_dir:", raw_dir)

        save_sales_to_local_disk(
            date=date,
            raw_dir=raw_dir,
        )


        return {"message": "Job1 completed"}, 201

    except Exception as e:
        print("ERROR in Job1:", e)
        return {"error": str(e)}, 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=8081)
