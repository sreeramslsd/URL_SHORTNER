from app import create_app
from app.models.database import init_db

app = create_app()

if __name__ == "__main__":
    init_db()  # Initialize the SQLite database tables before running
    app.run(debug=True, port=5000)
