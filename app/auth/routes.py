from current_app.auth import bp
from flask import render_template, flash, redirect, url_for
from current_app.auth import bp
from current_app.auth.forms import LoginForm, RegistrationForm
from flask_login import current_user, login_user, logout_user
from current_app.models import User