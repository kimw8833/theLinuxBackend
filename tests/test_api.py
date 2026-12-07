import requests # Hämta HTTP Client Library för att skicka HTTP-förfrågningar och hantera svar
import datetime # Hämta datetime-modulen för att hantera datum och tid
from datetime import datetime, timedelta # Importera specifika klasser från datetime-modulen för att

BASE_URL = "http://127.0.0.1:3000"

def test_ping_status_code():
    # TC-001 | REQ-001, REQ-002

    response = requests.get( # Skicka en HTTP GET-request till server är lika med curl http://127.0.0.1:3000/api/ping
        f"{BASE_URL}/api/ping",
        timeout=5 # Timeout för att undvika att testet hänger sig om servern inte svarar inom 5 sekunder
    )

    assert response.status_code == 200 # Verifiera att HTTP-statuskoden i svaret är 200 OK, vilket indikerar att förfrågan lyckades

def test_ping_message():
    # TC-002 | REQ-003
    response = requests.get(
        f"{BASE_URL}/api/ping",
        timeout=5
    )

    # response.json(): Konvertera svaret till JSON och verifiera att meddelandet är "pong"
    assert response.json()["message"] == "pong"

def test_ping_timestamp():
    # TC-003 | REQ-004
    response = requests.get(
        f"{BASE_URL}/api/ping",
        timeout=5
    )

    # datetime.fromisoformat(): Konvertera tidsstämpeln från ISO 8601-format till ett datetime-objekt och verifiera att tidszonen är UTC
    timestamp = datetime.fromisoformat(response.json()["time"])

    # timedelta(0): Skapa ett timedelta-objekt som representerar en tidsförskjutning på 0 timmar, vilket indikerar att tidszonen är UTC
    assert timestamp.utcoffset() == timedelta(0)

def test_ping_content_type():
    # TC-004 | REQ-005
    response = requests.get(
        f"{BASE_URL}/api/ping",
        timeout=5
    )

    assert response.status_code == 200
    # response.headers: För att komma åt HTTP-headern i svaret och verifiera att Content-Type är "application/json"
    assert response.headers["Content-Type"] == "application/json"

def test_unknown_endpoint():
    # TC-005 | REQ-006
    response = requests.get(
        f"{BASE_URL}/api/unknown",
        timeout=5
    )

    assert response.status_code == 404

def test_unsupported_method():
    # TC-006 | REQ-007
    response = requests.post(
        f"{BASE_URL}/api/ping",
        timeout=5
    )

    assert response.status_code == 405