
from datetime import datetime
import platform

from mcp.server.mcpserver import MCPServer

# 创建 MCP Server 实例
mcp = MCPServer("SystemInfoServer")


@mcp.tool()
def get_current_time() -> str:
    """获取当前系统时间。"""
    return datetime.now().astimezone().isoformat()


@mcp.tool()
def get_python_version() -> str:
    """获取当前 Python 版本和操作系统信息。"""
    return (
        f"Python: {platform.python_version()}, "
        f"OS: {platform.system()} {platform.release()}"
    )


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """计算两个数字之和。"""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
