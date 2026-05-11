# 1. 引入依赖
from fastapi import FastAPI
from fastapi import Form

# 2. 初始化 FastAPI 应用
app = FastAPI(
    title = "FastAPI 实例",
    debug = True,
    description = "FastAPI 表单参数示例",
    version = 0.01
    )


# 3. 定义接口
@app.post("/form_data")
async def form_data(
    # 表单参数
    username: str = Form(..., description="用户名"),
    password: str = Form(..., description="密码"),
):
    # 返回结果
    return {
        "username": username,
        "password": password,
    }


# 4. 运行服务器（仅在直接运行该文件时生效）
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="form_parameter:app", host="0.0.0.0", port=8001, reload=True)
