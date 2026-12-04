# fastapi dev ufo_app.py
import csv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

#create the object that handles incoming requests.
# app = FastAPI(telemetry={"logs":False})
app = FastAPI()

#When a browser request a home page (/), call home() and send its response as HTML
@app.get("/", response_class=HTMLResponse)
def home()->str:#When the home page is requested execute this function
    return"<h1>Welcome to the UFO Sightings API</h1>"

def load_ufo_data(file_path:str)->list[dict]:
    sightings = []

    with open(file_path,mode = 'r',encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            sightings.append(row)
    return sightings

@app.get("/ufo_sightings")
def get_sightings(country:str = "")->list[dict]:
    sightings = load_ufo_data('data/sightings.csv')
    matches = []

    if country:#if country was provided
        for sighting in sightings:
            if sighting['country'] == country:
                matches.append(sighting)
        return matches
    return sightings#return a list of dictionaries
#FastAPI will return the list as JSON
#Exercise: reduce this code in get_sightings() to around 5 lines
#ensure any case will work in the query param or the data.
#ensure any spaces are removed around data in the query param or the data.