# 本地项目启动器

一个基于 Web 的本地前端项目启动器，可以在浏览器中启动本地项目并通过 iframe 预览。

## 功能特点

- 🚀 启动本地前端项目（支持 npm、yarn、pnpm 等）
- 📱 在浏览器中实时预览项目
- 🖼️ 使用 iframe 嵌入方式显示项目页面
- 🎨 现代化的用户界面
- ⚡ 快速启动和停止项目
- 📊 实时状态反馈

## 项目结构

```
.
├── package.json          # 项目配置文件
├── server.js            # Node.js 后端服务器
└── public/
    └── index.html       # 前端界面
```

## 安装步骤

1. 安装依赖：
```bash
npm install
```

## 使用方法

### 1. 启动本地项目启动器

```bash
npm start
```

服务器将在 `http://localhost:3000` 启动。

### 2. 在浏览器中打开

打开浏览器访问：http://localhost:3000

### 3. 启动你的项目

1. **填写项目路径**：输入你要启动的项目的完整路径
   - Linux/Mac 示例：`/home/user/my-react-app`
   - Windows 示例：`C:\Users\user\my-react-app`

2. **填写启动命令**：输入项目的启动命令
   - 常见命令：
     - `npm run dev` (Vite, Vue CLI)
     - `npm start` (Create React App)
     - `yarn dev` (使用 Yarn)
     - `pnpm dev` (使用 pnpm)

3. **点击"启动项目"按钮**

4. 等待几秒钟，项目将在下方的预览区域显示

### 4. 停止项目

点击"停止项目"按钮即可停止正在运行的项目。

## 技术栈

### 后端
- **Node.js** - JavaScript 运行时
- **Express** - Web 服务器框架
- **CORS** - 跨域资源共享中间件
- **child_process** - 子进程管理

### 前端
- **HTML5** - 页面结构
- **CSS3** - 样式和动画
- **Vanilla JavaScript** - 交互逻辑
- **Fetch API** - HTTP 请求

## API 接口

### 启动项目
```
POST /api/start-project
Content-Type: application/json

{
  "projectPath": "/path/to/project",
  "command": "npm run dev"
}
```

**响应：**
```json
{
  "success": true,
  "message": "项目启动成功",
  "serverUrl": "http://localhost:5173",
  "output": "..."
}
```

### 停止项目
```
POST /api/stop-project
Content-Type: application/json

{
  "projectPath": "/path/to/project"
}
```

**响应：**
```json
{
  "success": true,
  "message": "项目已停止"
}
```

### 获取状态
```
GET /api/status
```

**响应：**
```json
{
  "success": true,
  "runningProjects": ["/path/to/project"],
  "count": 1
}
```

## 注意事项

1. **端口冲突**：确保端口 3000 未被占用，否则需要修改 `server.js` 中的 `PORT` 常量

2. **项目路径**：必须填写绝对路径，不支持相对路径

3. **命令执行**：确保系统已安装相应的包管理器（npm、yarn、pnpm）

4. **iframe 限制**：某些网站可能设置了 X-Frame-Options 头，会阻止在 iframe 中显示

5. **跨域问题**：如果项目有跨域限制，可能需要配置项目的开发服务器允许跨域

6. **进程管理**：关闭启动器时，所有通过它启动的项目进程也会被终止

## 常见问题

### Q: 启动后看不到页面？
A: 请检查：
- 项目路径是否正确
- 启动命令是否正确
- 项目依赖是否已安装（需要先运行 `npm install`）
- 查看浏览器控制台是否有错误信息

### Q: 显示"页面加载失败"？
A: 可能原因：
- 项目启动需要更长时间，请等待
- 项目端口被其他程序占用
- 项目启动失败，请检查项目本身是否有问题

### Q: 如何同时运行多个项目？
A: 当前版本每次只能运行一个项目。如需运行多个项目，可以：
- 在不同的端口上运行多个启动器实例
- 或直接在终端中启动其他项目

### Q: Windows 路径怎么填写？
A: Windows 路径可以使用：
- 正斜杠：`C:/Users/user/my-project`
- 反斜杠：`C:\Users\user\my-project`
- 两者都支持

## 扩展功能（未来计划）

- [ ] 支持同时运行多个项目
- [ ] 项目历史记录
- [ ] 自动检测常用项目
- [ ] 构建日志查看
- [ ] 端口自动检测
- [ ] 项目配置保存
- [ ] 暗色主题支持

## 许可证

MIT License

## 反馈与贡献

如有问题或建议，欢迎提交 Issue 或 Pull Request。
