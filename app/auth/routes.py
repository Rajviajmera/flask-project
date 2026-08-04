from app.auth import bp
from flask import render_template, flash, redirect, url_for
from app.auth import bp
from app.auth.forms import LoginForm, RegistrationForm
from flask_login import current_user, login_user, logout_user
from app.models import User