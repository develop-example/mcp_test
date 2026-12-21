
import asyncio

from mcp import Client
from server import mcp


async def main():

    # 直接连接本地 MCP Server 对象
    async with Client(mcp) as client:

        # 获取可用工具
        tools = await client.list_tools()

        print("可用工具：")
        for tool in tools.tools:
            print(tool.name, tool.description)

        # 调用工具
        result = await client.call_tool(
            "add_numbers",
            {
                "a": 10,
                "b": 20
            }
        )

        print("\n执行结果：")
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
