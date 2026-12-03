from fastapi import FastAPI,Path, HTTPException

text_post={1:'Nigga Nigga Nigaa Nigga Nigggar'
        , 2:"Beijing ,Shanghai,Chongqing,Changsha,HulunBur"}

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