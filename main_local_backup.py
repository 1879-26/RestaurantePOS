from app.models.database import inicializar_bd
from app.views.interfaz import iniciar_app   # 👈 cambia a iniciar_app

if __name__ == "__main__":
    inicializar_bd()   # crea las tablas si no existen
    iniciar_app()      # lanza la interfaz
