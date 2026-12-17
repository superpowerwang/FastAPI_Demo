#介绍依赖注入，通过依赖注入共享通用逻辑，区别于中间件对所有函数生效，依赖注入只对指定函数生效
#依赖注入通过将依赖项（可重用的组件，例如函数或类），负责提供某种功能或数据
from fastapi import FastAPI,Query,Depends
app = FastAPI()

@app.get("/")
async def root():
    return {"message":"Hello World"}


async def common_parameters(skip:int =Query(0,ge=0),limit:int =Query(10,le=60)):
    return {"skip":skip,"limit":limit}


@app.get("/news/news_list")
async def get_news_list(commons=Depends(common_parameters)):
    return commons


@app.get("/users/users_list")
async def get_users_list():
    return {"message":"Hello World"}