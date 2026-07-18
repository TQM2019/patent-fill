# 安装指南

## 系统要求

- Python 3.9+
- pip (Python 包管理器)
- git

## 安装步骤

### 方式一：从 GitHub 克隆（推荐）

```bash
# 克隆仓库
git clone https://github.com/TQM2019/patent-fill-skill.git

# 进入目录
cd patent-fill-skill

# 安装依赖
pip install -r requirements.txt
```

### 方式二：作为 MiMoCode Skill 安装

```bash
# 创建 skills 目录（如果不存在）
mkdir -p ~/.mimocode/skills

# 克隆到 skills 目录
git clone https://github.com/TQM2019/patent-fill-skill.git ~/.mimocode/skills/patent-fill-skill

# 安装依赖
pip install -r ~/.mimocode/skills/patent-fill-skill/requirements.txt
```

### 方式三：下载 ZIP

1. 访问 https://github.com/TQM2019/patent-fill-skill
2. 点击 "Code" → "Download ZIP"
3. 解压到任意目录
4. 安装依赖：
   ```bash
   cd patent-fill-skill
   pip install -r requirements.txt
   ```

## 依赖说明

### 必需依赖

| 包名 | 版本 | 用途 |
|------|------|------|
| python-docx | >=0.8.11 | Word 文档读写 |
| pdfplumber | >=0.9.0 | PDF 文本提取 |

### 可选依赖

| 包名 | 用途 |
|------|------|
| playwright | 国知局网页检索（如需自动查新） |

安装可选依赖：
```bash
pip install playwright
python -m playwright install chromium
```

## 验证安装

```bash
# 检查 Python 版本
python3 --version

# 检查依赖是否安装
python3 -c "import docx; import pdfplumber; print('依赖安装成功')"

# 测试脚本
python3 scripts/fill_template.py --help
```

## 常见安装问题

### 问题 1：pip 命令未找到

```bash
# 使用 pip3
pip3 install -r requirements.txt

# 或者使用 python -m pip
python3 -m pip install -r requirements.txt
```

### 问题 2：权限错误

```bash
# 使用用户安装
pip install --user -r requirements.txt

# 或者使用 sudo（不推荐）
sudo pip install -r requirements.txt
```

### 问题 3：python-docx 安装失败

```bash
# macOS 需要先安装 Xcode 命令行工具
xcode-select --install

# 然后重新安装
pip install python-docx
```

### 问题 4：pdfplumber 安装失败

```bash
# 需要先安装系统依赖
# macOS
brew install poppler

# Ubuntu/Debian
sudo apt-get install poppler-utils

# 然后重新安装
pip install pdfplumber
```

## 卸载

```bash
# 删除项目目录
rm -rf patent-fill-skill

# 卸载依赖
pip uninstall python-docx pdfplumber
```

## 下一步

安装完成后，请查看 [USAGE.md](USAGE.md) 了解如何使用。
