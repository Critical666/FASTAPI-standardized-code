# 1. 引入依赖
from fastapi import FastAPI
from fastapi import Form
from fastapi import UploadFile
from fastapi import File
from typing import Optional
from typing import List

# 2. 初始化 FastAPI 应用
app = FastAPI(
    title = "FastAPI 实例",
    debug = True,
    description = "FastAPI 文件上传示例",
    version = 0.01
    )

# 3. 定义接口
@app.post("/files")
async def form_data(
    # 表单参数
    username: str = Form(..., description="用户名"),
    password: str = Form(..., description="密码"),
    # 文件上传（单文件）
    avatar: UploadFile = File(..., description="头像文件"),
    # 多文件上传（可选）
    files: Optional[List[UploadFile]] = File(None, description="多个文件"),
):
    # 读取文件内容（示例）
    avatar_content = await avatar.read()
    # 写入文件
    with open(avatar.filename, "wb") as f:
        f.write(avatar_content)
    file_info = (
        [{"filename": f.filename, "size": len(await f.read())} for f in files]
        if files
        else []
    )
    return {
        "username": username,
        "password": password,
        "avatar": {"filename": avatar.filename, "size": len(avatar_content)},
        "files": file_info,
    }


# 4. 运行服务器（仅在直接运行该文件时生效）
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="File_upload:app", host="0.0.0.0", port=8001, reload=True)
