from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = "users"


    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(50))

engine = create_engine('sqlite:///nyagol.db')
Base.metadata.create_all(engine)


Session = sessionmaker(bind=engine)
session = Session()

#Add User
new_user = User(name="Nyagol", email="nyagol@mail.com")
session.add(new_user)
session.commit()