# MCP example

### MCP 的整体架构
1. MCP概念：MCP（Model Context Protocol）是一种让 AI 应用连接外部工具、数据和服务的开放协议。

2. MCP系统架构
- 架构分为三个部分：

| 组件 |	职责 |	示例 |
| ----------- | ----------- | ----------- |
| MCP Host |	AI 应用宿主 |	Claude Desktop、Cursor |
| MCP Client |	建立 MCP 连接 |	协议客户端 |
| MCP Server |	提供工具和数据 |	Python MCP Server |

```
           用户
            |
            v
       AI Application
        (MCP Host)
            |
            v
        MCP Client
            |
       JSON-RPC 2.0
            |
            v
        MCP Server
            |
      +-----+------+
      |     |      |
     Tool Resource Prompt
      |     |      |
      v     v      v
    Python 数据库  模板
    函数
```

3. MCP三种核心能力

| 能力	| 含义	| 举例 |
| ----------- | ----------- | ----------- |
| Tools |	可执行的工具 |	查询 GPU、执行 SQL |
| Resources |	可读取的数据 |	系统配置、文件内容 |
| Prompts |	可复用的提示模板 |	代码分析模板 |

可以简单理解为：
- Tools：让 AI 能做事情。
- Resources：让 AI 能读取信息。
- Prompts：让 AI 有可复用的工作模板。

另外还有 Sampling、Elicitation、Roots 等协议能力，后续再深入。

### MCP test
- server
```
uv run python server.py
```

- client
```
uv run python client.py
```

### codex接入MCP
- 整体架构
![alt text](./pic/arch.png)

- 配置codex(命令行注册)
```
codex mcp add my-python-server -- \
full_path/mcp_test/.venv/bin/python \
full_path/mcp_test/server.py
```

| 参数	| 作用 |
| ----- | ------ |
| codex mcp add	| 添加 MCP Server |
| my-python-server |	自定义服务名称 |
|--	| 分隔 Codex 参数与服务启动命令 |
| .venv/bin/python |	指定 Python 解释器 |
| server.py |	指定 MCP Server 程序 |

- codex测试MCP

![alt text](./pic/mcp.png)