# 请求体参数也是主流用法
# 1. 引入依赖
from fastapi import FastAPI
from fastapi import Body
from pydantic import BaseModel # 用于接收实体类
from pydantic import Field # 实体类中的具体字段
from typing import Optional
from typing import List
import logging
log = logging.getLogger("uvicorn")

# 2. 初始化 FastAPI 应用
app = FastAPI(
    title = "FastAPI 实例",
    debug = True,
    description = "FastAPI 请求体参数(Json参数)示例",
    version = 0.01
    )


# 3. 数据模型定义（请求体用），在一个真实的项目中，数据模型会在一个单独的文件夹下定义。
# 两个关键点 ：
#   1、需要继承BaseModel
#   2、具体参数需要用Field定义
class UserInfo(BaseModel):
    """请求体数据模型"""

    name: str = Field(..., min_length=2, max_length=20, description="用户名")
    age: int = Field(..., ge=0, le=120, description="年龄")
    email: Optional[str] = Field(
        default=None,
        pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        description="邮箱",
    )
    hobbies: List[str] = Field(default=[], description="爱好列表")


class OrderInfo(BaseModel):
    """嵌套请求体模型"""

    order_id: str = Field(..., description="订单ID")
    amount: float = Field(..., gt=0, description="订单金额")


# 4. 请求体（JSON），对象使用Body解析
@app.post("/users")
async def create_user(
    # 单个请求体
    user: UserInfo = Body(..., description="用户信息"),
    # # 多个请求体（通过 Body 区分）
    order: OrderInfo = Body(..., description="订单信息"),
    # # 额外的单个参数（嵌入请求体）
    remark: Optional[str] = Body(None, description="备注"),
):
    # 各种处理
    return {
        "user": user.model_dump_json(),
        "order": order.model_dump_json(),
        "remark": remark,
    }


# 5. 运行服务器（仅在直接运行该文件时生效）
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="request_body_parameter:app", host="0.0.0.0", port=8001, reload=True)
