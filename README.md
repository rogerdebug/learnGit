# 登录系统（Flask + SQLite）

一个最小可运行的登录系统，包含：

- **注册**：用户名唯一，密码使用 bcrypt 哈希
- **登录/登出**：基于 Session（Flask-Login）
- **受保护页面**：`/dashboard` 仅登录后可访问
- **CSRF 防护**：表单使用 Flask-WTF
- **数据存储**：SQLite，默认在 `instance/app.db`

## 运行方式

### 1) 创建虚拟环境并安装依赖

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) 设置密钥（推荐）

```bash
export SECRET_KEY='please-change-me'
```

### 3) 启动服务

```bash
python3 -m flask --app app.py run --debug
```

打开：

- `http://127.0.0.1:5000/register` 注册
- `http://127.0.0.1:5000/login` 登录
- `http://127.0.0.1:5000/dashboard` 仪表盘（需登录）

## 数据库初始化

应用会在首次请求时自动创建表；也可以手动执行：

```bash
python3 -m flask --app app.py init-db
```
