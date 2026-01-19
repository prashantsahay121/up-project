# from fastapi import FastAPI

# app = FastAPI()

# users=[]

# @app.get("/")
# def home():
#     return {"message": "API working proper"}

# @app.post("/users")
# def create_user(user:dict):
#     users.append(user)
#     return {"message":"User added","data":user}

# @app.get("/users")
# def get_users():
#     return users


# @app.put("/users/{user_id}")
# def update_user(user_id:int,new_user:dict):
#     if user_id<len(users):
#         users[user_id]=new_user
#         return {"message":"User updated","data":new_user}
#     return {"error":"User not found"}


# @app.delete("/users/{user_id}")
# def delete_user(user_id:int):
#     if user_id < len(users):
#         deleted=users.pop(user_id)
#         return {"message":"User deleted","data":deleted}
#     return {"error":"User not Found"}



from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Artist, Album, Song
from schemas import *

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- ARTIST CRUD ----------------

@app.post("/artists", response_model=ArtistResponse)
def create_artist(artist: ArtistCreate, db:Session=Depends(get_db)):
    obj = Artist(**artist.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@app.get("/artists", response_model=list[ArtistResponse])
def get_artists(db:Session=Depends(get_db)):
    return db.query(Artist).all()

@app.put("/artists/{id}", response_model=ArtistResponse)
def update_artist(id:int, artist:ArtistCreate, db:Session=Depends(get_db)):
    obj=db.query(Artist).filter(Artist.id==id).first()
    obj.name=artist.name
    obj.country=artist.country
    db.commit()
    db.refresh(obj)
    return obj

@app.delete("/artists/{id}")
def delete_artist(id:int, db:Session=Depends(get_db)):
    obj=db.query(Artist).filter(Artist.id==id).first()
    db.delete(obj)
    db.commit()
    return {"message":"Deleted"}


# ---------------- ALBUM CRUD ----------------

@app.post("/albums", response_model=AlbumResponse)
def create_album(album:AlbumCreate, db:Session=Depends(get_db)):
    obj=Album(**album.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@app.get("/albums", response_model=list[AlbumResponse])
def get_albums(db:Session=Depends(get_db)):
    return db.query(Album).all()


# ---------------- SONG CRUD ----------------

@app.post("/songs", response_model=SongResponse)
def create_song(song:SongCreate, db:Session=Depends(get_db)):
    obj=Song(**song.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@app.get("/songs", response_model=list[SongResponse])
def get_songs(db:Session=Depends(get_db)):
    return db.query(Song).all()


# ---------------- RELATIONSHIP APIs ----------------

@app.get("/artists-with-albums", response_model=list[ArtistResponse])
def artists_with_albums(db:Session=Depends(get_db)):
    return db.query(Artist).all()

@app.get("/albums-with-songs", response_model=list[AlbumResponse])
def albums_with_songs(db:Session=Depends(get_db)):
    return db.query(Album).all()


# ---------------- JOIN QUERY ----------------

@app.get("/songs-with-album-artist")
def song_album_artist(db:Session=Depends(get_db)):
    data=db.query(Song,Album,Artist)\
        .join(Album,Song.album_id==Album.id)\
        .join(Artist,Album.artist_id==Artist.id).all()

    return [
        {"song":s.title,"album":a.title,"artist":ar.name}
        for s,a,ar in data
    ]


# ---------------- SEARCH / FILTER / PAGINATION ----------------

@app.get("/artists/search", response_model=list[ArtistResponse])
def search_artist(name:str, db:Session=Depends(get_db)):
    return db.query(Artist)\
        .filter(Artist.name.ilike(f"%{name}%")).all()

@app.get("/artists/filter", response_model=list[ArtistResponse])
def filter_artist(country:str, db:Session=Depends(get_db)):
    return db.query(Artist).filter(Artist.country==country).all()

@app.get("/artists/paged", response_model=list[ArtistResponse])
def paged_artists(page:int=1, limit:int=10, db:Session=Depends(get_db)):
    offset=(page-1)*limit
    return db.query(Artist).offset(offset).limit(limit).all()

@app.get("/songs/filter", response_model=list[SongResponse])
def filter_songs(duration:int, db:Session=Depends(get_db)):
    return db.query(Song).filter(Song.duration>=duration).all()

@app.get("/albums/search", response_model=list[AlbumResponse])
def search_album(title:str, year:int, db:Session=Depends(get_db)):
    return db.query(Album)\
        .filter(Album.title.ilike(f"%{title}%"), Album.release_year>=year)\
        .all()
