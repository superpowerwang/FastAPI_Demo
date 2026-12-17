#介绍中间件，中间件为每个请求前后添加同意的处理逻辑，例如多个接口都要验证用户身份，或者多个接口都需要记录日志等等
#中间件的执行顺序自下而上  

from urllib.request import Request
from fastapi import FastAPI,middleware
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import HTMLResponse

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.middleware("http")
async def middleware1(request: Request,call_next):
    print("中间件1开始处理 -- start")
    response = await call_next(request)
    print("中间件1处理结束 -- end")
    return response


@app.middleware("http")
async def middleware2(request: Request,call_next):
    print("中间件2开始处理 -- start")
    response = await call_next(request)
    print("中间件2处理结束 -- end")
    return response
