from fastapi import FastAPI # Hämta classen FastAPI från fastapi-biblioteket

app = FastAPI() # Skapa en instans av FastAPI-klassen och tilldela den till variabeln "app"

@app.get("/") # Decorator som anger att funktionen "root" ska hantera GET-förfrågningar till rot-URL:en ("/")
# / is Root Path

def root():
    return {"message": "Hello, World!"} # Returnerar Python Dictionary som FastAPI konverterar till JSON-respons med nyckeln "message" och värdet "Hello, World!" och som skapa HTTP Response automatiskt med statuskod 200 OK  