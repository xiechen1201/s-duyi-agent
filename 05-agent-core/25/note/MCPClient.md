# MCPClient.md

如何实现一个 MCP 的 Client。

MCP 就是一个通信信息：角色，角色如何通信，通信方式。

## Stdio

客户端 Client 进程 -> 启动 -> Server 服务器 进程

Client 就是父进程，Server 就是子进程，才能做到进程间通信。

## HTTP

相比 Stdio 是单向的，基于 HTTP，每一次都是一个请求，只不过这些请求都在一个 TCP 链接中。

## 封装