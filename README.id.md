# Daftar API LLM Gratis

Direktori penyedia API LLM yang menawarkan akses tier gratis, kurasi dan auto-update. Sumber data: [`data/providers.json`](data/providers.json).

**23** provider aktif · **134** model gratis · update terakhir **2026-12-14** UTC

→ Lihat [Matrix Cakupan Model](docs/model-matrix.md) untuk pencarian model lintas provider.

## Daftar Isi

- [Gratis Selamanya](#gratis-selamanya)
  - [Cerebras Cloud](#cerebras-cloud)
  - [Cloudflare Workers AI](#cloudflare-workers-ai)
  - [Cohere](#cohere)
  - [GitHub Models](#github-models)
  - [Google AI Studio](#google-ai-studio)
  - [Groq](#groq)
  - [Mistral La Plateforme](#mistral-la-plateforme)
  - [NVIDIA NIM (build.nvidia.com)](#nvidia-nim-buildnvidiacom)
  - [OpenRouter](#openrouter)
  - [ZhipuAI / GLM (Z.ai)](#zhipuai-glm-zai)
- [Kredit Gratis](#kredit-gratis)
  - [Alibaba Cloud Model Studio (International)](#alibaba-cloud-model-studio-international)
  - [HuggingFace Inference Providers](#huggingface-inference-providers)
  - [Hyperbolic](#hyperbolic)
  - [SambaNova Cloud](#sambanova-cloud)
  - [Scaleway Generative APIs](#scaleway-generative-apis)
  - [Together AI](#together-ai)
  - [Vercel AI Gateway](#vercel-ai-gateway)
  - [YisamaAPI](#yisamaapi)
- [Trial](#trial)
  - [AI21 Studio](#ai21-studio)
  - [Avian API](#avian-api)
  - [Fireworks AI](#fireworks-ai)
  - [Inference.net](#inferencenet)
  - [Targon](#targon)
- [Sudah Tidak Gratis](#sudah-tidak-gratis)

## Gratis Selamanya

### Cerebras Cloud

_Wafer-scale inference, multi-thousand tokens/sec_

**Gratis Selamanya** · Tidak butuh kartu · Kompatibel OpenAI

[Beranda](https://cerebras.ai) · [Signup](https://cloud.cerebras.ai)

**Batas Rate**
- RPM: 30 · RPD: 14k · TPM: 60k · TPD: 1.0M
- Also 900 RPH / 1M TPH per model

**Model** (2)
- `llama3.1-8b` (8k konteks)
- `gpt-oss-120b` (131k konteks)

**Cara Daftar**
1. Go to cloud.cerebras.ai
2. Sign up with Google account
3. Navigate to API Keys
4. Generate new key

**Catatan Penting**
- Limited model selection on free tier
- Highest-throughput inference available

### Cloudflare Workers AI

_Edge inference with daily neuron allowance_

**Gratis Selamanya** · Tidak butuh kartu · Kompatibel OpenAI

[Beranda](https://workers.cloudflare.com) · [Signup](https://dash.cloudflare.com/sign-up)

**Batas Rate**
- 10,000 neurons/day free allocation; neurons consumed per token vary by model

**Model** (11)
- `@cf/meta/llama-3.3-70b-instruct-fp8-fast` (24k konteks)
- `@cf/meta/llama-3.1-8b-instruct` (128k konteks)
- `@cf/meta/llama-4-scout-17b-16e-instruct` (131k konteks)
- `@cf/openai/gpt-oss-120b` (131k konteks)
- `@cf/openai/gpt-oss-20b` (131k konteks)
- `@cf/qwen/qwen3-30b-a3b-fp8` (65k konteks)
- `@cf/google/gemma-4-26b-a4b-it` (128k konteks)
- `@cf/moonshotai/kimi-k2.5` (128k konteks)
- `@cf/zai-org/glm-4.7-flash` (128k konteks)
- `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` (80k konteks)
- `@cf/mistralai/mistral-small-3.1-24b-instruct` (128k konteks)

**Cara Daftar**
1. Sign up at dash.cloudflare.com
2. Navigate to AI → Workers AI
3. Create API Token with Workers AI scope
4. Get account ID from URL

**Catatan Penting**
- 10k neurons/day = roughly tens of thousands of tokens
- Easier to consume via Workers binding

### Cohere

_Command R/A models with free trial keys_

**Gratis Selamanya** · Tidak butuh kartu

[Beranda](https://cohere.com) · [Signup](https://dashboard.cohere.com)

**Batas Rate**
- RPM: 20
- 20 RPM / 1,000 requests/month shared monthly quota across all models

**Model** (8)
- `command-a-03-2025` (256k konteks)
- `command-a-reasoning-08-2025` (256k konteks)
- `command-a-vision-07-2025` (256k konteks)
- `command-r-08-2024` (128k konteks)
- `command-r-plus-08-2024` (128k konteks)
- `command-r7b-12-2024` (128k konteks)
- `c4ai-aya-expanse-32b` (128k konteks)
- `c4ai-aya-vision-32b` (128k konteks)

**Cara Daftar**
1. Go to dashboard.cohere.com
2. Sign up with Google or email
3. Navigate to API Keys
4. Use the default trial key or create new

**Catatan Penting**
- Trial keys limited to 1,000 requests/month total
- Trial keys free; production keys paid

### GitHub Models

_Free LLM access tied to GitHub Copilot tier_

**Gratis Selamanya** · Tidak butuh kartu · Kompatibel OpenAI

[Beranda](https://github.com/marketplace/models) · [Signup](https://github.com/login)

**Batas Rate**
- RPM: 15 · RPD: 150 · TPM: 8k
- Free tier: very restrictive token limits per call (~4k input, 4k output); higher with Copilot Pro

**Model** (16)
- `openai/gpt-5` (200k konteks)
- `openai/gpt-5-mini` (200k konteks)
- `openai/gpt-5-nano` (200k konteks)
- `openai/gpt-4.1` (1000k konteks)
- `openai/gpt-4o` (128k konteks)
- `openai/o3` (200k konteks)
- `openai/o4-mini` (200k konteks)
- `deepseek/DeepSeek-R1` (128k konteks)
- `deepseek/DeepSeek-V3-0324` (128k konteks)
- `meta/Llama-3.3-70B-Instruct` (128k konteks)
- `meta/Llama-4-Maverick-17B-128E-Instruct-FP8` (1000k konteks)
- `xai/grok-3` (131k konteks)
- `mistral-ai/Mistral-Medium-3` (128k konteks)
- `microsoft/Phi-4` (16k konteks)
- `microsoft/Phi-4-reasoning` (32k konteks)
- `cohere/Cohere-Command-A` (256k konteks)

**Cara Daftar**
1. Sign up at github.com
2. Visit github.com/marketplace/models
3. Generate Personal Access Token (PAT) with models scope
4. Use as Authorization Bearer at https://models.github.ai/inference

**Catatan Penting**
- Very restrictive per-call token limits on free tier
- Tied to Copilot subscription level
- Not for production

### Google AI Studio

_Free Gemini API access with generous daily limits_

**Gratis Selamanya** · Tidak butuh kartu · Kompatibel OpenAI

[Beranda](https://aistudio.google.com) · [Signup](https://aistudio.google.com/app/apikey)

**Batas Rate**
- RPM: 15 · RPD: 500 · TPM: 250k
- Per-model limits; Gemini 3.1 Flash-Lite has 500 RPD / 15 RPM, Gemini 3 Flash has 20 RPD / 5 RPM, Gemma 3 has 14,400 RPD / 30 RPM

**Model** (8)
- `gemini-3-flash` (1000k konteks) — _20 RPD_
- `gemini-3.1-flash-lite` (1000k konteks) — _500 RPD_
- `gemini-2.5-flash` (1000k konteks)
- `gemini-2.5-flash-lite` (1000k konteks)
- `gemma-3-27b-it` (128k konteks)
- `gemma-3-12b-it` (128k konteks)
- `gemma-3-4b-it` (128k konteks)
- `gemma-3-1b-it` (32k konteks)

**Cara Daftar**
1. Go to aistudio.google.com
2. Sign in with Google account
3. Click Get API Key in left nav
4. Create API key in new or existing project

**Catatan Penting**
- Data used for training when used outside UK/CH/EEA/EU
- Strict per-model RPD on Gemini 3 Flash

### Groq

_Fastest inference for open-source models on LPU hardware_

**Gratis Selamanya** · Tidak butuh kartu · Kompatibel OpenAI

[Beranda](https://groq.com) · [Signup](https://console.groq.com)

**Batas Rate**
- RPM: 30 · RPD: 14k · TPM: 6k
- Per-model limits vary; example: Llama 3.1 8B = 14,400 RPD / 6k TPM, Llama 3.3 70B = 1,000 RPD / 12k TPM

**Model** (9)
- `llama-3.1-8b-instant` (128k konteks)
- `llama-3.3-70b-versatile` (128k konteks)
- `meta-llama/llama-4-scout-17b-16e-instruct` (131k konteks)
- `openai/gpt-oss-120b` (131k konteks)
- `openai/gpt-oss-20b` (131k konteks)
- `qwen/qwen3-32b` (131k konteks)
- `groq/compound` (131k konteks)
- `whisper-large-v3-turbo` (— konteks) — _Audio transcription_
- `allam-2-7b` (4k konteks)

**Cara Daftar**
1. Go to console.groq.com
2. Sign in with Google or GitHub OAuth
3. Navigate to API Keys → Create API Key
4. Name the key, copy and save

**Catatan Penting**
- Per-model rate limits
- No card required

### Mistral La Plateforme

_Mistral models with free Experiment plan_

**Gratis Selamanya** · Tidak butuh kartu · Butuh KYC

[Beranda](https://mistral.ai) · [Signup](https://console.mistral.ai)

**Batas Rate**
- RPM: 60 · TPM: 500k
- 1 req/sec per model, 500k TPM, 1B tokens/month

**Model** (7)
- `mistral-large-latest` (128k konteks)
- `mistral-small-latest` (128k konteks)
- `ministral-8b-latest` (128k konteks)
- `ministral-3b-latest` (128k konteks)
- `open-mistral-nemo` (128k konteks)
- `pixtral-12b-2409` (128k konteks) — _Vision_
- `codestral-latest` (32k konteks)

**Cara Daftar**
1. Go to console.mistral.ai
2. Sign up with email or Google
3. Verify phone number
4. Opt in to Experiment plan (data used for training)
5. Generate API key

**Catatan Penting**
- Phone verification required
- Free tier opts in to data training
- Free tier blocked in some regions

### NVIDIA NIM (build.nvidia.com)

_NVIDIA-hosted catalog of open and proprietary models_

**Gratis Selamanya** · Tidak butuh kartu · Butuh KYC · Kompatibel OpenAI

[Beranda](https://build.nvidia.com) · [Signup](https://build.nvidia.com/explore/discover)

**Batas Rate**
- RPM: 40
- 40 RPM; many models context-window-limited on free tier

**Model** (6)
- `meta/llama-3.3-70b-instruct` (128k konteks)
- `meta/llama-3.1-405b-instruct` (128k konteks)
- `deepseek-ai/deepseek-r1` (128k konteks)
- `mistralai/mistral-large-2-instruct` (128k konteks)
- `nvidia/llama-3.1-nemotron-70b-instruct` (128k konteks)
- `qwen/qwen3-coder-480b-a35b-instruct` (262k konteks)

**Cara Daftar**
1. Go to build.nvidia.com
2. Sign up with email or business account
3. Verify phone number
4. Generate API key from any model page

**Catatan Penting**
- Phone verification required
- Free credits replenish; not unlimited
- Context windows reduced on free tier

### OpenRouter

_Unified gateway with many free :free-tagged models_

**Gratis Selamanya** · Tidak butuh kartu · Kompatibel OpenAI

[Beranda](https://openrouter.ai) · [Signup](https://openrouter.ai/sign-up)

**Batas Rate**
- RPM: 20 · RPD: 50
- 50 RPD shared across all :free models; bumped to 1,000 RPD after $10 lifetime topup

**Model** (13)
- `nousresearch/hermes-3-llama-3.1-405b:free` (131k konteks)
- `meta-llama/llama-3.3-70b-instruct:free` (131k konteks)
- `meta-llama/llama-3.2-3b-instruct:free` (131k konteks)
- `deepseek/deepseek-v4-flash:free` (128k konteks)
- `google/gemma-4-26b-a4b-it:free` (128k konteks)
- `google/gemma-4-31b-it:free` (128k konteks)
- `qwen/qwen3-coder:free` (262k konteks)
- `qwen/qwen3-next-80b-a3b-instruct:free` (262k konteks)
- `openai/gpt-oss-120b:free` (131k konteks)
- `openai/gpt-oss-20b:free` (131k konteks)
- `z-ai/glm-4.5-air:free` (128k konteks)
- `minimax/minimax-m2.5:free` (200k konteks)
- `nvidia/nemotron-3-super-120b-a12b:free` (128k konteks)

**Cara Daftar**
1. Go to openrouter.ai
2. Sign in with Google or GitHub
3. Navigate to Keys page
4. Create API key

**Catatan Penting**
- Shared 50 RPD across all free models
- Free model availability varies
- Add $10 once to lift to 1,000 RPD

### ZhipuAI / GLM (Z.ai)

_GLM-4.5/4.6 free Air tier_

**Gratis Selamanya** · Tidak butuh kartu · Butuh KYC · Kompatibel OpenAI

[Beranda](https://z.ai) · [Signup](https://open.bigmodel.cn)

**Batas Rate**
- GLM-4.5-Flash and GLM-4-Flash free; other models priced per token

**Model** (3)
- `glm-4.5-flash` (128k konteks)
- `glm-4-flash` (128k konteks)
- `glm-4.5-air` (128k konteks) — _Paid (very cheap)_

**Cara Daftar**
1. Go to open.bigmodel.cn (Chinese) or z.ai (international)
2. Sign up with phone/email
3. Complete KYC (China account requires ID; international requires phone)
4. Generate API key

**Catatan Penting**
- KYC required
- Chinese account easier to register from Asia
- International gateway via z.ai

## Kredit Gratis

### Alibaba Cloud Model Studio (International)

_Qwen family with 1M free tokens per model_

**Kredit Gratis** · Tidak butuh kartu · Butuh KYC · Kadaluarsa: 180 hari · Kompatibel OpenAI

[Beranda](https://www.alibabacloud.com) · [Signup](https://bailian.console.alibabacloud.com)

**Batas Rate**
- RPM: 60
- 1,000,000 free tokens per model upon activation; rate limits per model

**Model** (6)
- `qwen-max` (32k konteks)
- `qwen-plus` (131k konteks)
- `qwen-turbo` (1000k konteks)
- `qwen3-coder-plus` (1000k konteks)
- `qwen-vl-max` (32k konteks)
- `qwen3-235b-a22b-instruct-2507` (262k konteks)

**Cara Daftar**
1. Sign up at alibabacloud.com (international)
2. Complete identity verification
3. Activate Model Studio (Bailian)
4. Generate API key from console

**Catatan Penting**
- KYC required for international account
- 1M tokens per model; not unlimited

### HuggingFace Inference Providers

_Routes through partner providers with monthly credits_

**Kredit Gratis** · Tidak butuh kartu · Kredit gratis: $0.1 · Kadaluarsa: 30 hari · Kompatibel OpenAI

[Beranda](https://huggingface.co) · [Signup](https://huggingface.co/join)

**Batas Rate**
- Capped by $0.10/month credits across routed providers; PRO tier ($9/mo) gets $2/month

**Model** (4)
- `meta-llama/Llama-3.3-70B-Instruct` (128k konteks)
- `Qwen/Qwen3-32B` (32k konteks)
- `deepseek-ai/DeepSeek-V3` (128k konteks)
- `openai/gpt-oss-120b` (131k konteks)

**Cara Daftar**
1. Go to huggingface.co/join
2. Sign up with email or Google
3. Navigate to Settings → Access Tokens
4. Create token with inference scope

**Catatan Penting**
- Only $0.10/month free credits
- Routes through partner providers (Together, Replicate, etc.)

### Hyperbolic

_Open-model inference with $1 trial credits_

**Kredit Gratis** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://hyperbolic.ai) · [Signup](https://app.hyperbolic.ai)

**Batas Rate**
- RPM: 60
- Spend tracked against $1 trial credit

**Model** (4)
- `deepseek-ai/DeepSeek-V3-0324` (128k konteks)
- `deepseek-ai/deepseek-r1-0528` (128k konteks)
- `meta-llama/Llama-3.3-70B-Instruct` (128k konteks)
- `qwen/qwen3-coder-480b-a35b-instruct` (262k konteks)

**Cara Daftar**
1. Go to app.hyperbolic.ai
2. Sign up with Google or email
3. Navigate to Settings → API Keys
4. Create new key

**Catatan Penting**
- $1 starter credit only; need to top up for ongoing use

### SambaNova Cloud

_Ultra-fast inference on RDU hardware_

**Kredit Gratis** · Tidak butuh kartu · Kredit gratis: $5 · Kadaluarsa: 90 hari · Kompatibel OpenAI

[Beranda](https://sambanova.ai) · [Signup](https://cloud.sambanova.ai)

**Batas Rate**
- RPM: 10
- Trial credits sufficient for tens of millions of tokens at trial pricing

**Model** (7)
- `Meta-Llama-3.3-70B-Instruct` (131k konteks)
- `Llama-4-Maverick-17B-128E-Instruct` (1000k konteks)
- `deepseek-ai/DeepSeek-V3.1` (128k konteks)
- `deepseek-ai/DeepSeek-V3.2` (128k konteks)
- `google/gemma-3-12b-it` (128k konteks)
- `openai/gpt-oss-120b` (131k konteks)
- `minimaxai/minimax-m2.7` (200k konteks)

**Cara Daftar**
1. Go to cloud.sambanova.ai
2. Sign up with Google account
3. Navigate to APIs section
4. Generate API key

**Catatan Penting**
- $5 trial credits for 3 months
- Top inference speeds for large models

### Scaleway Generative APIs

_EU-hosted OSS inference, 1M free tokens_

**Kredit Gratis** · Butuh kartu kredit · Butuh KYC · Kompatibel OpenAI

[Beranda](https://scaleway.com) · [Signup](https://console.scaleway.com)

**Batas Rate**
- RPM: 60
- 1,000,000 tokens free across models

**Model** (9)
- `llama-3.3-70b-instruct` (131k konteks)
- `qwen3-235b-a22b-instruct-2507` (262k konteks)
- `qwen3-coder-30b-a3b-instruct` (262k konteks)
- `gpt-oss-120b` (131k konteks)
- `gemma-3-27b-it` (128k konteks)
- `mistral-small-3.2-24b-instruct-2506` (128k konteks)
- `devstral-2-123b-instruct-2512` (128k konteks)
- `pixtral-12b-2409` (128k konteks)
- `whisper-large-v3` (— konteks)

**Cara Daftar**
1. Sign up at console.scaleway.com
2. Complete EU KYC and add card
3. Activate Generative APIs
4. Generate API key

**Catatan Penting**
- EU-only data residency benefit
- Card required (KYC) but 1M tokens free
- Best for EU/GDPR users

### Together AI

_OSS inference platform; free models limited_

**Kredit Gratis** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://together.ai) · [Signup](https://api.together.xyz)

**Batas Rate**
- RPM: 60
- Free Llama Vision-Free endpoint; otherwise spend against $1 starter credit

**Model** (2)
- `meta-llama/Llama-Vision-Free` (131k konteks)
- `meta-llama/Llama-3.3-70B-Instruct-Turbo-Free` (131k konteks)

**Cara Daftar**
1. Sign up at together.ai
2. Verify email
3. Get API key from settings

**Catatan Penting**
- Only specific *-Free endpoints are free; everything else is paid
- Limited starter credits

### Vercel AI Gateway

_Unified AI gateway with $5/month free credits_

**Kredit Gratis** · Tidak butuh kartu · Kredit gratis: $5 · Kadaluarsa: 30 hari · Kompatibel OpenAI

[Beranda](https://vercel.com) · [Signup](https://vercel.com/signup)

**Batas Rate**
- $5/month renewable credits; routes to many providers

**Model** (4)
- `openai/gpt-5` (200k konteks) — _Routed via gateway_
- `anthropic/claude-sonnet-4.5` (200k konteks)
- `xai/grok-4` (131k konteks)
- `meta/llama-4-maverick` (1000k konteks)

**Cara Daftar**
1. Sign up at vercel.com
2. Add AI Gateway integration
3. Get API key from AI tab

**Catatan Penting**
- $5/month aggregate quota across providers
- Routes through partner pricing

### YisamaAPI

_Third-party gateway with US$1 in non-expiring signup credit and daily check-ins_

**Kredit Gratis** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://api.yisama.asia/) · [Signup](https://api.yisama.asia/register)

**Batas Rate**
- The separate daily shared pool is site-wide, not a per-user quota.

**Model** (3)
- `deepseek-v4-pro` (1000k konteks)
- `claude-fable-5-2` (1000k konteks)
- `claude-opus-5-5` (1000k konteks)

**Cara Daftar**
1. Register with QQ at https://api.yisama.asia/register
2. Create an API key in the dashboard and select a group.

**Catatan Penting**
- Operator submission. These models are metered against available credit, not permanently free. The one-time US$1 credit never expires.
- Context windows are upstream specifications, not measured gateway limits. Sources: https://platform.claude.com/docs/en/about-claude/models/overview and https://api-docs.deepseek.com/quick_start/pricing

## Trial

### AI21 Studio

_Jamba family with $10 trial credits_

**Trial** · Tidak butuh kartu · Kredit gratis: $10 · Kadaluarsa: 90 hari

[Beranda](https://www.ai21.com) · [Signup](https://studio.ai21.com)

**Batas Rate**
- Trial credits gate usage; rate limits per model on dashboard

**Model** (2)
- `jamba-large-1.6` (256k konteks)
- `jamba-mini-1.6` (256k konteks)

**Cara Daftar**
1. Go to studio.ai21.com
2. Sign up with email
3. Navigate to API Keys
4. Generate key

**Catatan Penting**
- $10 credits valid 3 months
- Jamba models only

### Avian API

_Fast OSS inference with limited free tier_

**Trial** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://avian.io) · [Signup](https://avian.io)

**Batas Rate**
- Free credits gate usage; specific RPM not published

**Model** (2)
- `meta-llama/Meta-Llama-3.1-405B-Instruct` (131k konteks)
- `meta-llama/Meta-Llama-3.3-70B-Instruct` (131k konteks)

**Cara Daftar**
1. Sign up at avian.io
2. Verify email
3. Generate API key from dashboard

**Catatan Penting**
- Smaller provider; reliability not benchmarked

### Fireworks AI

_Production-scale OSS inference with $1 trial_

**Trial** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://fireworks.ai) · [Signup](https://fireworks.ai/login)

**Batas Rate**
- RPM: 600
- Throughput-based; gated by $1 trial credits

**Model** (3)
- `accounts/fireworks/models/llama-v3p3-70b-instruct` (131k konteks)
- `accounts/fireworks/models/deepseek-v3` (128k konteks)
- `accounts/fireworks/models/qwen3-235b-a22b` (131k konteks)

**Cara Daftar**
1. Sign up at fireworks.ai
2. Verify email
3. Generate API key from console

**Catatan Penting**
- Tiny $1 starter credit; mostly intended for production paid use

### Inference.net

_OSS inference with $1 trial + $25 survey bonus_

**Trial** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://inference.net) · [Signup](https://inference.net)

**Batas Rate**
- $1 starter; up to $25 with email survey

**Model** (3)
- `meta-llama/llama-3.3-70b-instruct` (131k konteks)
- `deepseek/deepseek-v3` (128k konteks)
- `qwen/qwen3-32b` (131k konteks)

**Cara Daftar**
1. Sign up at inference.net
2. Verify email
3. Optionally complete survey for additional $25 credits
4. Generate API key

**Catatan Penting**
- Bonus survey credit subject to availability

### Targon

_Bittensor-backed open-model API_

**Trial** · Tidak butuh kartu · Kredit gratis: $1 · Kompatibel OpenAI

[Beranda](https://targon.com) · [Signup](https://targon.com)

**Batas Rate**
- Pay-per-use against trial credit

**Model** (2)
- `deepseek-ai/DeepSeek-V3` (128k konteks)
- `meta-llama/Llama-3.3-70B-Instruct` (131k konteks)

**Cara Daftar**
1. Sign up at targon.com
2. Verify email
3. Get API key from dashboard

**Catatan Penting**
- Small starter credit
- Smaller / less mature than OpenRouter

## Sudah Tidak Gratis

Penyedia berikut sebelumnya menawarkan tier gratis tetapi sudah berubah harga atau ditutup.

- **Chutes** ([site](https://chutes.ai)) — Free tier removed July 2025 due to abuse; Now requires paid top-up
- **DeepInfra** ([site](https://deepinfra.com)) — Removed free credits; minimal funding required to use API
- **DeepSeek Platform** ([site](https://www.deepseek.com)) — No free tier as of 2026; DeepSeek models still free via OpenRouter, NVIDIA NIM, GitHub Models
- **xAI Grok API** ([site](https://x.ai)) — Earlier $25/month free credit promo discontinued; Grok 3/4 available via paid API or via GitHub Models for free

---

_Dihasilkan otomatis dari `data/providers.json`. Kontribusi diterima — edit JSON, README regenerate via CI._
