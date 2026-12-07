from fastapi import FastAPI # Hämta classen FastAPI från fastapi-biblioteket
from datetime import datetime, timezone
from routes.misc import router as misc_router # Importera router från routes/misc.py och ge den aliaset "misc_router"

app = FastAPI() # Skapa en instans av FastAPI-klassen och tilldela den till variabeln "app"

app.include_router(misc_router)

# Skapa en GET-endpoint som returnerar ett JSON-objekt med ett meddelande 
@app.get("/") # Decorator som anger att funktionen "root" ska hantera GET-förfrågningar till rot-URL:en ("/")
# / is Root Path
def root():
    return {"message": "Hello, World!"} # Returnerar Python Dictionary som FastAPI konverterar till JSON-respons med nyckeln "message" och värdet "Hello, World!" och som skapa HTTP Response automatiskt med statuskod 200 OK  