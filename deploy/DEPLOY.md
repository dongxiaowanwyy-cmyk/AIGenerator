# 🚀 AI测试用例生成器 - 部署指南

## 部署方式对比

| 方式 | 难度 | 适用场景 | 费用 |
|------|------|----------|------|
| Streamlit Cloud | ⭐ | 演示、个人使用 | 免费 |
| Docker | ⭐⭐ | 团队、生产环境 | 服务器费用 |
| 传统部署 | ⭐⭐⭐ | 完全控制 | 服务器费用 |

---

## 方式一：Streamlit Cloud（最简单）

### 步骤

1. **推送代码到 GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/your-username/ai-tester.git
   git push -u origin main
   ```

2. **访问 Streamlit Cloud**
   - 打开 https://share.streamlit.io
   - 使用 GitHub 账号登录
   - 点击 "New app"

3. **配置应用**
   - Repository: 选择你的仓库
   - Branch: main
   - Main file path: main.py

4. **配置 Secrets**
   - 点击 "Advanced settings"
   - 在 Secrets 中添加：
     ```toml
     DEEPSEEK_API_KEY = "your-api-key-here"
     ```

5. **部署**
   - 点击 "Deploy"
   - 等待几分钟即可访问

---

## 方式二：Docker 部署（推荐）

### 前提条件
- 安装 Docker 和 Docker Compose
- 服务器有公网 IP

### 步骤

1. **上传代码到服务器**
   ```bash
   scp -r . user@your-server:/opt/ai-tester
   ```

2. **创建环境变量文件**
   ```bash
   cd /opt/ai-tester
   echo "DEEPSEEK_API_KEY=your-api-key-here" > .env
   ```

3. **构建并启动**
   ```bash
   docker-compose up -d --build
   ```

4. **查看日志**
   ```bash
   docker-compose logs -f
   ```

5. **访问应用**
   - 打开浏览器访问 `http://your-server-ip:8501`

### 常用命令

```bash
# 停止服务
docker-compose down

# 重启服务
docker-compose restart

# 更新代码后重新部署
git pull
docker-compose up -d --build

# 查看运行状态
docker-compose ps
```

---

## 方式三：传统服务器部署

### 前提条件
- Ubuntu 20.04+ 或 CentOS 8+
- Python 3.10+
- root 权限

### 快速部署

```bash
# 1. 克隆代码
git clone https://github.com/your-username/ai-tester.git /opt/ai-tester
cd /opt/ai-tester

# 2. 运行部署脚本
sudo bash deploy/deploy.sh

# 3. 配置 API 密钥
sudo vim /etc/systemd/system/ai-tester.service
# 修改 Environment="DEEPSEEK_API_KEY=your-key"

# 4. 启动服务
sudo systemctl start ai-tester
sudo systemctl status ai-tester
```

### 手动部署步骤

1. **安装依赖**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv nginx -y
   ```

2. **创建虚拟环境**
   ```bash
   cd /opt/ai-tester
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **配置 Systemd 服务**
   ```bash
   sudo cp deploy/systemd.service /etc/systemd/system/ai-tester.service
   sudo systemctl daemon-reload
   sudo systemctl enable ai-tester
   sudo systemctl start ai-tester
   ```

4. **配置 Nginx 反向代理**
   ```bash
   sudo cp deploy/nginx.conf /etc/nginx/sites-available/ai-tester
   sudo ln -s /etc/nginx/sites-available/ai-tester /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   ```

---

## 配置 HTTPS（可选但推荐）

使用 Let's Encrypt 免费证书：

```bash
# 安装 Certbot
sudo apt install certbot python3-certbot-nginx -y

# 获取证书
sudo certbot --nginx -d your-domain.com

# 自动续期
sudo certbot renew --dry-run
```

---

## 常见问题

### Q: 访问页面显示空白？
检查日志：
```bash
# Docker
docker-compose logs ai-tester

# Systemd
sudo journalctl -u ai-tester -f
```

### Q: WebSocket 连接失败？
确保 Nginx 配置了 WebSocket 支持（已在配置文件中包含）

### Q: 如何更新应用？
```bash
# Docker
git pull
docker-compose up -d --build

# Systemd
git pull
sudo systemctl restart ai-tester
```

### Q: 数据如何备份？
```bash
# 备份数据目录
tar -czvf backup.tar.gz data/
```

---

## 服务器配置建议

| 规格 | 配置 | 适用场景 |
|------|------|----------|
| 最低 | 1核2G | 个人测试 |
| 推荐 | 2核4G | 小团队使用 |
| 生产 | 4核8G | 企业级部署 |

---

## 安全建议

1. ✅ 使用 HTTPS
2. ✅ 配置防火墙，只开放必要端口
3. ✅ API 密钥使用环境变量，不要硬编码
4. ✅ 定期更新依赖包
5. ✅ 启用访问日志监控


