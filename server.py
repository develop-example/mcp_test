
from datetime import datetime
import platform
import json

from mcp.server.mcpserver import MCPServer

# 创建 MCP Server 实例
mcp = MCPServer("SystemInfoServer")


@mcp.resource("system://info")
def system_info() -> str:
    """提供当前系统的基础信息。"""
    return json.dumps({
        "system": platform.system(),
        "release": platform.release(),
        "python": platform.python_version()
    }, ensure_ascii=False, indent=2)


@mcp.prompt()
def code_review(code: str) -> str:
    """生成 Python 代码审查提示词。"""
    return f"""
    请分析下面的 Python 代码：

    1. 检查代码逻辑
    2. 检查潜在 Bug
    3. 分析性能问题
    4. 提出优化建议

    代码：

    {code}
    """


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
