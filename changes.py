from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

# Same model definition
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(50))

# Reconnect to the same DB
engine = create_engine('sqlite:///nyagol.db')
Session = sessionmaker(bind=engine)
session = Session()

# Add new users
user1 = User(name="Alice", email="alice@mail.com")
user2 = User(name="Bob", email="bob@mail.com")
user3 = User(name="Onyoso", email="onyoso@mail.com")
session.add_all([user1, user2, user3])
session.commit()

# Print all users
users = session.query(User).all()
for user in users:
    print(user.id, user.name, user.email)
