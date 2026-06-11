from sqlalchemy.orm import relationship , declarative_base,sessionmaker
from sqlalchemy import Column , String , Integer ,create_engine,ForeignKey , text

engine=create_engine('sqlite:///USER_POST.db')

Session=sessionmaker(bind=engine)

sessionlocal=Session()

sessionlocal.execute((text('SELECT 1')))

Base=declarative_base()

class User(Base):
    __tablename__='users'
    id=Column(Integer,primary_key=True)
    name=Column(String)
    age=Column(Integer)
    posts=relationship('Post',back_populates='users')

class Post(Base):
    tablename='posts'
    id=Column(Integer,primary_key=True)
    title=Column(String)

    user_id=Column(Integer,ForeignKey('users.id'))
    users=relationship('User',back_populates='posts')

Base.metadata.create_all(engine)

# user1=User(name='alireza',age=20)
# user2=User(name='Amin', age=34)
# sessionlocal.add_all([user1,user2])
# sessionlocal.commit()

# post1=Post(title='Hello',user_id=1)
# post2=Post(title='good luck',user_id=2)
# sessionlocal.add_all([post1,post2])
# sessionlocal.commit()