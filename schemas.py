from pydantic import BaseModel, EmailStr
from typing import List, Optional

# --- SCHEMAS DE PRODUCTO Y CATEGORIA (Los que ya tenías) ---
class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    en_stock: bool
    categoria_id: int

class ProductoResponse(ProductoCreate):
    id: int
    class Config:
        orm_mode = True

class CategoriaBase(BaseModel):
    nombre: str

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaResponse(CategoriaBase):
    id: int
    class Config:
        orm_mode = True

# --- AGREGAR ESTO PARA USUARIOS ---
class UsuarioBase(BaseModel):
    nombre: str
    email: EmailStr

class UsuarioCreate(UsuarioBase):
    password: str
    es_admin: bool = False

class UsuarioResponse(UsuarioBase):
    id: int
    es_admin: bool
    class Config:
        orm_mode = True

# --- SCHEMAS PARA AUTENTICACIÓN ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None