import logging
log = logging.getLogger("uvicorn")
# 1 引入核心类 FastAPI
from fastapi import FastAPI
# 2 解析路径参数
from fastapi import Path
# 3 创建一个FastAPI实例
app = FastAPI(
    title = "FastAPI 实例",
    debug = True,
    description = "FastAPI 路径参数示例",
    version = 0.01
    )

# 4 定义一个接口（需要关注，类型校验）
@app.get("/users/{user_id}/{item_id}") # 这个就是一个典型的路径参数
async def get_user(user_id: int = Path(default = ..., title="用户ID"),
                    item_id: str = Path(..., title="itemID")) -> dict:
    '''
    default: ... 代表必填
    '''
    log.info(f"正在查询{user_id}")
    # 查询数据库，获取用户信息。
    return {"user_id":user_id,"item_id":item_id}

if __name__ == "__main__":
    import uvicorn
    log.info("启动app...")
    try:
        
        uvicorn.run(app="path_parameter:app", 
                host="127.0.0.1", 
                port=8001,
                reload=True)
        log.info("启动成功")
    except:
        log.info("启动失败")