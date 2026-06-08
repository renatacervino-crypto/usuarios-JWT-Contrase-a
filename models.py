from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base # Asegúrate de que esta importación también esté bien

# ... Aquí irían tus clases Categoria y Producto si las tienes puestas ...

# ¡Revisa con lupa esta línea! Debe empezar con la 'U' mayúscula
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    es_admin = Column(Boolean, default=False)