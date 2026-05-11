# header 一般用于身份认证
# 1. 引入依赖
from fastapi import FastAPI
from fastapi import Header
from typing import Optional

# 2. 初始化 FastAPI 应用
app = FastAPI(
    title = "FastAPI 实例",
    debug = True,
    description = "FastAPI 头参数示例",
    version = 0.01
    )
app = FastAPI(title="FastAPI 入参示例", version="1.0", debug=True)

# 3. Header 参数
@app.post("/headers")
async def get_headers(
    # Header 参数：自动忽略大小写，处理连字符（user-agent → user_agent）
    user_agent: Optional[str] = Header(None, description="用户代理"),
    authorization: str = Header(None, description="Header中的authorization"),
):
    return {
        "user_agent": user_agent,
        "authorization": authorization,
    }


# 4. 运行服务器（仅在直接运行该文件时生效）
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app="header_parameter:app", host="0.0.0.0", port=8001, reload=True)