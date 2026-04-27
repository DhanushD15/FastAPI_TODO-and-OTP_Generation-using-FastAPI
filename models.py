from sqlalchemy import Column,Integer, LargeBinary,String,Boolean
from Databases import Base

class Todo(Base):
    __tablename__="todos"
    id=Column(Integer,primary_key=True,index=True,unique=True)
    title=Column(String,nullable=False)
    description=Column(String)
    completed=Column(Boolean, default=False)

class FileUpload(Base):
    __tablename__="Files"
    id=Column(Integer,primary_key=True, index=True)
    filename=Column(String,nullable=False)
    content=Column(LargeBinary,nullable=False)

class CSVData(Base):
    __tablename__="csv_data"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    age=Column(Integer)
    city=Column(String)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    password = Column(String)
    otp_secret = Column(String)  # 🔑 for 2FA




