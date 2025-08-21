from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, IPAddress
import os
from dotenv import load_dotenv

# Load .env for SECRET_KEY (CSRF protection)
load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-change-me")

class SensitiveForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=30)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6, max=128)])
    api_key = StringField("API Key", validators=[DataRequired(), Length(min=10, max=128)])
    ip_address = StringField("IP Address", validators=[DataRequired(), IPAddress(ipv4=True, message="Enter a valid IPv4 address")])
    submit = SubmitField("Submit")

@app.route("/", methods=["GET", "POST"])
def index():
    form = SensitiveForm()
    if form.validate_on_submit():
        data = {
            "username": form.username.data,
            "password_masked": "*" * len(form.password.data),
            "api_key_last4": form.api_key.data[-4:],
            "ip_address": form.ip_address.data,
        }
        return render_template("success.html", data=data)
    return render_template("form.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
