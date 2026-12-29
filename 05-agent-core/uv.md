# uv 安装教程

[uv](https://github.com/astral-sh/uv) 是由 [Astral](https://astral.sh/)（Ruff 的开发者）用 Rust 编写的极速 Python 包与项目管理器，可以替代 `pip`、`pip-tools`、`venv`、`pipx`、`pyenv`、`poetry` 等工具。

---

## 一、系统要求

- macOS / Linux / Windows
- 需要已安装 Python（或使用 uv 自带的环境管理功能自动安装 Python）
- 建议安装 uv 1.x 稳定版

---

## 二、安装方法

### 方法 1：官方安装脚本（推荐）

macOS / Linux：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows（PowerShell）：

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

安装完成后重启终端，或手动将安装目录加入 `PATH`：

```bash
# 默认安装路径
# ~/.local/bin  (macOS / Linux)
# %USERPROFILE%\.local\bin  (Windows)
export PATH="$HOME/.local/bin:$PATH"
```

### 方法 2：使用包管理器

**Homebrew（macOS / Linux）**

```bash
brew install uv
```

**Nix**

```bash
nix profile install nixpkgs#uv
```

**Cargo**

```bash
cargo install uv
```

**Scoop（Windows）**

```bash
scoop install uv
```

**Winget（Windows）**

```bash
winget install astral-sh.uv
```

**APT / DEB（Debian / Ubuntu）**

```bash
# 添加签名密钥
sudo mkdir -p -m 755 /usr/share/keyrings
curl -fsSL https://apt.astral.sh/key.gpg | sudo gpg --dearmor -o /usr/share/keyrings/astral.gpg

# 添加 apt 源
echo "deb [signed-by=/usr/share/keyrings/astral.gpg] https://apt.astral.sh/sh uv main" | \
  sudo tee /etc/apt/sources.list.d/astral-sh-deny.gpg
sudo apt update
sudo apt install uv
```

> 注意：apt 源的更新频率较低，生产环境建议使用官方脚本或 Homebrew。

### 方法 3：使用 pip 安装（不推荐）

```bash
pip install uv
pipx install uv
```

> uv 团队不推荐使用 pip 安装 uv，因为无法享受自动更新与更快的启动方式。

---

## 三、验证安装

```bash
uv --version
```

正常输出示例：

```
uv 0.5.x
```

查看帮助：

```bash
uv --help
```

---

## 四、快速上手（安装后可选）

### 1. 安装/管理 Python 版本

```bash
uv python install 3.12        # 安装指定版本
uv python list                # 查看可用版本
uv python pin 3.12            # 为当前项目锁定版本
```

### 2. 创建虚拟环境

```bash
uv venv                       # 在当前目录创建 .venv
uv venv --python 3.12         # 指定 Python 版本创建
```

### 3. 安装依赖

```bash
uv pip install requests       # 向当前 venv 安装包
uv pip list                   # 查看已安装包
uv pip freeze                 # 导出依赖清单
```

### 4. 运行脚本（自动处理依赖）

在脚本头部声明依赖，直接运行：

```bash
uv run my_script.py
```

```python
# /// script
# dependencies = [
#   "requests>=2.31",
# ]
# ///
import requests
print(requests.get("https://example.com").status_code)
```

### 5. 项目工作流（uv init / uv add / uv sync）

```bash
uv init my-project            # 初始化新项目
cd my-project
uv add requests               # 添加依赖并锁定
uv add --dev pytest           # 添加开发依赖
uv sync                       # 根据 uv.lock 同步环境
uv run main.py                # 在环境中运行
```

### 6. 安装 CLI 工具

```bash
uvx ruff --version            # 直接运行工具（临时环境）
uv tool install ruff          # 全局安装 CLI 工具
```

---

## 五、常用配置

配置文件位于 `uv.toml` 或 `pyproject.toml` 中：

```toml
# pyproject.toml
[tool.uv]
# 默认 Python 版本
default-python-version = "3.12"

# 缓存目录
# cache-dir = "~/.cache/uv"
```

查看配置：

```bash
uv config list
```

---

## 六、更新与卸载

**更新**

```bash
uv self update          # 官方脚本安装的可用
brew upgrade uv         # Homebrew 用户
```

**卸载**

```bash
# 官方脚本安装：删除二进制文件
rm ~/.local/bin/uv
# Homebrew 安装
brew uninstall uv
```

---

## 参考链接

- 官方文档：https://docs.astral.sh/uv/
- GitHub 仓库：https://github.com/astral-sh/uv
