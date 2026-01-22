# GitHub 上传步骤（SSH 已配置好）

## ✅ 当前状态

- **GitHub 账号**: Jacksonha7
- **SSH 认证**: ✅ 已成功配置
- **Git 配置**: 已设置

## 步骤 1: 在 GitHub 上创建新仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - **Repository name**: `SEE600K-eSL` (或你喜欢的名字)
   - **Description**: eSL model training framework (精简版)
   - **Visibility**: 选择 Public 或 Private
   - ⚠️ **不要**勾选 "Initialize this repository with a README"（因为本地已有文件）
   - ⚠️ **不要**添加 .gitignore 或 license（本地已有）
3. 点击 "Create repository"

## 步骤 2: 准备本地代码

```bash
cd /hpc2hdd/home/jhe307/Event_ws/SEE600K-eSL

# 查看当前状态
git status

# 添加所有文件（.gitignore 会自动排除不需要的文件）
git add .

# 创建初始提交
git commit -m "Initial commit: eSL model training framework"
```

## 步骤 3: 添加远程仓库并推送

**替换 `你的仓库名` 为你实际创建的仓库名（通常是 `SEE600K-eSL`）**

```bash
# 添加远程仓库（使用 SSH 地址）
git remote add origin git@github.com:Jacksonha7/你的仓库名.git

# 查看远程仓库配置
git remote -v

# 推送到 GitHub
git push -u origin master
```

**注意**: 如果 GitHub 默认分支是 `main` 而不是 `master`，使用：
```bash
git push -u origin main
```

如果遇到分支名不匹配的问题，可以重命名本地分支：
```bash
git branch -M main
git push -u origin main
```

## 步骤 4: 验证上传成功

访问你的 GitHub 仓库页面：
```
https://github.com/Jacksonha7/你的仓库名
```

应该能看到所有文件已成功上传。

## 完整命令序列（复制粘贴版）

```bash
cd /hpc2hdd/home/jhe307/Event_ws/SEE600K-eSL

# 1. 添加文件
git add .

# 2. 提交
git commit -m "Initial commit: eSL model training framework"

# 3. 添加远程仓库（替换为你的仓库名）
git remote add origin git@github.com:Jacksonha7/SEE600K-eSL.git

# 4. 推送（如果默认分支是 main，先运行: git branch -M main）
git push -u origin master
# 或
git push -u origin main
```

## 常见问题

### Q: 如果提示 "remote origin already exists"？
A: 说明已经添加过远程仓库，可以：
```bash
# 查看当前远程仓库
git remote -v

# 如果需要修改，先删除再添加
git remote remove origin
git remote add origin git@github.com:Jacksonha7/你的仓库名.git
```

### Q: 如果推送时提示分支名不匹配？
A: 
```bash
# 查看当前分支
git branch

# 重命名为 main（如果 GitHub 使用 main）
git branch -M main
git push -u origin main
```

### Q: 如何查看推送是否成功？
A: 访问 GitHub 仓库页面，或运行：
```bash
git remote show origin
```
