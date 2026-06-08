from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

# ¡Revisa con lupa esta línea! Debe llamarse exactamente 'verify_password'
def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)