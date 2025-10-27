import os
from flask import Flask, jsonify, request
from flask_cors import CORS

from .extensions import db, migrate, bycrypt, jwt


def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    
    # --- CONFIGURATION --- #
    # set default config
    app.config.from_mapping(
        SECRET_KEY='dev',
        
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{os.path.join(app.instance_path, 'app.sqlite')}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,

        JWT_SECRET_KEY='super-secret-jwt-key'
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)
    
    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # --- Blueprints --- #
    #ex: from . import routes
    #ex: from . import models 

    # simple hello test page
    @app.route('/hello')
    def hello():
        return 'Hello, World!'
    
    return app
