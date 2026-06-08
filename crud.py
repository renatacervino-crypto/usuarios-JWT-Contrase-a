from sqlalchemy.orm import Session
import models, schemas
from auth import hash_password  # Traemos la función de encriptación

# ==========================================
#   FUNCIONES DE PRODUCTOS (Tus funciones originales)
# ==========================================

def obtener_productos(db: Session):
    return db.query(models.Producto).all()

def crear_producto(db: Session, producto: schemas.ProductoCreate):
    db_producto = models.Producto(
        nombre=producto.nombre,
        precio=producto.precio,
        en_stock=producto.en_stock,
        categoria_id=producto.categoria_id
    )
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto


# ==========================================
#   FUNCIONES DE CATEGORÍAS (Tus funciones originales)
# ==========================================

def obtener_categorias(db: Session):
    return db.query(models.Categoria).all()

def crear_categoria(db: Session, categoria: schemas.CategoriaCreate):
    db_categoria = models.Categoria(nombre=categoria.nombre)
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    return db_categoria


# ==========================================
#   NUEVAS FUNCIONES: USUARIOS
# ==========================================

def obtener_usuario_por_email(db: Session, email: str):
    return db.query(models.Usuario).filter(models.Usuario.email == email).first()

def crear_usuario(db: Session, usuario: schemas.UsuarioCreate):
    db_usuario = models.Usuario(
        nombre=usuario.nombre,
        email=usuario.email,
        hashed_password=hash_password(usuario.password),  # Guardamos el hash, no la clave plana
        es_admin=usuario.es_admin
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario