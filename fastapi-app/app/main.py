"""应用入口：初始化 FastAPI、CORS、ORM 与异常处理。

启动方式（在项目根目录 fastapi-app/ 下执行）：
    uvicorn app.main:app --reload --port 9090
"""

from fastapi import FastAPI
import uvicorn
from starlette.middleware.cors import CORSMiddleware
from tortoise.contrib.fastapi import register_tortoise

from app.api import api_router
from app.core.config import TORTOISE_ORM
from app.core.exceptions import setup_exceptions
from app.core.response import Result

app = FastAPI()

# 跨域配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有源
    allow_methods=["*"],  # 允许所有 HTTP 方法
    allow_headers=["*"],  # 允许所有请求头
)


# 配置路由
app.include_router(api_router)
# 注册orm
register_tortoise(app, config=TORTOISE_ORM, add_exception_handlers=True)
# 注册异常处理器
setup_exceptions(app)


@app.get("/")
async def root():
    return Result.success()


if __name__ == "__main__":
    print("============================================")
    print("\033[41m\033[97m  重磅推荐！程序员必备资源  \033[0m")
    print("============================================")
    print("\033[91m\033[1m🎯 微信公众号：程序员青戈\033[0m")
    print("\033[94m\033[4m🌐 项目学习网站：https://javaxmsz.cn\033[0m")
    print("\033[93m✨ 海量实战项目 | 最新技术教程 | 毕设通关宝典\033[0m")
    print("============================================")

    uvicorn.run("app.main:app", reload=True, port=9090)
