from pydantic import BaseModel, EmailStr
from typing import List, Optional

# =====================================================================
# ESQUEMAS DE CATEGORÍA
# =====================================================================
class CategoriaBase(BaseModel):
    nombre: str

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaResponse(CategoriaBase):
    id: int

    class Config:
        from_attributes = True

# =====================================================================
# ESQUEMAS DE PRODUCTO
# =====================================================================
class ProductoBase(BaseModel):
    nombre: str
    precio: float
    en_stock: bool = True
    categoria_id: int

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = None
    precio: Optional[float] = None
    en_stock: Optional[bool] = None
    categoria_id: Optional[int] = None

class ProductoResponse(ProductoBase):
    id: int

    class Config:
        from_attributes = True

# =====================================================================
# ESQUEMAS DE USUARIO Y TOKEN (SISTEMA JWT)
# =====================================================================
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
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"