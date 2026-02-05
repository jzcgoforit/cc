# 💕 CC - 浪漫网页

一个展示 "CC I love you." 的浪漫 Flask 网页应用，带有精美的动画效果。

## ✨ 特性

- 💕 浪漫的紫粉色渐变背景
- 💖 飘浮的心形和闪烁的星星动画
- 🌹 优雅的脉冲光晕效果
- 🚀 支持 Docker 和 Railway 部署

## 🚀 快速开始

### 本地运行

1. **克隆仓库**
```bash
git clone https://github.com/jzcgoforit/cc.git
cd cc
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **启动服务器**
```bash
python app.py
```

4. **访问**
```
http://localhost:8809
```

---

## 🚀 Railway 部署（推荐）

### 一键部署到 Railway

[![Deploy on Railway](https://railway.com/button.svg)](https://railway.com/new/template?template=https://github.com/jzcgoforit/cc)

### 手动部署到 Railway

1. **Fork 本仓库** 到你的 GitHub 账号

2. **访问 [Railway](https://railway.app/)** 并登录

3. **点击 New Project** → **Deploy from GitHub repo**

4. **选择你 fork 的仓库**

5. **Railway 会自动检测并部署**

6. **部署完成后获得公网 URL**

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
