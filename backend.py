from fastapi import FastAPI
from schema import Event
app=FastAPI()


@app.get('/events')
def getevents():
    return events_dt