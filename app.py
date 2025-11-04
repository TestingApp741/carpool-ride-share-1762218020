from flask import Flask, jsonify, send_from_directory, request
from pathlib import Path
import argparse
import os
import socket
import random

app = Flask(__name__)


@app.route("/")
def serve_smoke_test():
    base_dir = Path(__file__).resolve().parent
    return send_from_directory(base_dir, "test_index.html")


@app.route("/api/health")
def health_check():
    return jsonify({"status": "ok"})


def find_free_port():
    # Try to find a free port by binding to port 0
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]


def get_port_from_env_or_arg(args_port: int | None) -> int:
    # Priority: CLI arg > PREVIEW_SERVER_PORT env > PORT env > random free port
    if args_port is not None:
        return args_port
    for env_var in ("PREVIEW_SERVER_PORT", "PORT"):
        port_str = os.getenv(env_var)
        if port_str and port_str.isdigit():
            return int(port_str)
    return find_free_port()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Carpool API Flask server.")
    parser.add_argument(
        "--host",
        type=str,
        default="127.0.0.1",
        help="Host IP to listen on (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=None,
        help="Port number to listen on (overrides environment variables)",
    )
    args = parser.parse_args()

    port = get_port_from_env_or_arg(args.port)

    app.run(host=args.host, port=port, debug=True)