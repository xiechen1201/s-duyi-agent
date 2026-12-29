# UV 安装教程

> UV 是由 [Astral](https://astral.sh/)（Ruff 的开发者）推出的极速 Python 包和项目管理器，用 Rust 编写，比 pip / Poetry / pip-tools 快 10-100 倍。它集 venv 管理、依赖解析、包安装、Python 版本管理于一体。

---

## 一、环境要求

| 项目 | 要求 |
| ---- | ---- |
| 操作系统 | macOS、Linux、Windows |
| 架构 | x86_64、aarch64（Apple Silicon 原生支持） |
| 网络 | 可访问 astral.sh / GitHub / PyPI（任选其一） |

---

## 二、安装方式

### 方式 1：官方独立安装脚本（推荐）

**macOS / Linux：**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows（PowerShell）：**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

安装后，**重新打开终端**或执行：

```bash
source ~/.bashrc    # Bash
source ~/.zshrc     # Zsh
```

> 脚本会把 `uv` 安装到 `~/.local/bin`，并自动加入 `PATH`。

---

### 方式 2：通过 pip / pipx 安装

```bash
pip install uv
# 或（推荐，隔离环境）
pipx install uv
```

升级：

```bash
pip install -U uv
```

---

### 方式 3：通过 Homebrew（macOS / Linux）

```bash
brew install uv
```

---

### 方式 4：通过 Cargo（Rust 环境）

```bash
cargo install --locked uv
```

---

### 方式 5：通过 asdf（版本管理插件）

```bash
asdf plugin add uv
asdf list all uv
asdf install uv latest
asdf global uv latest
```

---

## 三、验证安装

```bash
uv --version
```

预期输出类似：

```text
uv 0.4.x
```

如果提示 `command not found`，请确认 `~/.local/bin` 在 `PATH` 中：

```bash
echo $PATH
# 若没有，可追加：
export PATH="$HOME/.local/bin:$PATH"
```

---

## 四、常用命令速览

### 1. 初始化项目

```bash
uv init my-project    # 创建项目（生成 pyproject.toml）
cd my-project
```

### 2. 创建虚拟环境

```bash
uv venv               # 在当前目录创建 .venv
```

### 3. 添加 / 移除依赖

```bash
uv add requests       # 添加依赖并锁定
uv remove requests    # 移除依赖
```

### 4. 同步环境（安装 lock 文件中的依赖）

```bash
uv sync
```

### 5. 运行代码 / 命令

```bash
uv run app.py              # 自动创建/同步 venv 后运行
uv run --with pandas script.py   # 临时引入额外依赖
```

### 6. 执行 Python 工具（类似 pipx）

```bash
uvx ruff check .          # 临时运行 ruff
uvx black .
```

### 7. 管理 Python 版本

```bash
uv python install 3.12    # 安装指定的 Python 版本
uv python list            # 查看可用版本
```

### 8. 依赖锁定

```bash
uv lock           # 生成/更新 uv.lock
uv lock --upgrade # 升级所有依赖并重新锁定
```

---

## 五、卸载

- **脚本安装**：重新运行安装脚本并加 `--uninstall`：

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh -s -- --uninstall
  ```

- **pip 安装**：

  ```bash
  pip uninstall uv
  ```

- **Homebrew**：

  ```bash
  brew uninstall uv
  ```

---

## 六、常见问题（FAQ）

**Q1: 安装后 `uv` 命令找不到？**
A: 重新打开终端；或确认 `~/.local/bin`（或对应安装目录）在 `$PATH` 中。

**Q2: 公司内网访问 astral.sh 受限？**
A: 改用 `pip install uv` 并配置内部镜像源：

```bash
pip install uv -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**Q3: uv 和 venv / poetry / pip-tools 可以混用吗？**
A: 可以。`uv` 兼容标准虚拟环境，`uv pip install` 可作为 pip 的 drop-in 替换使用。

**Q4: 如何配置镜像源？**
A: 环境变量方式：

```bash
export UV_INDEX_URL=https://pypi.org/simple
# 或使用国内镜像
export UV_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple
```

或在 `pyproject.toml` 中：

```toml
[[tool.uv.index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple"
default = true
```

---

## 参考资料

- 官方文档：<https://docs.astral.sh/uv/>
- GitHub 仓库：<https://github.com/astral-sh/uv>
- 官方博客：<https://astral.sh/blog>
