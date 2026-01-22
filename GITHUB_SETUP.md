# GitHub 上传指南

## 当前 Git 配置

- **用户名**: Jacksonha7
- **邮箱**: jhe307@connect.hkust-gz.edu.cn

## 步骤 1: 验证/修改 Git 配置

### 查看当前配置
```bash
git config --global user.name
git config --global user.email
```

### 如果需要修改为你的 GitHub 账号信息
```bash
# 替换为你的 GitHub 用户名
git config --global user.name "你的GitHub用户名"

# 替换为你的 GitHub 邮箱（在 GitHub 设置中可以找到）
git config --global user.email "你的GitHub邮箱"
```

## 步骤 2: 配置 GitHub 认证

### 方法 1: 使用 Personal Access Token (推荐)

1. **在 GitHub 上创建 Token**:
   - 访问: https://github.com/settings/tokens
   - 点击 "Generate new token" -> "Generate new token (classic)"
   - 设置名称（如：SEE600K-eSL）
   - 选择权限：至少勾选 `repo` (完整仓库访问权限)
   - 点击 "Generate token"
   - **重要**: 复制生成的 token（只显示一次）

2. **使用 Token 推送代码**:
   ```bash
   # 当 Git 提示输入密码时，使用 token 而不是密码
   # 用户名：你的GitHub用户名
   # 密码：粘贴刚才复制的 token
   ```

### 方法 2: 使用 SSH 密钥（更安全，推荐长期使用）

1. **检查是否已有 SSH 密钥**:
   ```bash
   ls -al ~/.ssh
   # 查看是否有 id_rsa.pub 或 id_ed25519.pub
   ```

2. **如果没有，生成新的 SSH 密钥**:
   ```bash
   ssh-keygen -t ed25519 -C "你的GitHub邮箱"
   # 按回车使用默认路径
   # 可以设置密码或直接回车（不设置密码）
   ```

3. **复制公钥内容**:
   ```bash
   cat ~/.ssh/id_ed25519.pub
   # 或
   cat ~/.ssh/id_rsa.pub
   ```

4. **添加到 GitHub**:
   - 访问: https://github.com/settings/keys
   - 点击 "New SSH key"
   - Title: 填写一个名称（如：HPC Server）
   - Key: 粘贴刚才复制的公钥内容
   - 点击 "Add SSH key"

5. **测试 SSH 连接**:
   ```bash
   ssh -T git@github.com
   # 应该看到: Hi 你的用户名! You've successfully authenticated...
   ```

## 步骤 3: 在 GitHub 上创建新仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - **Repository name**: `SEE600K-eSL` (或你喜欢的名字)
   - **Description**: eSL model training framework (精简版)
   - **Visibility**: 选择 Public 或 Private
   - **不要**勾选 "Initialize this repository with a README"（因为本地已有）
3. 点击 "Create repository"

## 步骤 4: 添加远程仓库并推送

### 如果使用 HTTPS (需要 Token):
```bash
cd /hpc2hdd/home/jhe307/Event_ws/SEE600K-eSL

# 添加远程仓库（替换为你的 GitHub 用户名）
git remote add origin https://github.com/你的用户名/SEE600K-eSL.git

# 查看状态
git status

# 添加所有文件
git add .

# 创建初始提交
git commit -m "Initial commit: eSL model training framework"

# 推送到 GitHub（会提示输入用户名和 token）
git push -u origin master
# 或如果默认分支是 main:
git push -u origin main
```

### 如果使用 SSH:
```bash
cd /hpc2hdd/home/jhe307/Event_ws/SEE600K-eSL

# 添加远程仓库（替换为你的 GitHub 用户名）
git remote add origin git@github.com:你的用户名/SEE600K-eSL.git

# 添加所有文件
git add .

# 创建初始提交
git commit -m "Initial commit: eSL model training framework"

# 推送到 GitHub
git push -u origin master
# 或如果默认分支是 main:
git push -u origin main
```

## 步骤 5: 验证上传成功

访问你的 GitHub 仓库页面，应该能看到所有文件已上传。

## 常见问题

### Q: 如何知道当前配置的 GitHub 账号？
A: 运行 `git config --global user.name` 和 `git config --global user.email` 查看。

### Q: 推送时提示认证失败？
A: 
- 如果使用 HTTPS，确保使用 Personal Access Token 而不是密码
- 如果使用 SSH，确保已添加 SSH 密钥到 GitHub

### Q: 如何切换 GitHub 账号？
A: 修改 Git 配置：
```bash
git config --global user.name "新用户名"
git config --global user.email "新邮箱"
```

### Q: 如何查看远程仓库地址？
A: 运行 `git remote -v`

### Q: 如何修改远程仓库地址？
A: 
```bash
git remote set-url origin 新的仓库地址
```
