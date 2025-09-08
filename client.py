import asyncio
import sys
import json
from pathlib import Path
from typing import Any, Optional

from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


def _extract_text_from_call_tool_result(result: Any) -> Optional[str]:
    """
    CallToolResult benzeri bir nesneden ilk metin içeriğini çıkarmayı dener.
    Bulunamazsa None döner.
    """

    content = getattr(result, "content", None)
    if isinstance(content, list) and content:
        first = content[0]
        text = getattr(first, "text", None)
        if isinstance(text, str):
            return text
    return None


async def call_get_documentation_from_database() -> None:
    """
    `main.py` içindeki MCP sunucusunu stdio üzerinden başlatır ve
    `get_documentation_from_database` aracını çağırıp sonucunu yazdırır.
    """

    server_script = str((Path(__file__).resolve().parent / "main.py").as_posix())
    params = StdioServerParameters(
        command=sys.executable,
        args=[server_script],
    )

    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            # Çağrıdan önce araçları listele
            tools_info = await session.list_tools()
            print("Kullanılabilir araçlar:")
            try:
                for tool in getattr(tools_info, "tools", []):
                    print(f"- {getattr(tool, 'name', str(tool))}")
            except Exception:  # Yapı farklıysa geri dönüş
                print(tools_info)
            response = await session.call_tool(
                name="get_documentation_from_database",
                arguments={},
            )
            text = _extract_text_from_call_tool_result(response)
            if text is None:
                print(response)
                return
            try:
                parsed = json.loads(text)
                print(json.dumps(parsed, indent=2, ensure_ascii=False))
            except json.JSONDecodeError:
                print(text)


if __name__ == "__main__":
    try:
        asyncio.run(call_get_documentation_from_database())
    except KeyboardInterrupt:
        print("\nİstemci kullanıcı tarafından iptal edildi.")