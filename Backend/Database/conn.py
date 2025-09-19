from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager

engine=create_engine('sqlite:///jstock.db') #, echo=True) # Uncomment this to enable Engine Logs

@contextmanager
def sessionBuilder():
    try:
        session=sessionmaker(bind=engine)()
        yield session
    except:
        session.rollback()
        raise
    else:
        session.commit()
    finally:
        session.close()