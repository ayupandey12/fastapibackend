from fastapi import FastAPI
from model import Event
app=FastAPI()


@app.get('/events')
def getevents():
    return events_dt