from flask import Flask
from utils.database import db
from flask_migrate import Migrate
import os

app = Flask(__name__)

# Use DATABASE_URL if provided (Render provides DATABASE_URL for managed DBs)
database_url = os.environ.get('DATABASE_URL')
if database_url:
    # some providers (including Render) may provide URLs that start with "postgres://"
    # SQLAlchemy expects "postgresql://" for modern versions.
    if database_url.startswith('postgres://'):
        database_url = database_url.replace('postgres://', 'postgresql://', 1)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
else:
    # fallback to local sqlite file
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET_KEY', 'dev')

db.init_app(app)
migrate = Migrate(app, db)

print("Ruta absoluta de la base de datos:", os.path.abspath('db.sqlite3'))

from controllers.venta_controller import main_blueprint
app.register_blueprint(main_blueprint)


try:
    
    from init_db import init_data
except Exception:
    init_data = None

with app.app_context():
    db.create_all()

    if os.environ.get('INIT_DB', '0') == '1' and init_data:
        print('INIT_DB set: seeding database via init_db.init_data()')
        init_data()


if __name__ == "__main__":
    debug_mode = os.environ.get('FLASK_DEBUG', '0') == '1'
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=debug_mode)


    