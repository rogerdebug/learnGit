const express = require('express');
const { spawn } = require('child_process');
const cors = require('cors');
const path = require('path');

const app = express();
const PORT = 3000;

// 存储运行中的进程
const runningProcesses = new Map();

// 中间件
app.use(cors());
app.use(express.json());
app.use(express.static('public'));

// 启动项目的API
app.post('/api/start-project', (req, res) => {
  const { projectPath, command } = req.body;

  if (!projectPath || !command) {
    return res.status(400).json({
      success: false,
      message: '项目路径和启动命令不能为空'
    });
  }

  // 检查路径是否存在
  const fs = require('fs');
  if (!fs.existsSync(projectPath)) {
    return res.status(400).json({
      success: false,
      message: '项目路径不存在'
    });
  }

  // 如果已有进程在运行，先停止它
  if (runningProcesses.has(projectPath)) {
    const oldProcess = runningProcesses.get(projectPath);
    oldProcess.kill();
    runningProcesses.delete(projectPath);
  }

  // 解析命令
  const commandParts = command.trim().split(' ');
  const cmd = commandParts[0];
  const args = commandParts.slice(1);

  console.log(`启动项目: ${projectPath}`);
  console.log(`执行命令: ${cmd} ${args.join(' ')}`);

  // 启动子进程
  const childProcess = spawn(cmd, args, {
    cwd: projectPath,
    shell: true,
    stdio: ['ignore', 'pipe', 'pipe']
  });

  let output = '';
  let serverUrl = null;

  // 监听stdout
  childProcess.stdout.on('data', (data) => {
    const text = data.toString();
    output += text;
    console.log(`stdout: ${text}`);

    // 尝试从输出中提取URL
    const urlMatch = text.match(/(?:Local|http):?\s*(https?:\/\/[^\s]+)/i) ||
                     text.match(/(https?:\/\/localhost:\d+)/i) ||
                     text.match(/(https?:\/\/127\.0\.0\.1:\d+)/i) ||
                     text.match(/(?:port|端口).*?(\d{4,5})/i);

    if (urlMatch) {
      if (urlMatch[1].startsWith('http')) {
        serverUrl = urlMatch[1];
      } else {
        // 如果只匹配到端口号
        serverUrl = `http://localhost:${urlMatch[1]}`;
      }
      console.log(`检测到服务URL: ${serverUrl}`);
    }
  });

  // 监听stderr
  childProcess.stderr.on('data', (data) => {
    const text = data.toString();
    output += text;
    console.log(`stderr: ${text}`);
  });

  // 监听进程退出
  childProcess.on('exit', (code) => {
    console.log(`进程退出，代码: ${code}`);
    runningProcesses.delete(projectPath);
  });

  // 监听错误
  childProcess.on('error', (error) => {
    console.error(`进程错误: ${error.message}`);
    runningProcesses.delete(projectPath);
  });

  // 保存进程引用
  runningProcesses.set(projectPath, childProcess);

  // 等待一段时间让服务启动
  setTimeout(() => {
    res.json({
      success: true,
      message: '项目启动成功',
      serverUrl: serverUrl || 'http://localhost:3001',
      output: output
    });
  }, 3000);
});

// 停止项目的API
app.post('/api/stop-project', (req, res) => {
  const { projectPath } = req.body;

  if (runningProcesses.has(projectPath)) {
    const process = runningProcesses.get(projectPath);
    process.kill();
    runningProcesses.delete(projectPath);
    res.json({ success: true, message: '项目已停止' });
  } else {
    res.json({ success: false, message: '没有找到运行中的项目' });
  }
});

// 获取运行状态的API
app.get('/api/status', (req, res) => {
  const projects = Array.from(runningProcesses.keys());
  res.json({
    success: true,
    runningProjects: projects,
    count: projects.length
  });
});

// 启动服务器
app.listen(PORT, () => {
  console.log(`本地项目启动器运行在 http://localhost:${PORT}`);
  console.log(`请在浏览器中打开上述地址`);
});

// 优雅退出
process.on('SIGINT', () => {
  console.log('\n正在关闭服务器...');
  runningProcesses.forEach((proc, path) => {
    console.log(`停止项目: ${path}`);
    proc.kill();
  });
  process.exit(0);
});
