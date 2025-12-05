from app import app, db
from app.models.user import User
from app.models.data import DataSource, RawData, ProcessedData

with app.app_context():
    print('Users:', User.query.count())
    print('Sources:', DataSource.query.count())
    print('RawData:', RawData.query.count())
    print('ProcessedData:', ProcessedData.query.count())