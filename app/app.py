from fastapi import FastAPI,Path, HTTPException
text_post = {
    1: "Just started setting up my FastAPI backend and testing out path parameters.",
    2: "Morning walk around campus before classes—great weather for getting stuff done.",
    3: "Debugging Uvicorn reloader issues on Windows taught me to check tracebacks closely.",
    4: "Trying out new endpoints in Swagger UI makes testing 404s way faster.",
    5: "Weekend plan: clean up the project structure and write a few more routes.",
    6: "Switched from dict bracket lookup to .get() plus HTTPException for cleaner error handling.",
    7: "Added Path(ge=0) validation so negative IDs get rejected automatically with a 422.",
    8: "Took a quick break for filter coffee before jumping back into debugging.",
    9: "Refactored my route handlers so each endpoint has one clear responsibility.",
    10: "Getting `/docs` to load smoothly makes iterating on small APIs feel effortless."
}

app = FastAPI()



@app.get('/posts')
def get_all_posts():
    return text_post


@app.get('/posts/{Id}')
def get_post_by_id(Id:int = Path(ge=0)):
    if Id not in text_post:
        raise HTTPException(status_code=404,detail=f"Id :{Id} Not Found")
    else:
        return text_post.get(Id)

@app.post('create_post')
def Create_post():
    ## Posting Mechnism
    pass