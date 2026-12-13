from src.database import Base, engine
from src.models import Todo

Base.metadata.create_all(bind=engine)

print("Banco de dados inicializado.")