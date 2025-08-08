from flask import Flask
from views import main_views 
from views import chat_views

app = Flask(__name__)

# Blueprint 등록
app.register_blueprint(main_views.bp)
app.register_blueprint(chat_views.bp)


if __name__ == "__main__":
    app.run(debug=True)
