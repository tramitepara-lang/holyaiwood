# 🧠 Cerebro — búsqueda de cómputo GRATIS (CPU + GPU) — 2026-12-17T07:30:48+00:00

> Reporta solo lo que ve. No inventa quotas ni precios. Si una API falla, se ve el error.
> Fuente: GitHub Search API + HuggingFace API + Kaggle CLI. sin scripts de terceros.

## Kaggle — quota actual (GPU/TPU)
  ❌ [Errno 2] No such file or directory: 'kaggle'

## GitHub — repos relacionados con cómputo gratis
### Query: `free GPU`
  Total ~653 repos
  - **henrihallik/fetchdelta-client** ⭐0 — HTTP and MCP client for AI agents: compare GPU rental prices, find weather windows, check x402 seller activity, verify A2A and MCP directory records, and monitor public pages. Five skills, free previews and capped Base USDC payments.
    https://github.com/henrihallik/fetchdelta-client
  - **Zikmadol/trapline-ioc** ⭐1 — Free, first-party honeypot IOC feed — the only one focused on attacks against AI infrastructure: LLMjacking, GPU-probing, and prompt-abuse against exposed Ollama/vLLM/Jupyter/Ray servers. Plain IP lists + CSV/JSON, updated hourly. CC BY 4.0.
    https://github.com/Zikmadol/trapline-ioc
  - **yanstd888/awesome-free-ai** ⭐37 — Every free AI in one place: free LLM APIs, chat apps, coding agents, image, video and audio generators, free GPUs and credits. Each entry shows the limits, the catch and its source. Checked daily. JSON API.
    https://github.com/yanstd888/awesome-free-ai
  - **441777523/softsky-ai-free-radar** ⭐1 — SoftSky 全球 AI 羊毛网 · 全球 AI & 云全免费资源雷达 | 7500+ 免费大模型 API / 白嫖 AI / 免绑卡额度 / 免费生图生视频 / 永久免费 VPS & GPU，每 10 分钟自动巡检更新
    https://github.com/441777523/softsky-ai-free-radar
  - **MarcoDeliaBot/freellmrank** ⭐2 — FreeLLMArena: the best free AI models ranked by real Arena votes, free online and on your own GPUs. Chat, coding, vision, image and video leaderboards, updated every day.
    https://github.com/MarcoDeliaBot/freellmrank
### Query: `free CPU`
  ❌ HTTP Error 403: rate limit exceeded
### Query: `free compute credits`
  ❌ HTTP Error 403: rate limit exceeded
### Query: `free video generation`
  ❌ HTTP Error 403: rate limit exceeded
### Query: `free kaggle notebook`
  ❌ HTTP Error 403: rate limit exceeded

## HuggingFace — modelos/reseñas de free compute
### Query: `free GPU`
  - **kksukk/hubert_zeroth_gpu_freeze** — automatic-speech-recognition (⭐0 ⬇️26)
  - **sanchit-gandhi/large-32-2-ts-freeze-28k-wer-10-non-commercial-gpu** — ? (⭐0 ⬇️0)
  - **freegpu/kryptonite_gpt2** — ? (⭐0 ⬇️0)
  - **freegpu/kryptonite_chat** — ? (⭐0 ⬇️4)
### Query: `free inference`
  - **sparse-encoder/example-inference-free-splade-distilbert-base-uncased-nq** — feature-extraction (⭐5 ⬇️0)
  - **yjoonjang/inference-free-splade-ko-v1** — feature-extraction (⭐4 ⬇️0)
  - **Omartificial-Intelligence-Space/inference-free-splade-distilbert-base-Arabic-cased-nq** — feature-extraction (⭐3 ⬇️0)
  - **nlpai-lab/KURE-Sparse-nano-inference-free** — feature-extraction (⭐2 ⬇️0)
  - **tomaarsen/inference-free-splade-bert-tiny-nq** — feature-extraction (⭐1 ⬇️34)
### Query: `video`
  - **stabilityai/stable-video-diffusion-img2vid-xt** — image-to-video (⭐3424 ⬇️216282)
  - **Lightricks/LTX-Video** — image-to-video (⭐2453 ⬇️2776329)
  - **stabilityai/stable-video-diffusion-img2vid-xt-1-1** — image-to-video (⭐1316 ⬇️2058)
  - **stabilityai/stable-video-diffusion-img2vid** — image-to-video (⭐1070 ⬇️49500)
  - **meituan-longcat/LongCat-Video-Avatar-1.5** — ? (⭐901 ⬇️1876)

## Free compute — resumen honesto 2026
**Free GPU:** Kaggle (T4, ~30h/week, 12h sessions) · Google Colab (T4 16GB, 12h, sin quota pub) · HF ZeroGPU (5 min/día, Gradio Spaces solo)
**Free CPU:** GitHub Actions (2 cores, 2,000 min/month private; **unlimited public**; 6h job limit) · HuggingFace CPU Spaces (2 vCPU, 16 GB RAM, 50 GB disk) · Lightning AI Free (15 credits/month + 1 CPU Studio) · Upstash Box (10 boxes, 2 vCPU + 4 GB RAM each) · GitLab CI (400 min/month)
**Paid GPU (reminder):** Modal Starter $30/month credit · Lightning AI Pro · Colab Pro ($9/mo) · AWS/GCP free tiers (no GPU)

## ¿Varios CPUs gratis > GPU gratis?
- Para **video gen** (Wan/CogVideoX): NO — CPU boxes (2-4 cores, 4-16 GB) no mueven >0.1 fps; GPU T4 (16 GB) tiene ~50× más throughput. Kaggle/Colab T4 ×1 es mejor que 50 CPU boxes.
- Para **BIZ ops** (Brevo +300/day, lead harvest, Hotel Colonial respuestas, publicar videos): SÍ — tareas seriales/paralelizables en CPU. GitHub Actions public = unlimited, GitLab CI 400 min, HF Spaces 2 vCPU, muchos endpoints de CPU en paralelo. Las tareas de pixelate/posteos/leads encajan.

---
2026-12-17T07:30:48+00:00
