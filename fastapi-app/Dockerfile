# 基础镜像：Python 3.12 精简版，和你服务器版本一致
FROM python:3.12-slim

# 不生成 .pyc 文件，日志实时输出不缓冲
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 容器内工作目录
WORKDIR /code

# 先拷依赖清单，利用 Docker 层缓存：requirements 没变时不会重装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 再拷项目源码
COPY . .

# 声明容器监听 8000
EXPOSE 8000

# 启动命令：必须 --host 0.0.0.0，否则容器外访问不到
# app.main:app 为应用入口（app 包下的 main 模块）
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]