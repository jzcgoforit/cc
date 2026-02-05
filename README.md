# 💕 CC 浪漫服务器 - 外网访问指南

## 🚀 快速启动

### 1. 安装依赖
```bash
pip install flask
```

### 2. 启动服务器
```bash
python app.py
```

---

## 🌐 外网访问方案

### 方案A: 使用 ngrok（推荐 - 最简单）

#### 步骤：
1. **下载 ngrok**
   - 访问：https://ngrok.com/download
   - 注册账号并下载对应系统版本

2. **启动 ngrok**
   ```bash
   ngrok http 8809
   ```

3. **获取公网地址**
   - ngrok 会显示一个公网 URL，例如：`https://xxxx-xx-xx-xx-xx.ngrok-free.app`
   - 这个地址可以让任何人访问！

4. **分享链接**
   - 将 ngrok 提供的链接分享给任何人，他们都可以看到您的页面

---

### 方案B: 使用 cpolar（国内推荐）

#### 步骤：
1. **下载 cpolar**
   - 访问：https://www.cpolar.com/
   - 注册并下载

2. **启动 cpolar**
   ```bash
   cpolar http 8809
   ```

3. **获取公网地址**
   - cpolar 会提供一个稳定的域名

---

### 方案C: 使用 localtunnel

#### 安装并运行：
```bash
npx localtunnel --port 8809
```

---

### 方案D: 部署到云服务器（永久方案）

#### 使用 PythonAnywhere（免费额度）
1. 注册账号：https://www.pythonanywhere.com/
2. 上传代码文件
3. 配置 Web 应用
4. 获得永久域名

#### 使用 Render / Railway
1. 将代码推送到 GitHub
2. 连接 Render/Railway
3. 自动部署，获得公网地址

---

## 📝 文件结构
```
cc/
├── app.py              # Python 服务器
└── templates/
    └── index.html      # 浪漫网页
```

## 💖 访问地址
- 本地：http://localhost:8809
- 局域网：http://你的IP:8809
- 公网：使用上述任一方案获得

---

**推荐使用 ngrok** - 无需配置，即刻获得公网访问！💕
