#介绍路径参数、查询参数、请求体参数，介绍Pydantic提供的类型注解方式以及Fastapi提供的方式
from typing import Annotated
from pydantic import BaseModel,Field
from fastapi import BackgroundTasks, Depends, FastAPI
from fastapi import Path,Query,HTTPException
from fastapi.responses import HTMLResponse,FileResponse
app = FastAPI()

class News(BaseModel):
    id:int
    title:str
    content:str

class Book(BaseModel):
    title: str =Field(...,min_length=2,max_length=20)
    author: str =Field(min_length=2,max_length=10)
    publisher: str =Field("黑马出版社",min_length=2,max_length=10)
    price: int = Field(...,gt=0)

class User(BaseModel):
    username: str = Field(default="admin",min_length=1,max_length=15)
    password: str = Field(...,min_length=1,max_length=15)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/users/{id}")
async def get_id(id: int = Path(gt=0, lt=10)):
    return {"id": id}

@app.get("/author/{name}")
async def get_name(name: str = Path(...,min_length=2,max_length=5)):
    return {"name": name}

@app.get("/news/news_list")
async def get_news_list(skip: int=Query(1,ge=1,le=10,description="跳过的记录数"),
                        limit: int = Query(10,description="返回记录数")):
    return {"skip": skip, "limit": limit}

@app.get("/book/category")
async def get_book_category(category: str=Query("python开发",min_length=5,max_length=255),
                            price: int=Query(...,ge=50,le=100)):
    return {"category": category,"price": price}

@app.post("/register")
async def register(user: User):
    return user

@app.post("/Book")
async def get_book_info(book: Book):
    return book

#通过装饰器指定响应类型
@app.get("/html",response_class=HTMLResponse)
async def get_html():
    return "<h1>Hello World</h1>"

@app.get("/file")
async def get_file():
    return FileResponse("./log.txt")

#自定义响应类型
@app.get("/news/{id}",response_model=News)
async def get_news(id: int):
    return News(id=id,title=f"第{id}本好书",content="无")