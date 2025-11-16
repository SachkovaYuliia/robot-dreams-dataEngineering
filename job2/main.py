import os
from flask import Flask, request
from flask import typing as flask_typing
from dotenv import load_dotenv
load_dotenv()

from job2.bll.json_to_avro import save_json_to_avro

app = Flask(__name__)


@app.post("/")
def main() -> flask_typing.ResponseReturnValue:
    """
    POST JSON body example:
    {
        "raw_dir": "/path/to/raw",
        "stg_dir": "/path/to/stg"
    }
    """
    if not request.json:
        return {"error": "JSON body required"}, 400

    raw_dir = request.json.get("raw_dir")
    stg_dir = request.json.get("stg_dir")

    if not raw_dir or not stg_dir:
        return {"error": "raw_dir and stg_dir are required"}, 400

    try:
        save_json_to_avro(raw_dir=raw_dir, stg_dir=stg_dir)
    except Exception as e:
        return {"error": str(e)}, 500

    return {"message": "Job2 completed"}, 201


if __name__ == "__main__":
    app.run(debug=True, port=8082)
