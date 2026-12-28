# uv 安装教程

[uv](https://github.com/astral-sh/uv) 是由 [Astral](https://astral.sh/)（Ruff 的作者）用 Rust 编写的极速 Python 包和项目管理器，速度比 pip 快 10-100 倍，可替代 `pip`、`pip-tools`、`virtualenv`、`pyenv`、`poetry` 等工具。

## 系统要求

- 支持 macOS、Linux、Windows
- 支持 x86_64 和 ARM64 架构
- 无需预先安装 Python（uv 可自动管理 Python 版本）

## 安装方式

### 方式一：官方安装脚本（推荐）

**macOS / Linux：**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows（PowerShell）：**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

安装脚本会将 `uv` 安装到 `~/.local/bin`，并确保该目录在 `PATH` 中。

### 方式二：Homebrew（macOS / Linux）

```bash
brew install uv
```

### 方式三：pip 安装

```bash
pipx install uv
```

或：

```bash
pip install uv
```

> 注意：用 pip 安装的 uv 版本更新需要手动升级。

### 方式四：npm（需已安装 Node.js）

```bash
npm install -g uv
```

## 验证安装

```bash
uv --version
```

输出类似：

```
uv 0.5.0
```

如果提示 `command not found`，请确认 `~/.local/bin`（或对应安装目录）已加入 `PATH`：

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc   # zsh
# 或
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc  # bash
source ~/.zshrc
```

## 常用命令速查

### 项目管理

```bash
uv init myproject      # 初始化新项目（生成 pyproject.toml）
cd myproject
uv add requests        # 添加依赖（类似 pip install + 写入 pyproject.toml）
uv remove requests     # 移除依赖
uv sync                # 同步环境，按锁定文件安装依赖
uv run main.py         # 在项目环境中运行脚本（自动创建虚拟环境）
uv lock                # 仅更新 uv.lock 锁定文件
```

### 运行脚本

```bash
uv run --with requests script.py   # 临时引入依赖运行脚本
```

### Python 版本管理

```bash
uv python list                 # 列出可用 Python 版本
uv python install 3.12         # 安装指定 Python 版本
uv python pin 3.12             # 为当前项目固定 Python 版本
```

### 包管理（替代 pip）

```bash
uv pip install requests        # 类似 pip install
uv pip list                    # 列出已安装包
uv venv                        # 创建虚拟环境（替代 virtualenv）
```

### 构建与分发

```bash
uv build                       # 构建包（sdist + wheel）
uv publish                     # 发布到 PyPI
```

## 升级与卸载

```bash
# 升级
uv self update        # 通过官方脚本安装时
brew upgrade uv       # 通过 Homebrew 安装时

# 卸载（官方脚本安装的）
curl -LsSf https://astral.sh/uv/uninstall.sh | sh
```

## 参考文档

- 官方文档：https://docs.astral.sh/uv/
- GitHub：https://github.com/astral-sh/uv
