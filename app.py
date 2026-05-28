import os
from flask import Flask, send_from_directory, send_file

app = Flask(__name__, static_folder="static")

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve(path):
    static_dir = os.path.join(app.root_path, "static")
    file_path = os.path.join(static_dir, path)

    # Serve exact file if it exists
    if path and os.path.isfile(file_path):
        return send_from_directory(static_dir, path)

    # Serve assets (CSS, JS, images) directly
    if path.startswith("assets/"):
        return send_from_directory(static_dir, path)

    # For all other routes, serve index.html (client-side routing)
    return send_file(os.path.join(static_dir, "index.html"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
