from src.modelo.album import Album, Medio
from src.modelo.cancion import Cancion
from src.modelo.interprete import Interprete
from src.modelo.declarative_base import engine, Base, session


class Coleccion():
    def __init__(self):
        Base.metadata.create_all(engine)

    def agregar_album(self, titulo, ano, descripcion, medio):
        busquedad = session.query(Album).filter(Album.titulo == titulo).all()
        if len(busquedad) == 0:
            album = Album(titulo=titulo, ano=ano, descripcion=descripcion, medio=medio)
            session.add(album)
            session.commit()
            return True
        else:
            return False

    def editarl_album(self, album_id, titulo, ano, descripcion, medio):
        busqueda = session.query(Album).filter(Album.titulo == titulo, Album.id != album_id).all()
        if len(busqueda) == 0:
            album = session.query(Album).filter(Album.id == album_id).first()
            album.titulo = titulo
            album.ano = ano
            album.descripcion = descripcion
            album.medio = medio
            session.commit()
            return True
        else:
            return False

    def eliminar_album(self, album_id):
        album = session.get(Album, album_id)
        if album:
            session.delete(album)
            session.commit()
            return True
        return False

    def dar_album_por_id(self, album_id):
        return session.query(Album).get(album_id).__dict__

    # def dar_album_por_id(self, album_id):
    #     album = session.get(Album, album_id)
    #     if album:
    #         return {
    #             "id": album.id,
    #             "titulo": album.titulo,
    #             "ano": album.ano,
    #             "descripcion": album.descripcion,
    #             "medio": album.medio
    #         }
    #     return None
