from sqlalchemy import create_engine , text,Column,Integer,String
from sqlalchemy.orm import declarative_base,sessionmaker

engine=create_engine('sqlite:///Info.db')

Session=sessionmaker(bind=engine)

sessionlocal=Session()

sessionlocal.execute((text('SELECT 1')))

Base=declarative_base()

class User(Base):
    __tablename__='users'
    id = Column(Integer,primary_key=True)
    name=Column(String,unique=True)#unique
    age=Column(Integer)

Base.metadata.create_all(engine)

# user1=User(name='alireza',age=24)
# user2=User(name='mamad',age=38)

# sessionlocal.add(user1)
# sessionlocal.add(user2)
# sessionlocal.commit()

#select all rows
# users=sessionlocal.query(User).all()

# for user in users:
#     print(f'name : {user.name} \n age : {user.age}')
#     print('*' *30)

#select where

# user=sessionlocal.query(User).filter_by(age=24).first()
# print(f'name : {user.name} age : {user.age} ')

# user=sessionlocal.query(User).filter(User.id==1).first()
# user2=sessionlocal.get(User,2)#METHOD by id just 
# print(f'name : {user.name} age : {user.age}')
# print(f'name : {user2.name} age : {user2.age}')


#deleteeeeeeeeeeeeeeeeeeeeeeeeeeeee
# user=sessionlocal.get(User,1)
# sessionlocal.delete(user)
# sessionlocal.commit()

#update

user2=sessionlocal.query(User).filter(User.age==38).first()
user2.age=19
sessionlocal.commit()