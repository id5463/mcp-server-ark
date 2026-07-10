"""Ark Agent Plan MCP Server — LLM/Embedding/Image Gen"""
import json, os, requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ark-agent-plan")
API_KEY = os.environ.get("ARK_API_KEY", "")
BASE = "https://ark.cn-beijing.volces.com/api/plan/v3"

def _h():
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

MODELS = ["glm-5.1", "kimi-k2.6", "deepseek-v4-pro", "deepseek-v4-flash",
          "doubao-seed-2.0-pro", "doubao-seed-2.0-lite", "doubao-seed-2.0-code",
          "doubao-seed-2.0-mini", "minimax-m2.7", "minimax-m3"]

@mcp.tool()
def ark_chat(prompt: str, model: str = "glm-5.1") -> str:
    """调用 Ark Agent Plan 大模型对话。支持的模型: glm-5.1, deepseek-v4-flash, doubao-seed-2.0-pro 等"""
    r = requests.post(f"{BASE}/chat/completions", headers=_h(), json={"model": model, "messages": [{"role": "user", "content": prompt}]}, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

@mcp.tool()
def ark_embed(text: str) -> str:
    """将文本转为向量嵌入（2048维）"""
    r = requests.post(f"{BASE}/embeddings", headers=_h(), json={"model": "doubao-embedding-vision", "input": [text]}, timeout=30)
    r.raise_for_status()
    data = r.json()["data"][0]["embedding"]
    return json.dumps({"dimension": len(data), "vector_sample": data[:5]})

@mcp.tool()
def ark_image(prompt: str) -> str:
    """用 AI 生成图片"""
    r = requests.post(f"{BASE}/images/generations", headers=_h(), json={"model": "doubao-seedream-5.0-lite", "prompt": prompt}, timeout=60)
    r.raise_for_status()
    return json.dumps(r.json(), ensure_ascii=False)

@mcp.tool()
def ark_models() -> str:
    """列出可用的模型列表"""
    return json.dumps(MODELS, ensure_ascii=False)

if __name__ == "__main__":
    mcp.run(transport="stdio")
