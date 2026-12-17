# 飞书 MCP

让 Codex 通过飞书群自定义机器人发送文本消息，默认不 @任何人。

1. 在飞书目标群添加[自定义机器人](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot?lang=zh-CN)，复制 Webhook 地址。此脚本不支持签名校验。
2. 在本目录用 Python 3.10 或更高版本安装依赖，并打印解释器和脚本的绝对路径：

   ```sh
   python -m pip install "mcp>=1.8.1,<2"
   python -c "import sys, pathlib; print(sys.executable); print(pathlib.Path('feishu.py').resolve())"
   ```

3. 在用户目录的 `~/.codex/config.toml` 中追加以下配置。用上一步输出的两行分别替换两个路径，再填入 Webhook。不要把密钥提交到 Git。

   ```toml
   [mcp_servers.feishu]
   command = 'Python 解释器绝对路径'
   args = ['-B', '-X', 'utf8', 'feishu.py 绝对路径']

   [mcp_servers.feishu.env]
   FEISHU_WEBHOOK_URL = '飞书机器人 Webhook 地址'
   ```

4. 新开 Codex 会话，输入「用飞书发送一条测试消息」。如需提醒全群，请明确要求「@所有人」（`at_all=true`），并确保群内已开启该权限。
