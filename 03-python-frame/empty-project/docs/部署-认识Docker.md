# 部署-认识Docker

## 运行时的问题

例如给你一台新的服务器，空空如也。

- git clone
- 安装 Python
- 安装 uv
- 安装依赖
- 启动服务

随着应用规模的增大，以上步骤会越来越繁琐。早期就是这么做的。

# Docker

1、Dockerfile

```dockerfile
# 依赖轻量级python镜像，比完整镜像小90%，提升构建速度和构建产物的大小
FROM python:3.14-slim AS builder

# WORKDIR：设置工作目录，如果目录不存在则自动创建
WORKDIR /app

# RUN：安装 uv，RUN命令在镜像构建过程中执行
RUN pip install uv -i https://mirrors.aliyun.com/pypi/simple/
# 设置环境变量UV_INDEX_URL，后续uv使用该镜像源
ENV UV_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple
# 以下两行是为了提升构建性能的，现在不用管它
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# 将当前目录下的所有文件复制到镜像的 /app 目录中
COPY . .

# --mount=type=cache,target=/root/.cache/uv 为了提升构建性能，可选，现在不管
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-editable


# ============================================================================

# 开启全新环境
FROM python:3.14-slim

WORKDIR /app

# 将 builder 阶段的 /app/.venv 目录复制到当前镜像的 /app/.venv 目录中
COPY --from=builder /app/.venv /app/.venv

# 将虚拟环境目录加入到PATH变量
ENV PATH="/app/.venv/bin:$PATH"

# 描述信息，可使用 docker image inspect <镜像名>:<tag> 查看
EXPOSE 8080

# CMD：将来启动镜像时需要执行的命令
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

构建镜像

```bash
docker build -t docker-fast-api-demo:latest .
```

2、镜像

通过 Dockerfile 构建镜像。Dockerfile 是构建镜像的脚本文件，用于描述如何产生一个镜像文件。

理解为一个干干净净还没有运行的操作系统，包含运行需要的一切。

类 =》实例

镜像 =》容器（一个镜像可以启动多个容器）

3、容器

一个镜像可以启动多个容器。

```bash
docker run -d \
  --name my-app \
  -p 9090:8080 \
  -e environment=production \
  --restart unless-stopped \
  --memory=512m \
  --cpus=1 \
  <镜像名>:<tag>
```

## Fastapi 项目落地

58:00