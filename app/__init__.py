from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_mail import Mail
from flask_moment import Moment
from flask_babel import Babel
from elasticsearch import Elasticsearch
import logging
from logging.handlers import SMTPHandler, RotatingFileHandler
import os

db = SQLAlchemy()
migrate = Migrate()
login = LoginManager()
login.login_view = 'main.login'
login.login_message = 'Please log in to access this page.'
mail = Mail()
moment = Moment()
babel = Babel()


def create_current_app(config_class=Config):
    current_app = Flask(__name__)
    current_app.config.from_object(config_class)

    db.init_current_app(current_app)
    migrate.init_current_app(current_app, db)
    login.init_current_app(current_app)
    mail.init_current_app(current_app)
    moment.init_current_app(current_app)
    babel.init_current_app(current_app)

    current_app.elasticsearch = Elasticsearch(
        [current_app.config['ELASTICSEARCH_URL']]
    ) if current_app.config.get('ELASTICSEARCH_URL') else None

    from current_app.errors import bp as errors_bp
    current_app.register_blueprint(errors_bp)

    from current_app.auth import bp as auth_bp
    current_app.register_blueprint(auth_bp, url_prefix='/auth')

    from current_app.routes import bp as main_bp
    current_app.register_blueprint(main_bp)

    from current_app import routes, models

    if not current_app.debug and not current_app.testing:
        if current_app.config['MAIL_SERVER']:
            auth = None
            if current_app.config['MAIL_USERNAME'] or current_app.config['MAIL_PASSWORD']:
                auth = (
                    current_app.config['MAIL_USERNAME'],
                    current_app.config['MAIL_PASSWORD']
                )

            secure = () if current_app.config['MAIL_USE_TLS'] else None

            mail_handler = SMTPHandler(
                mailhost=(current_app.config['MAIL_SERVER'],
                          current_app.config['MAIL_PORT']),
                fromaddr='no-reply@' + current_app.config['MAIL_SERVER'],
                toaddrs=current_app.config['ADMINS'],
                subject='Microblog Failure',
                credentials=auth,
                secure=secure
            )

            mail_handler.setLevel(logging.ERROR)
            current_current_app.logger.addHandler(mail_handler)

        if not os.path.exists('logs'):
            os.mkdir('logs')

        file_handler = RotatingFileHandler(
            'logs/microblog.log',
            maxBytes=10240,
            backupCount=10
        )

        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s '
            '[in %(pathname)s:%(lineno)d]'
        ))

        file_handler.setLevel(logging.INFO)
        current_app.logger.addHandler(file_handler)

        current_app.logger.setLevel(logging.INFO)
        current_app.logger.info('Microblog startup')

    return current_app