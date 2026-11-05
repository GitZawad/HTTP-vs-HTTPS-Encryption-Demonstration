
import ssl
import threading

from flask import Flask, render_template, request
from werkzeug.serving import make_server

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Demonstration only: never use real credentials.
    protocol = request.scheme.upper()

    return render_template(
        "index.html",
        submitted=True,
        username=username,
        password=password,
        protocol=protocol
    )


def start_server(host, port, ssl_context=None):
    server = make_server(
        host,
        port,
        app,
        threaded=True,
        ssl_context=ssl_context
    )

    protocol = "HTTPS" if ssl_context else "HTTP"
    print(f"{protocol} server running at "
          f"{protocol.lower()}://localhost:{port}")

    server.serve_forever()


if __name__ == "__main__":

    # Configure HTTPS using a modern TLS context.
    tls_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    tls_context.minimum_version = ssl.TLSVersion.TLSv1_2

    tls_context.load_cert_chain(
        certfile="certificates/server.crt",
        keyfile="certificates/server.key"
    )

    # Start HTTP and HTTPS in separate threads.
    http_thread = threading.Thread(
        target=start_server,
        args=("127.0.0.1", 8080),
        daemon=True
    )

    https_thread = threading.Thread(
        target=start_server,
        args=("127.0.0.1", 8443, tls_context),
        daemon=True
    )

    http_thread.start()
    https_thread.start()

    print("\nHTTP vs HTTPS Demonstrator Started!")
    print("HTTP:  http://localhost:8080")
    print("HTTPS: https://localhost:8443")
    print("\nPress CTRL+C to stop the application.")

    try:
        http_thread.join()
        https_thread.join()
    except KeyboardInterrupt:
        print("\nShutting down...")
