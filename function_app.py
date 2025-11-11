import azure.functions as func
from WrapperFunction import app as fastapi_app

# AsgiFunctionApp expone tu app ASGI como una Function App HTTP que maneja todas las rutas
app = func.AsgiFunctionApp(app=fastapi_app, http_auth_level=func.AuthLevel.ANONYMOUS)
