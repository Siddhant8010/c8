from flask import Flask, request, render_template
import firebase_admin
from firebase_admin import credentials, auth

app = Flask(__name__)

# Firebase initialization
cred = credentials.Certificate("firebase-key.json")
firebase_admin.initialize_app(cred)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():

    email = request.form['email']
    password = request.form['password']

    try:
        user = auth.create_user(
            email=email,
            password=password
        )

        return f"User Created Successfully: {user.uid}"

    except Exception as e:
        return str(e)

@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']

    try:
        user = auth.get_user_by_email(email)
        return f"User Verified Successfully: {user.email}"

    except:
        return "User Not Found"

if __name__ == '__main__':
    app.run(debug=True)