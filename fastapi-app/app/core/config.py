"""全局配置：数据库连接与 Tortoise ORM 配置。"""

import pkgutil

from app import modules


def _discover_model_modules():
    """自动发现 modules 包下所有业务模块，供 Tortoise 加载其模型。"""
    return ["app.modules." + info.name for info in pkgutil.iter_modules(modules.__path__)]


TORTOISE_ORM = {
    "connections": {
        "default": {
            "engine": "tortoise.backends.mysql",
            "credentials": {
                "host": "192.168.2.7",
                "port": 3306,
                "database": "free_system",  # 数据库名称
                "user": "root",
                "password": "123456",  # 数据库密码
                "minsize": 1,
                "maxsize": 10,
                "charset": "utf8mb4",
                "echo": True
            }
        },
    },
    "apps": {
      "models": {
          "models": _discover_model_modules(),  # 自动发现业务模块中的 ORM 模型
          "default_connection": "default",
      }
    },
    "use_tz": True,  # 是否使用时区
    "timezone": "Asia/Shanghai"
}
