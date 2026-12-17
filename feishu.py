import json
import os
import re
from http.client import HTTPException, HTTPSConnection

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("feishu")


@mcp.tool()
def send_message(message: str, at_all: bool = False) -> str:
    """向已配置的飞书群发送文本。仅在用户明确要求 @所有人 时将 at_all 设为 true。"""
    if not message.strip():
        raise ValueError("消息不能为空")
    webhook = os.environ.get("FEISHU_WEBHOOK_URL", "").strip()
    target = re.fullmatch(r"https://open\.feishu\.cn(/open-apis/bot/v2/hook/[a-zA-Z0-9_-]+)", webhook)
    if not target:
        raise ValueError("请在 .codex/config.toml 的 [mcp_servers.feishu.env] 中填写有效的 FEISHU_WEBHOOK_URL")

    if at_all:
        message = f'<at user_id="all">所有人</at> {message}'
    payload = {"msg_type": "text", "content": {"text": message}}
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    connection = HTTPSConnection("open.feishu.cn", timeout=10)
    try:
        connection.request("POST", target.group(1), body, {"Content-Type": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise RuntimeError(f"飞书返回 HTTP {response.status}")
        result = json.loads(response.read())
    except (OSError, HTTPException, ValueError):
        raise RuntimeError("网络异常或飞书响应无效，请确认群内是否收到消息后再重试") from None
    finally:
        connection.close()

    code = result.get("code") if isinstance(result, dict) else None
    if type(code) is not int:
        raise RuntimeError("飞书响应缺少有效状态码")
    if code != 0:
        raise RuntimeError(f"飞书拒绝了消息，错误码：{code}")
    return "飞书已接受消息"


if __name__ == "__main__":
    mcp.run()
