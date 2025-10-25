from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def home():
    greetings = [
        "अरे यार, आ गया?",
        "हाय भाई, क्या हाल है?",
        "कहाँ से आ रहा है?"
    ]
    return random.choice(greetings)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
