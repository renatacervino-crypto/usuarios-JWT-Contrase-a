from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import crud
from database import engine, get_db
from utils import verify_password
from auth import crear_token
from deps import get_current_user, require_admin

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Inventario con Seguridad JWT")

# =====================================================================
# ENDPOINTS DE AUTENTICACIÓN
# =====================================================================
@app.post("/usuarios", response_model=schemas.UsuarioResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return crud.crear_usuario(db, usuario)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.obtener_usuario_por_email(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Credenciales inválidas"
        )
    token = crear_token(sub=user.email, es_admin=user.es_admin)
    return {"access_token": token, "token_type": "bearer"}

@app.get("/usuarios/me", response_model=schemas.UsuarioResponse)
def leer_perfil(current_user = Depends(get_current_user)):
    return current_user

# =====================================================================
# ENDPOINTS DE CATEGORÍAS
# =====================================================================
@app.post("/categorias", response_model=schemas.CategoriaResponse, status_code=status.HTTP_201_CREATED)
def crear_categoria(categoria: schemas.CategoriaCreate, db: Session = Depends(get_db), admin = Depends(require_admin)):
    return crud.crear_categoria(db=db, categoria=categoria)

@app.get("/categorias", response_model=List[schemas.CategoriaResponse])
def listar_categorias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.obtener_categorias(db, skip=skip, limit=limit)

# =====================================================================
# ENDPOINTS DE PRODUCTOS
# =====================================================================
@app.post("/productos", response_model=schemas.ProductoResponse, status_code=status.HTTP_201_CREATED)
def crear_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db), admin = Depends(require_admin)):
    categoria = crud.obtener_categoria(db, categoria_id=producto.categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="La categoría especificada no existe")
    return crud.crear_producto(db=db, producto=producto)

@app.get("/productos", response_model=List[schemas.ProductoResponse])
def listar_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.obtener_productos(db, skip=skip, limit=limit)

@app.get("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def obtener_producto_por_id(producto_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    producto = crud.obtener_producto(db, producto_id=producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@app.put("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def modificar_producto(producto_id: int, producto_update: schemas.ProductoUpdate, db: Session = Depends(get_db), admin = Depends(require_admin)):
    producto = crud.actualizar_producto(db, producto_id=producto_id, producto_update=producto_update)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@app.delete("/productos/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def borrar_producto(producto_id: int, db: Session = Depends(get_db), admin = Depends(require_admin)):
    producto = crud.eliminar_producto(db, producto_id=producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return None