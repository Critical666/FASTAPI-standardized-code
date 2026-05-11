import logging
log = logging.getLogger("uvicorn")
# 1 引入核心类 FastAPI
from fastapi import FastAPI
# 2 解析查询参数
from fastapi import Query
# 3 创建一个FastAPI实例
from typing import Optional, List
app = FastAPI(
    title = "FastAPI 实例",
    debug = True,
    description = "FastAPI 查询参数示例",
    version = 0.01
    )

# 4 开发查询参数接口
@app.get("/users")
async def get_users(
    # 查询参数：分页参数，指定默认值和校验
    page: int = Query(default=..., ge=1, description="页码"),
    size: int = Query(default=10, ge=1, le=100, description="每页条数"),
    # 可选查询参数：支持多值（如 ?name=张三&name=李四）
    names: Optional[List[str]] = Query(default=["张三"], description="用户名（支持多个）")
):
    return {"page": page, "size": size, "names": names}


# 5. 运行服务器（仅在直接运行该文件时生效）
if __name__ == "__main__":
    import uvicorn
    # 启动热更新
    uvicorn.run(app="query_parameter:app", host="0.0.0.0", port=8001, reload=True)