# 🚀 部署指南

本文档提供多种将 AI提示词工具箱 部署到互联网的方法。

> ⚠️ **重要**：大多数免费静态托管服务需要 GitHub/Vercel/Netlify 账户。请先注册账户后再进行部署。

## 方法一：GitHub Pages（推荐 ✓）

### 步骤 1：创建 GitHub 仓库

1. 访问 [GitHub.com](https://github.com) 并登录
2. 点击右上角 "+" → "New repository"
3. 填写：
   - Repository name: `ai-prompt-toolbox`
   - Description: AI提示词工具 - 帮助快速生成高质量AI提示词
   - 选择 "Public"
   - 勾选 "Add a README file"
4. 点击 "Create repository"

### 步骤 2：上传文件

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/ai-prompt-toolbox.git
cd ai-prompt-toolbox

# 添加文件
cp /Users/YOUR_PATH/ai-tools/* . 
# 或者手动复制 index.html 等文件

# 提交
git add .
git commit -m "Add AI prompts toolbox"
git push origin main
```

### 步骤 3：启用 GitHub Pages

1. 进入仓库 → Settings → Pages
2. Source: 选择 "Deploy from a branch"
3. Branch: 选择 "main" + "/(root)"
4. 点击 Save
5. 等待 1-2 分钟，访问 `https://YOUR_USERNAME.github.io/ai-prompt-toolbox`

---

## 方法二：Vercel（更简单）

### 步骤

1. 访问 [Vercel.com](https://vercel.com) 并用 GitHub 登录
2. 点击 "Add New..." → "Project"
3. 导入你的 GitHub 仓库
4. 点击 "Deploy" - 只需 30 秒！

---

## 方法三：Netlify（最简单 - 拖拽部署）

### 步骤

1. 访问 [Netlify.com](https://netlify.com) 并登录
2. 访问 [app.netlify.com/drop](https://app.netlify.com/drop)
3. 将整个 `ai-tools` 文件夹拖入网页
4. 自动部署，获得永久地址！

---

## 方法四：Cloudflare Pages

### 步骤

1. 访问 [Cloudflare.com](https://pages.cloudflare.com) 登录
2. 创建新项目 → 连接 GitHub
3. 选择仓库，设置构建命令为空
4. 部署完成

---

## 方法五：本地运行 + 临时暴露

```bash
# 启动本地服务器
cd ai-tools
python3 -m http.server 8080

# 另一个终端运行 localtunnel（需要 Node.js）
npx localtunnel --port 8080
```

---

## 常见问题

### Q: 部署后样式丢失？
A: 确保 index.html 中所有资源路径是相对路径，不要用绝对路径。

### Q: GitHub Pages 显示 404？
A: 确认仓库中有 index.html，且 Pages 设置正确。

### Q: 如何绑定自定义域名？
A: 在 Vercel/Netlify/Cloudflare 设置中添加自定义域名并配置 DNS。

---

## 生产环境 API 部署

如果需要使用 API 功能（需要后端）：

1. **Railway** - $5/月起，有免费额度
2. **Render** - 免费层可用
3. **Fly.io** - 有免费额度

具体部署方法请参考 `api/README.md`