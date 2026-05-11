# FastAPI 示例项目

这是一个完整的 FastAPI 学习示例项目，涵盖了 FastAPI 框架中 95% 的常用功能和用法。项目使用 `uv` 作为包管理工具，适合 FastAPI 初学者和希望全面了解 FastAPI 参数传递方式的开发者。

## 📋 目录

- [项目简介](#项目简介)
- [环境准备](#环境准备)
- [项目结构](#项目结构)
- [依赖安装](#依赖安装)
- [示例说明](#示例说明)
  - [1. 路径参数 (Path Parameters)](#1-路径参数-path-parameters)
  - [2. 查询参数 (Query Parameters)](#2-查询参数-query-parameters)
  - [3. 表单参数 (Form Parameters)](#3-表单参数-form-parameters)
  - [4. 请求头参数 (Header Parameters)](#4-请求头参数-header-parameters)
  - [5. 请求体参数 (Request Body Parameters)](#5-请求体参数-request-body-parameters)
  - [6. 文件上传 (File Upload)](#6-文件上传-file-upload)
- [运行方式](#运行方式)
- [API 文档](#api-文档)
- [测试方法](#测试方法)
- [参考资料](#参考资料)

## 项目简介

FastAPI 是一个现代、快速（高性能）的 Web 框架。本项目通过 6 个独立的示例文件，详细展示了 FastAPI 中各种参数传递和接收方式：

- ✅ 路径参数（Path Parameters）
- ✅ 查询参数（Query Parameters）
- ✅ 表单参数（Form Parameters）
- ✅ 请求头参数（Header Parameters）
- ✅ 请求体参数（Request Body Parameters）
- ✅ 文件上传（File Upload）
- ✅ Pydantic 数据模型定义与验证
- ✅ 参数校验（类型校验、范围校验、正则表达式等）

## 环境准备

### 1. 安装 Python

项目要求 Python 版本 >= 3.12。

```bash
# 检查 Python 版本
python --version
```

### 2. 安装 uv（推荐）

`uv` 是一个极快的 Python 包管理工具，比传统的 pip 快 10-100 倍。

```bash
# 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或者访问官网查看其他安装方式
# https://docs.astral.sh/uv/
```

## 项目结构

```
fastAPI-demo/
├── path_parameter.py          # 路径参数示例
├── query_parameter.py         # 查询参数示例
├── form_parameter.py          # 表单参数示例
├── header_parameter.py        # 请求头参数示例
├── request_body_parameter.py  # 请求体参数示例
├── File_upload.py             # 文件上传示例
├── pyproject.toml            # 项目依赖配置
└── README.md                  # 项目说明文档
```

## 依赖安装

### 使用 uv 安装依赖（推荐）

```bash
# 在项目根目录下执行
uv sync
```

### 或者使用 uv 添加依赖

```bash
uv add fastapi uvicorn python-multipart
```

**依赖说明：**
- `fastapi` - FastAPI 核心框架
- `uvicorn` - ASGI 服务器（用于运行 FastAPI 应用）
- `python-multipart` - 处理表单数据和文件上传

## 示例说明

### 1. 路径参数 (Path Parameters)

**文件：** `path_parameter.py`

路径参数是嵌入在 URL 路径中的参数，适合用于标识资源的唯一 ID。

#### 接口定义

```python
@app.get("/users/{user_id}/{item_id}")
async def get_user(
    user_id: int = Path(default=..., title="用户ID"),
    item_id: str = Path(..., title="itemID")
) -> dict:
```

#### 参数说明

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| user_id | int | 是 | 用户ID，自动进行类型校验 |
| item_id | str | 是 | 项目ID |


---

### 2. 查询参数 (Query Parameters)

**文件：** `query_parameter.py`

查询参数是通过 URL 中的 `?key=value` 形式传递的参数，适合用于过滤、分页等场景。

#### 接口定义

```python
@app.get("/users")
async def get_users(
    page: int = Query(default=..., ge=1, description="页码"),
    size: int = Query(default=10, ge=1, le=100, description="每页条数"),
    names: Optional[List[str]] = Query(default=["张三"], description="用户名（支持多个）")
) -> dict:
```

#### 参数说明

| 参数名 | 类型 | 必填 | 默认值 | 校验规则 | 说明 |
|--------|------|------|--------|----------|------|
| page | int | 是 | - | ge=1 (大于等于1) | 页码 |
| size | int | 否 | 10 | ge=1, le=100 | 每页条数 |
| names | List[str] | 否 | ["张三"] | - | 用户名列表（支持多值） |


---

### 3. 表单参数 (Form Parameters)

**文件：** `form_parameter.py`

表单参数通常用于 HTML 表单提交，Content-Type 为 `application/x-www-form-urlencoded` 或 `multipart/form-data`。

#### 接口定义

```python
@app.post("/form_data")
async def form_data(
    username: str = Form(..., description="用户名"),
    password: str = Form(..., description="密码")
) -> dict:
```

#### 参数说明

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | str | 是 | 用户名 |
| password | str | 是 | 密码 |

---

### 4. 请求头参数 (Header Parameters)

**文件：** `header_parameter.py`

请求头参数通常用于身份认证、请求来源标识等场景。

#### 接口定义

```python
@app.post("/headers")
async def get_headers(
    user_agent: Optional[str] = Header(None, description="用户代理"),
    authorization: str = Header(None, description="Header中的authorization")
) -> dict:
```

#### 参数说明

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| user_agent | str | 否 | 用户代理（自动处理大小写和连字符） |
| authorization | str | 否 | 认证信息 |

**注意：** FastAPI 的 Header 参数会自动：
- 忽略大小写（`User-Agent` 和 `user_agent` 等效）
- 将连字符转换为下划线（`user-agent` → `user_agent`）

---

### 5. 请求体参数 (Request Body Parameters)

**文件：** `request_body_parameter.py`

请求体参数用于接收 JSON 格式的数据，适合传递复杂的结构化数据。使用 Pydantic 模型进行数据验证。
请求体参数也是开发中使用率最高的方式

#### 数据模型定义（正式项目中，数据模型会被单独存放在一个文件夹中）

```python
class UserInfo(BaseModel):
    """用户信息模型"""
    name: str = Field(..., min_length=2, max_length=20, description="用户名")
    age: int = Field(..., ge=0, le=120, description="年龄")
    email: Optional[str] = Field(
        default=None,
        pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        description="邮箱"
    )
    hobbies: List[str] = Field(default=[], description="爱好列表")

class OrderInfo(BaseModel):
    """订单信息模型"""
    order_id: str = Field(..., description="订单ID")
    amount: float = Field(..., gt=0, description="订单金额")
```

#### 接口定义

```python
@app.post("/users")
async def create_user(
    user: UserInfo = Body(..., description="用户信息"),
    order: OrderInfo = Body(..., description="订单信息"),
    remark: Optional[str] = Body(None, description="备注")
) -> dict:
```

#### 参数说明

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| user | UserInfo | 是 | 用户信息（JSON 对象） |
| order | OrderInfo | 是 | 订单信息（JSON 对象） |
| remark | str | 否 | 备注 |

---

### 6. 文件上传 (File Upload)

**文件：** `File_upload.py`

FastAPI 支持单文件和多文件上传，使用 `UploadFile` 类型接收文件。

#### 接口定义

```python
@app.post("/files")
async def form_data(
    username: str = Form(..., description="用户名"),
    password: str = Form(..., description="密码"),
    avatar: UploadFile = File(..., description="头像文件"),
    files: Optional[List[UploadFile]] = File(None, description="多个文件")
) -> dict:
```

#### 参数说明

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | str | 是 | 用户名（表单字段） |
| password | str | 是 | 密码（表单字段） |
| avatar | UploadFile | 是 | 单文件上传（头像） |
| files | List[UploadFile] | 否 | 多文件上传 |

---

## 运行方式

### 方法一：直接运行 Python 文件

每个示例文件都可以直接运行，文件末尾包含了 uvicorn 启动配置：

```bash
uv run path_parameter.py
uv run query_parameter.py
# ... 其他文件同理
```

### 方法二：使用 uvicorn 命令运行

```bash
# 基本运行
uvicorn path_parameter:app --host 0.0.0.0 --port 8001

# 启用热重载（开发模式）
uvicorn path_parameter:app --host 0.0.0.0 --port 8001 --reload
```

**参数说明：**
- `path_parameter:app` - 模块名:FastAPI 实例名
- `--host 0.0.0.0` - 监听所有网络接口
- `--port 8001` - 监听端口 8001
- `--reload` - 启用热重载（代码修改后自动重启）


## 测试方法

### 使用 Postman 测试

1. 下载并安装 Postman: https://www.postman.com/
2. 创建新的 Request
3. 根据接口类型选择 GET/POST
4. 填写 URL 和参数
5. 发送请求并查看响应

## API 文档

FastAPI 自动生成交互式 API 文档，启动服务后访问：

- **Swagger UI**: http://127.0.0.1:8001/docs
- **ReDoc**: http://127.0.0.1:8001/redoc

这些文档是自动生成的，无需额外配置，可以直接在页面上测试 API。

## Pydantic 数据验证

本项目大量使用 Pydantic 进行数据验证，常用验证规则：

| 验证规则 | 说明 | 示例 |
|----------|------|------|
| `...` | 必填字段 | `name: str = Field(...)` |
| `default` | 默认值 | `age: int = Field(default=18)` |
| `ge` | 大于等于 | `age: int = Field(ge=0)` |
| `le` | 小于等于 | `age: int = Field(le=120)` |
| `gt` | 大于 | `amount: float = Field(gt=0)` |
| `lt` | 小于 | `score: float = Field(lt=100)` |
| `min_length` | 最小长度 | `name: str = Field(min_length=2)` |
| `max_length` | 最大长度 | `name: str = Field(max_length=20)` |
| `pattern` | 正则表达式 | `email: str = Field(pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")` |

## 常见问题

### 1. 如何修改端口号？

修改每个文件末尾的 `uvicorn.run()` 中的 `port` 参数：

```python
uvicorn.run(app="path_parameter:app", host="0.0.0.0", port=8002, reload=True)
```

## 参考资料

- **FastAPI 官方文档**: https://fastapi.tiangolo.com/
- **Uvicorn 官方文档**: https://www.uvicorn.org/
- **Pydantic 官方文档**: https://docs.pydantic.dev/
- **uv 官方文档**: https://docs.astral.sh/uv/
- **Postman 官网**: https://www.postman.com/
---