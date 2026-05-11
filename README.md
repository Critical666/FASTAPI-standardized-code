# 项目简介

这是一个经典的FastAPI 项目框架。如需开发自己的项目，可以按照这个框架进行修改。

## 1 安装依赖&工具准备
```python
uv add fastapi uvicorn python-multipart
```

fastapi 核心框架
uvicorn ASGI服务器(运行Fast API应用)
python-multipart 处理文件上传

uv 官网：https://docs.astral.sh/uv/
postman官网：https://www.postman.com/

# 2 后端开发的核心
参数的接收与解析
# 2.1 路径参数。
