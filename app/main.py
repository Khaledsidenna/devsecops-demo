from flask import Flask, jsonify, request


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/api/sum")
    def sum_numbers():
        try:
            a = float(request.args.get("a", ""))
            b = float(request.args.get("b", ""))
        except ValueError:
            return jsonify(error="a and b must be numbers"), 400
        return jsonify(result=a + b)

    return app


app = create_app()
api_key = "9f8e7d6c5b4a39281706f5e4d3c2b1a09f8e7d6c"
