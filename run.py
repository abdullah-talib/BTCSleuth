from app import create_app
import os

app = create_app()

if __name__ == '__main__':
    # Debug mode exposes the Werkzeug console (remote code execution).
    # Keep it off unless FLASK_DEBUG=1 is set for local development.
    debug = os.environ.get('FLASK_DEBUG', '0') == '1'
    host = os.environ.get('HOST', '127.0.0.1')
    app.run(host=host, port=int(os.environ.get('PORT', 5000)), debug=debug)
