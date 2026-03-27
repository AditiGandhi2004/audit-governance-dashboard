import pandas as pd
from flask import Flask, request, redirect, url_for, render_template_string
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user

import dash
from dash import dcc, html
import plotly.express as px

# Flask setup
server = Flask(__name__)
server.secret_key = "secret123"

login_manager = LoginManager()
login_manager.init_app(server)

# Dummy user
class User(UserMixin):
    def __init__(self, id):
        self.id = id

@login_manager.user_loader
def load_user(user_id):
    return User(user_id)

# Login page
@server.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "admin":
            user = User(1)
            login_user(user)
            return redirect("/dashboard")
    return render_template_string("""
        <form method="post">
            <input name="username" placeholder="username"/>
            <input name="password" type="password" placeholder="password"/>
            <button type="submit">Login</button>
        </form>
    """)

@server.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/")

# Dash app
app = dash.Dash(__name__, server=server, url_base_pathname='/dashboard/')

audit = pd.read_csv("../data/audit_logs.csv")

fig = px.pie(audit, names="status")

app.layout = html.Div([
    html.H1("Audit Dashboard"),
    dcc.Graph(figure=fig),
    html.A("Logout", href="/logout")
])

if __name__ == "__main__":
    app.run(debug=True)
