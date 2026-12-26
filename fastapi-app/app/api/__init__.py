"""接口聚合层：挂载通用能力路由 + 自动发现业务模块路由。

- core 通用能力（auth / file）在此显式挂载；
- modules 下每个业务模块暴露 `controller.router`，会被自动发现并挂载。
"""

import importlib
import pkgutil

from fastapi import APIRouter

from app import modules
from app.core.auth import router as auth_router
from app.core.file import router as file_router

api_router = APIRouter()

# 通用能力路由
api_router.include_router(auth_router)
api_router.include_router(file_router)

# 自动发现业务模块（约定：每个模块目录下有 controller.py 且暴露 router）
for _, module_name, _ in pkgutil.iter_modules(modules.__path__, modules.__name__ + "."):
    controller = importlib.import_module(module_name + ".controller")
    if hasattr(controller, "router"):
        api_router.include_router(controller.router)
