import os
from sqlalchemy import *
from sqlalchemy.orm import *

Base = declarative_base()


class MovieModel(Base):
    __tablename__ = 'movies'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    year = Column(Integer)
    rating = Column(Float)


class SeriesModel(Base):
    __tablename__ = 'series'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    year = Column(Integer)
    seasons = Column(Integer)
    episodes = Column(Integer)


def init_db(db_path='sqlite:///data/imdb.db'):
    if 'sqlite:///' in db_path and '/' in db_path:
        real_path = db_path.split('sqlite:///')[-1]
        folder = os.path.dirname(real_path)
        if folder and not os.path.exists(folder):
            os.makedirs(folder)

    engine = create_engine(db_path)
    Base.metadata.create_all(engine)
    return engine

def save_to_db(engine, data_list):
    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        # Limpa tabelas antigas para evitar duplicatas simples neste exemplo
        session.query(MovieModel).delete()
        session.query(SeriesModel).delete()

        for item in data_list:
            if hasattr(item, 'rating'):  # É um filme
                obj = MovieModel(title=item.title, year=item.year, rating=item.rating)
                session.add(obj)
            elif hasattr(item, 'seasons'):  # É uma série
                obj = SeriesModel(title=item.title, year=item.year, seasons=item.seasons, episodes=item.episodes)
                session.add(obj)

        session.commit()
        print("Dados salvos no banco com sucesso.")
    except Exception as e:
        session.rollback()
        print(f"Erro ao salvar no banco: {e}")
    finally:
        session.close()