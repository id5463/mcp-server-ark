# MCP Server — Ark Agent Plan

调用火山引擎 Ark Agent Plan API 的大模型对话、向量嵌入、图片生成 MCP 服务器。

## 安装

```bash
pip install -r requirements.txt
```

## 配置

设置环境变量：

```bash
# Windows PowerShell
$env:ARK_API_KEY = "your-ark-api-key"

# 或在 opencode.jsonc 的 env 字段中设置
```

## 使用

在 `opencode.jsonc` 中添加：

```jsonc
{
  "mcpServers": {
    "ark-agent-plan": {
      "type": "stdio",
      "command": "python",
      "args": ["path/to/ark_mcp.py"],
      "env": {
        "ARK_API_KEY": "your-ark-api-key"
      }
    }
  }
}
```

## 工具

| 工具 | 说明 |
|------|------|
| `ark_chat(prompt, model)` | 调用大模型对话 |
| `ark_embed(text)` | 文本转向量嵌入 |
| `ark_image(prompt)` | AI 图片生成 |
| `ark_models()` | 列出可用模型 |
