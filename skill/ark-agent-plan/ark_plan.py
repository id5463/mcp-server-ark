"""
Ark Agent Plan API — Simple Python wrapper.
Usage:
    python ark_plan.py chat "hello" --model glm-5.1
    python ark_plan.py embed "hello world" "你好"
    python ark_plan.py image "a cat on a windowsill"
"""

import os, sys, json, requests

API_KEY = os.environ.get("ARK_API_KEY", "")
BASE_URL = "https://ark.cn-beijing.volces.com/api/plan/v3"

def _headers():
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

def chat(prompt, model="glm-5.1"):
    r = requests.post(f"{BASE_URL}/chat/completions", headers=_headers(), json={
        "model": model, "messages": [{"role": "user", "content": prompt}]
    })
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

def embed(texts, model="doubao-embedding-vision"):
    if isinstance(texts, str):
        texts = [texts]
    r = requests.post(f"{BASE_URL}/embeddings", headers=_headers(), json={
        "model": model, "input": texts
    })
    r.raise_for_status()
    return [d["embedding"] for d in r.json()["data"]]

def image(prompt, model="doubao-seedream-5.0-lite"):
    r = requests.post(f"{BASE_URL}/images/generations", headers=_headers(), json={
        "model": model, "prompt": prompt
    })
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python ark_plan.py <chat|embed|image> <input...> [--model MODEL]")
        sys.exit(1)

    cmd = sys.argv[1]
    model = "glm-5.1"
    args = []
    for a in sys.argv[2:]:
        if a == "--model" and sys.argv.index(a) + 1 < len(sys.argv):
            model = sys.argv[sys.argv.index(a) + 1]
        elif not a.startswith("--"):
            args.append(a)

    if not API_KEY:
        print("Error: ARK_API_KEY not set")
        sys.exit(1)

    if cmd == "chat":
        print(chat(" ".join(args), model))
    elif cmd == "embed":
        vecs = embed(args, model)
        for i, v in enumerate(vecs):
            print(f"[{i}] dim={len(v)} first5={v[:5]}")
    elif cmd == "image":
        print(json.dumps(image(" ".join(args), model), indent=2, ensure_ascii=False))
    else:
        print(f"Unknown command: {cmd}")
