---
name: ark-agent-plan
description: "Call Volcengine Ark Agent Plan models via API. Use for chat, embeddings, and image generation through the Agent Plan subscription. Supports models: glm-5.1, kimi-k2.6, deepseek-v4-pro, deepseek-v4-flash, doubao-seed-2.0-pro, doubao-seed-2.0-lite, doubao-seed-2.0-code, doubao-seed-2.0-mini, minimax-m2.7, minimax-m3, doubao-embedding-vision, doubao-seedream-5.0-lite."
version: 1.0.0
author: OpenCode
license: MIT
platforms: [all]
metadata:
  tags: [volcengine, ark, agent-plan, llm, embedding, image-generation]
---

# Ark Agent Plan API Skill

Call Volcengine Ark models through the **Agent Plan** subscription.

## Key Difference from Standard Ark API

| | Standard API | Agent Plan |
|---|---|---|
| Base URL | `https://ark.cn-beijing.volces.com/api/v3` | `https://ark.cn-beijing.volces.com/api/plan/v3` |
| Auth | `Bearer $ARK_API_KEY` | `Bearer $ARK_API_KEY` (same) |
| Billing | Per-token | AFP (Agent Fuel Points) |

## Available Models

| Category | Model | Notes |
|----------|-------|-------|
| Text (fast) | `doubao-seed-2.0-mini` | |
| Text (standard) | `doubao-seed-2.0-lite` | |
| Text (standard) | `deepseek-v4-flash` | |
| Text (advanced) | `doubao-seed-2.0-code` | |
| Text (advanced) | `doubao-seed-2.0-pro` | |
| Text (advanced) | `deepseek-v4-pro` | |
| Text (advanced) | `minimax-m2.7` | |
| Text (advanced) | `minimax-m3` | |
| Text (advanced) | `glm-5.1` | |
| Text (advanced) | `kimi-k2.6` | |
| Embedding | `doubao-embedding-vision` | 2048-dim, supports image input |
| Image Gen | `doubao-seedream-5.0-lite` | |

## Usage

### Chat (Text Generation)

```python
import requests

resp = requests.post(
    "https://ark.cn-beijing.volces.com/api/plan/v3/chat/completions",
    headers={
        "Authorization": "Bearer $ARK_API_KEY",
        "Content-Type": "application/json"
    },
    json={
        "model": "glm-5.1",
        "messages": [{"role": "user", "content": "Hello"}]
    }
)
print(resp.json()["choices"][0]["message"]["content"])
```

### Embeddings (Vectorization)

```python
resp = requests.post(
    "https://ark.cn-beijing.volces.com/api/plan/v3/embeddings",
    headers={
        "Authorization": "Bearer $ARK_API_KEY",
        "Content-Type": "application/json"
    },
    json={
        "model": "doubao-embedding-vision",
        "input": ["hello world", "你好世界"]
    }
)
data = resp.json()
print(f"维度: {len(data['data'][0]['embedding'])}")  # 2048
```

### Image Generation

```python
resp = requests.post(
    "https://ark.cn-beijing.volces.com/api/plan/v3/images/generations",
    headers={
        "Authorization": "Bearer $ARK_API_KEY",
        "Content-Type": "application/json"
    },
    json={
        "model": "doubao-seedream-5.0-lite",
        "prompt": "一只猫坐在窗台上"
    }
)
print(resp.json())
```

## Setup

1. Get API Key from [Volcengine Console](https://console.volcengine.com/ark/region:ark+cn-beijing/apikey)
2. Set environment variable: `$env:ARK_API_KEY="ark-xxxxxxxx"` (Windows) or `export ARK_API_KEY="ark-xxxxxxxx"` (Linux/Mac)

## Important Notes

- Do NOT use the standard `/api/v3/` path — it will incur extra charges outside your Agent Plan.
- Text generation and embedding models cannot use direct API calls in non-AI-tool contexts per ToS. Use through supported tools (OpenCode, Claude Code, etc.).
- Multimodal input (image recognition) is not currently available in Agent Plan. Use standard Ark API or direct model provider APIs for vision tasks.
