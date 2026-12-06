from fastapi import FastAPI
from services.get_vod import vod

app = FastAPI()


@app.get('/vod')
def return_vod():
    return {'vod_func': vod()}