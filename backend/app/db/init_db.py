from app.db.database import engine
from app.db.base import Base
from app.models import Transaction
from app.models import Portfolio
from app.models import Asset


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully!")