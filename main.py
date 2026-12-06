from fastapi import FastAPI # Hämta classen FastAPI från fastapi-biblioteket
from datetime import datetime, timezone

app = FastAPI() # Skapa en instans av FastAPI-klassen och tilldela den till variabeln "app"

# Skapa en GET-endpoint som returnerar ett JSON-objekt med ett meddelande 
@app.get("/") # Decorator som anger att funktionen "root" ska hantera GET-förfrågningar till rot-URL:en ("/")
# / is Root Path
def root():
    return {"message": "Hello, World!"} # Returnerar Python Dictionary som FastAPI konverterar till JSON-respons med nyckeln "message" och värdet "Hello, World!" och som skapa HTTP Response automatiskt med statuskod 200 OK  

# Skapa en Health Check GET-endpoint som returnerar ett JSON-objekt med ett meddelande och den aktuella tiden i UTC-format mm.
@app.get("/api/ping")
def ping():
    return {
        "message": "pong",
        "time": datetime.now(timezone.utc).isoformat()
        }