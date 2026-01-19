from pydantic import BaseModel
from typing import List

# -------- SONG --------
class SongBase(BaseModel):
    title: str
    duration: int

class SongCreate(SongBase):
    album_id: int

class SongResponse(SongBase):
    id: int
    album_id: int

    class Config:
        from_attributes = True


# -------- ALBUM --------
class AlbumBase(BaseModel):
    title: str
    release_year: int

class AlbumCreate(AlbumBase):
    artist_id: int

class AlbumResponse(AlbumBase):
    id: int
    artist_id: int
    songs: List[SongResponse] = []

    class Config:
        from_attributes = True


# -------- ARTIST --------
class ArtistBase(BaseModel):
    name: str
    country: str

class ArtistCreate(ArtistBase):
    pass

class ArtistResponse(ArtistBase):
    id: int
    albums: List[AlbumResponse] = []

    class Config:
        from_attributes = True
