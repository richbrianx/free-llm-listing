# Free LLM API Providers

A curated, auto-updated directory of LLM API providers offering free tier access. Single source of truth: [`data/providers.json`](data/providers.json).

**23** active providers · **134** free models · last updated **2026-12-14** UTC

→ See [Model Coverage Matrix](docs/model-matrix.md) for cross-provider model lookup.

## Table of Contents

- [Free Forever](#free-forever)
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
- [Free Credits](#free-credits)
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
- [Discontinued / No Longer Free](#discontinued-no-longer-free)

## Free Forever

### Cerebras Cloud

_Wafer-scale inference, multi-thousand tokens/sec_

**Free Forever** · No card required · OpenAI-compatible

[Homepage](https://cerebras.ai) · [Signup](https://cloud.cerebras.ai)

**Rate Limits**
- RPM: 30 · RPD: 14k · TPM: 60k · TPD: 1.0M
- Also 900 RPH / 1M TPH per model

**Models** (2)
- `llama3.1-8b` (8k context)
- `gpt-oss-120b` (131k context)

**How to Sign Up**
1. Go to cloud.cerebras.ai
2. Sign up with Google account
3. Navigate to API Keys
4. Generate new key

**Caveats**
- Limited model selection on free tier
- Highest-throughput inference available

### Cloudflare Workers AI

_Edge inference with daily neuron allowance_

**Free Forever** · No card required · OpenAI-compatible

[Homepage](https://workers.cloudflare.com) · [Signup](https://dash.cloudflare.com/sign-up)

**Rate Limits**
- 10,000 neurons/day free allocation; neurons consumed per token vary by model

**Models** (11)
- `@cf/meta/llama-3.3-70b-instruct-fp8-fast` (24k context)
- `@cf/meta/llama-3.1-8b-instruct` (128k context)
- `@cf/meta/llama-4-scout-17b-16e-instruct` (131k context)
- `@cf/openai/gpt-oss-120b` (131k context)
- `@cf/openai/gpt-oss-20b` (131k context)
- `@cf/qwen/qwen3-30b-a3b-fp8` (65k context)
- `@cf/google/gemma-4-26b-a4b-it` (128k context)
- `@cf/moonshotai/kimi-k2.5` (128k context)
- `@cf/zai-org/glm-4.7-flash` (128k context)
- `@cf/deepseek-ai/deepseek-r1-distill-qwen-32b` (80k context)
- `@cf/mistralai/mistral-small-3.1-24b-instruct` (128k context)

**How to Sign Up**
1. Sign up at dash.cloudflare.com
2. Navigate to AI → Workers AI
3. Create API Token with Workers AI scope
4. Get account ID from URL

**Caveats**
- 10k neurons/day = roughly tens of thousands of tokens
- Easier to consume via Workers binding

### Cohere

_Command R/A models with free trial keys_

**Free Forever** · No card required

[Homepage](https://cohere.com) · [Signup](https://dashboard.cohere.com)

**Rate Limits**
- RPM: 20
- 20 RPM / 1,000 requests/month shared monthly quota across all models

**Models** (8)
- `command-a-03-2025` (256k context)
- `command-a-reasoning-08-2025` (256k context)
- `command-a-vision-07-2025` (256k context)
- `command-r-08-2024` (128k context)
- `command-r-plus-08-2024` (128k context)
- `command-r7b-12-2024` (128k context)
- `c4ai-aya-expanse-32b` (128k context)
- `c4ai-aya-vision-32b` (128k context)

**How to Sign Up**
1. Go to dashboard.cohere.com
2. Sign up with Google or email
3. Navigate to API Keys
4. Use the default trial key or create new

**Caveats**
- Trial keys limited to 1,000 requests/month total
- Trial keys free; production keys paid

### GitHub Models

_Free LLM access tied to GitHub Copilot tier_

**Free Forever** · No card required · OpenAI-compatible

[Homepage](https://github.com/marketplace/models) · [Signup](https://github.com/login)

**Rate Limits**
- RPM: 15 · RPD: 150 · TPM: 8k
- Free tier: very restrictive token limits per call (~4k input, 4k output); higher with Copilot Pro

**Models** (16)
- `openai/gpt-5` (200k context)
- `openai/gpt-5-mini` (200k context)
- `openai/gpt-5-nano` (200k context)
- `openai/gpt-4.1` (1000k context)
- `openai/gpt-4o` (128k context)
- `openai/o3` (200k context)
- `openai/o4-mini` (200k context)
- `deepseek/DeepSeek-R1` (128k context)
- `deepseek/DeepSeek-V3-0324` (128k context)
- `meta/Llama-3.3-70B-Instruct` (128k context)
- `meta/Llama-4-Maverick-17B-128E-Instruct-FP8` (1000k context)
- `xai/grok-3` (131k context)
- `mistral-ai/Mistral-Medium-3` (128k context)
- `microsoft/Phi-4` (16k context)
- `microsoft/Phi-4-reasoning` (32k context)
- `cohere/Cohere-Command-A` (256k context)

**How to Sign Up**
1. Sign up at github.com
2. Visit github.com/marketplace/models
3. Generate Personal Access Token (PAT) with models scope
4. Use as Authorization Bearer at https://models.github.ai/inference

**Caveats**
- Very restrictive per-call token limits on free tier
- Tied to Copilot subscription level
- Not for production

### Google AI Studio

_Free Gemini API access with generous daily limits_

**Free Forever** · No card required · OpenAI-compatible

[Homepage](https://aistudio.google.com) · [Signup](https://aistudio.google.com/app/apikey)

**Rate Limits**
- RPM: 15 · RPD: 500 · TPM: 250k
- Per-model limits; Gemini 3.1 Flash-Lite has 500 RPD / 15 RPM, Gemini 3 Flash has 20 RPD / 5 RPM, Gemma 3 has 14,400 RPD / 30 RPM

**Models** (8)
- `gemini-3-flash` (1000k context) — _20 RPD_
- `gemini-3.1-flash-lite` (1000k context) — _500 RPD_
- `gemini-2.5-flash` (1000k context)
- `gemini-2.5-flash-lite` (1000k context)
- `gemma-3-27b-it` (128k context)
- `gemma-3-12b-it` (128k context)
- `gemma-3-4b-it` (128k context)
- `gemma-3-1b-it` (32k context)

**How to Sign Up**
1. Go to aistudio.google.com
2. Sign in with Google account
3. Click Get API Key in left nav
4. Create API key in new or existing project

**Caveats**
- Data used for training when used outside UK/CH/EEA/EU
- Strict per-model RPD on Gemini 3 Flash

### Groq

_Fastest inference for open-source models on LPU hardware_

**Free Forever** · No card required · OpenAI-compatible

[Homepage](https://groq.com) · [Signup](https://console.groq.com)

**Rate Limits**
- RPM: 30 · RPD: 14k · TPM: 6k
- Per-model limits vary; example: Llama 3.1 8B = 14,400 RPD / 6k TPM, Llama 3.3 70B = 1,000 RPD / 12k TPM

**Models** (9)
- `llama-3.1-8b-instant` (128k context)
- `llama-3.3-70b-versatile` (128k context)
- `meta-llama/llama-4-scout-17b-16e-instruct` (131k context)
- `openai/gpt-oss-120b` (131k context)
- `openai/gpt-oss-20b` (131k context)
- `qwen/qwen3-32b` (131k context)
- `groq/compound` (131k context)
- `whisper-large-v3-turbo` (— context) — _Audio transcription_
- `allam-2-7b` (4k context)

**How to Sign Up**
1. Go to console.groq.com
2. Sign in with Google or GitHub OAuth
3. Navigate to API Keys → Create API Key
4. Name the key, copy and save

**Caveats**
- Per-model rate limits
- No card required

### Mistral La Plateforme

_Mistral models with free Experiment plan_

**Free Forever** · No card required · KYC required

[Homepage](https://mistral.ai) · [Signup](https://console.mistral.ai)

**Rate Limits**
- RPM: 60 · TPM: 500k
- 1 req/sec per model, 500k TPM, 1B tokens/month

**Models** (7)
- `mistral-large-latest` (128k context)
- `mistral-small-latest` (128k context)
- `ministral-8b-latest` (128k context)
- `ministral-3b-latest` (128k context)
- `open-mistral-nemo` (128k context)
- `pixtral-12b-2409` (128k context) — _Vision_
- `codestral-latest` (32k context)

**How to Sign Up**
1. Go to console.mistral.ai
2. Sign up with email or Google
3. Verify phone number
4. Opt in to Experiment plan (data used for training)
5. Generate API key

**Caveats**
- Phone verification required
- Free tier opts in to data training
- Free tier blocked in some regions

### NVIDIA NIM (build.nvidia.com)

_NVIDIA-hosted catalog of open and proprietary models_

**Free Forever** · No card required · KYC required · OpenAI-compatible

[Homepage](https://build.nvidia.com) · [Signup](https://build.nvidia.com/explore/discover)

**Rate Limits**
- RPM: 40
- 40 RPM; many models context-window-limited on free tier

**Models** (6)
- `meta/llama-3.3-70b-instruct` (128k context)
- `meta/llama-3.1-405b-instruct` (128k context)
- `deepseek-ai/deepseek-r1` (128k context)
- `mistralai/mistral-large-2-instruct` (128k context)
- `nvidia/llama-3.1-nemotron-70b-instruct` (128k context)
- `qwen/qwen3-coder-480b-a35b-instruct` (262k context)

**How to Sign Up**
1. Go to build.nvidia.com
2. Sign up with email or business account
3. Verify phone number
4. Generate API key from any model page

**Caveats**
- Phone verification required
- Free credits replenish; not unlimited
- Context windows reduced on free tier

### OpenRouter

_Unified gateway with many free :free-tagged models_

**Free Forever** · No card required · OpenAI-compatible

[Homepage](https://openrouter.ai) · [Signup](https://openrouter.ai/sign-up)

**Rate Limits**
- RPM: 20 · RPD: 50
- 50 RPD shared across all :free models; bumped to 1,000 RPD after $10 lifetime topup

**Models** (13)
- `nousresearch/hermes-3-llama-3.1-405b:free` (131k context)
- `meta-llama/llama-3.3-70b-instruct:free` (131k context)
- `meta-llama/llama-3.2-3b-instruct:free` (131k context)
- `deepseek/deepseek-v4-flash:free` (128k context)
- `google/gemma-4-26b-a4b-it:free` (128k context)
- `google/gemma-4-31b-it:free` (128k context)
- `qwen/qwen3-coder:free` (262k context)
- `qwen/qwen3-next-80b-a3b-instruct:free` (262k context)
- `openai/gpt-oss-120b:free` (131k context)
- `openai/gpt-oss-20b:free` (131k context)
- `z-ai/glm-4.5-air:free` (128k context)
- `minimax/minimax-m2.5:free` (200k context)
- `nvidia/nemotron-3-super-120b-a12b:free` (128k context)

**How to Sign Up**
1. Go to openrouter.ai
2. Sign in with Google or GitHub
3. Navigate to Keys page
4. Create API key

**Caveats**
- Shared 50 RPD across all free models
- Free model availability varies
- Add $10 once to lift to 1,000 RPD

### ZhipuAI / GLM (Z.ai)

_GLM-4.5/4.6 free Air tier_

**Free Forever** · No card required · KYC required · OpenAI-compatible

[Homepage](https://z.ai) · [Signup](https://open.bigmodel.cn)

**Rate Limits**
- GLM-4.5-Flash and GLM-4-Flash free; other models priced per token

**Models** (3)
- `glm-4.5-flash` (128k context)
- `glm-4-flash` (128k context)
- `glm-4.5-air` (128k context) — _Paid (very cheap)_

**How to Sign Up**
1. Go to open.bigmodel.cn (Chinese) or z.ai (international)
2. Sign up with phone/email
3. Complete KYC (China account requires ID; international requires phone)
4. Generate API key

**Caveats**
- KYC required
- Chinese account easier to register from Asia
- International gateway via z.ai

## Free Credits

### Alibaba Cloud Model Studio (International)

_Qwen family with 1M free tokens per model_

**Free Credits** · No card required · KYC required · Expires: 180 days · OpenAI-compatible

[Homepage](https://www.alibabacloud.com) · [Signup](https://bailian.console.alibabacloud.com)

**Rate Limits**
- RPM: 60
- 1,000,000 free tokens per model upon activation; rate limits per model

**Models** (6)
- `qwen-max` (32k context)
- `qwen-plus` (131k context)
- `qwen-turbo` (1000k context)
- `qwen3-coder-plus` (1000k context)
- `qwen-vl-max` (32k context)
- `qwen3-235b-a22b-instruct-2507` (262k context)

**How to Sign Up**
1. Sign up at alibabacloud.com (international)
2. Complete identity verification
3. Activate Model Studio (Bailian)
4. Generate API key from console

**Caveats**
- KYC required for international account
- 1M tokens per model; not unlimited

### HuggingFace Inference Providers

_Routes through partner providers with monthly credits_

**Free Credits** · No card required · Free credits: $0.1 · Expires: 30 days · OpenAI-compatible

[Homepage](https://huggingface.co) · [Signup](https://huggingface.co/join)

**Rate Limits**
- Capped by $0.10/month credits across routed providers; PRO tier ($9/mo) gets $2/month

**Models** (4)
- `meta-llama/Llama-3.3-70B-Instruct` (128k context)
- `Qwen/Qwen3-32B` (32k context)
- `deepseek-ai/DeepSeek-V3` (128k context)
- `openai/gpt-oss-120b` (131k context)

**How to Sign Up**
1. Go to huggingface.co/join
2. Sign up with email or Google
3. Navigate to Settings → Access Tokens
4. Create token with inference scope

**Caveats**
- Only $0.10/month free credits
- Routes through partner providers (Together, Replicate, etc.)

### Hyperbolic

_Open-model inference with $1 trial credits_

**Free Credits** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://hyperbolic.ai) · [Signup](https://app.hyperbolic.ai)

**Rate Limits**
- RPM: 60
- Spend tracked against $1 trial credit

**Models** (4)
- `deepseek-ai/DeepSeek-V3-0324` (128k context)
- `deepseek-ai/deepseek-r1-0528` (128k context)
- `meta-llama/Llama-3.3-70B-Instruct` (128k context)
- `qwen/qwen3-coder-480b-a35b-instruct` (262k context)

**How to Sign Up**
1. Go to app.hyperbolic.ai
2. Sign up with Google or email
3. Navigate to Settings → API Keys
4. Create new key

**Caveats**
- $1 starter credit only; need to top up for ongoing use

### SambaNova Cloud

_Ultra-fast inference on RDU hardware_

**Free Credits** · No card required · Free credits: $5 · Expires: 90 days · OpenAI-compatible

[Homepage](https://sambanova.ai) · [Signup](https://cloud.sambanova.ai)

**Rate Limits**
- RPM: 10
- Trial credits sufficient for tens of millions of tokens at trial pricing

**Models** (7)
- `Meta-Llama-3.3-70B-Instruct` (131k context)
- `Llama-4-Maverick-17B-128E-Instruct` (1000k context)
- `deepseek-ai/DeepSeek-V3.1` (128k context)
- `deepseek-ai/DeepSeek-V3.2` (128k context)
- `google/gemma-3-12b-it` (128k context)
- `openai/gpt-oss-120b` (131k context)
- `minimaxai/minimax-m2.7` (200k context)

**How to Sign Up**
1. Go to cloud.sambanova.ai
2. Sign up with Google account
3. Navigate to APIs section
4. Generate API key

**Caveats**
- $5 trial credits for 3 months
- Top inference speeds for large models

### Scaleway Generative APIs

_EU-hosted OSS inference, 1M free tokens_

**Free Credits** · Card required · KYC required · OpenAI-compatible

[Homepage](https://scaleway.com) · [Signup](https://console.scaleway.com)

**Rate Limits**
- RPM: 60
- 1,000,000 tokens free across models

**Models** (9)
- `llama-3.3-70b-instruct` (131k context)
- `qwen3-235b-a22b-instruct-2507` (262k context)
- `qwen3-coder-30b-a3b-instruct` (262k context)
- `gpt-oss-120b` (131k context)
- `gemma-3-27b-it` (128k context)
- `mistral-small-3.2-24b-instruct-2506` (128k context)
- `devstral-2-123b-instruct-2512` (128k context)
- `pixtral-12b-2409` (128k context)
- `whisper-large-v3` (— context)

**How to Sign Up**
1. Sign up at console.scaleway.com
2. Complete EU KYC and add card
3. Activate Generative APIs
4. Generate API key

**Caveats**
- EU-only data residency benefit
- Card required (KYC) but 1M tokens free
- Best for EU/GDPR users

### Together AI

_OSS inference platform; free models limited_

**Free Credits** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://together.ai) · [Signup](https://api.together.xyz)

**Rate Limits**
- RPM: 60
- Free Llama Vision-Free endpoint; otherwise spend against $1 starter credit

**Models** (2)
- `meta-llama/Llama-Vision-Free` (131k context)
- `meta-llama/Llama-3.3-70B-Instruct-Turbo-Free` (131k context)

**How to Sign Up**
1. Sign up at together.ai
2. Verify email
3. Get API key from settings

**Caveats**
- Only specific *-Free endpoints are free; everything else is paid
- Limited starter credits

### Vercel AI Gateway

_Unified AI gateway with $5/month free credits_

**Free Credits** · No card required · Free credits: $5 · Expires: 30 days · OpenAI-compatible

[Homepage](https://vercel.com) · [Signup](https://vercel.com/signup)

**Rate Limits**
- $5/month renewable credits; routes to many providers

**Models** (4)
- `openai/gpt-5` (200k context) — _Routed via gateway_
- `anthropic/claude-sonnet-4.5` (200k context)
- `xai/grok-4` (131k context)
- `meta/llama-4-maverick` (1000k context)

**How to Sign Up**
1. Sign up at vercel.com
2. Add AI Gateway integration
3. Get API key from AI tab

**Caveats**
- $5/month aggregate quota across providers
- Routes through partner pricing

### YisamaAPI

_Third-party gateway with US$1 in non-expiring signup credit and daily check-ins_

**Free Credits** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://api.yisama.asia/) · [Signup](https://api.yisama.asia/register)

**Rate Limits**
- The separate daily shared pool is site-wide, not a per-user quota.

**Models** (3)
- `deepseek-v4-pro` (1000k context)
- `claude-fable-5-2` (1000k context)
- `claude-opus-5-5` (1000k context)

**How to Sign Up**
1. Register with QQ at https://api.yisama.asia/register
2. Create an API key in the dashboard and select a group.

**Caveats**
- Operator submission. These models are metered against available credit, not permanently free. The one-time US$1 credit never expires.
- Context windows are upstream specifications, not measured gateway limits. Sources: https://platform.claude.com/docs/en/about-claude/models/overview and https://api-docs.deepseek.com/quick_start/pricing

## Trial

### AI21 Studio

_Jamba family with $10 trial credits_

**Trial** · No card required · Free credits: $10 · Expires: 90 days

[Homepage](https://www.ai21.com) · [Signup](https://studio.ai21.com)

**Rate Limits**
- Trial credits gate usage; rate limits per model on dashboard

**Models** (2)
- `jamba-large-1.6` (256k context)
- `jamba-mini-1.6` (256k context)

**How to Sign Up**
1. Go to studio.ai21.com
2. Sign up with email
3. Navigate to API Keys
4. Generate key

**Caveats**
- $10 credits valid 3 months
- Jamba models only

### Avian API

_Fast OSS inference with limited free tier_

**Trial** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://avian.io) · [Signup](https://avian.io)

**Rate Limits**
- Free credits gate usage; specific RPM not published

**Models** (2)
- `meta-llama/Meta-Llama-3.1-405B-Instruct` (131k context)
- `meta-llama/Meta-Llama-3.3-70B-Instruct` (131k context)

**How to Sign Up**
1. Sign up at avian.io
2. Verify email
3. Generate API key from dashboard

**Caveats**
- Smaller provider; reliability not benchmarked

### Fireworks AI

_Production-scale OSS inference with $1 trial_

**Trial** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://fireworks.ai) · [Signup](https://fireworks.ai/login)

**Rate Limits**
- RPM: 600
- Throughput-based; gated by $1 trial credits

**Models** (3)
- `accounts/fireworks/models/llama-v3p3-70b-instruct` (131k context)
- `accounts/fireworks/models/deepseek-v3` (128k context)
- `accounts/fireworks/models/qwen3-235b-a22b` (131k context)

**How to Sign Up**
1. Sign up at fireworks.ai
2. Verify email
3. Generate API key from console

**Caveats**
- Tiny $1 starter credit; mostly intended for production paid use

### Inference.net

_OSS inference with $1 trial + $25 survey bonus_

**Trial** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://inference.net) · [Signup](https://inference.net)

**Rate Limits**
- $1 starter; up to $25 with email survey

**Models** (3)
- `meta-llama/llama-3.3-70b-instruct` (131k context)
- `deepseek/deepseek-v3` (128k context)
- `qwen/qwen3-32b` (131k context)

**How to Sign Up**
1. Sign up at inference.net
2. Verify email
3. Optionally complete survey for additional $25 credits
4. Generate API key

**Caveats**
- Bonus survey credit subject to availability

### Targon

_Bittensor-backed open-model API_

**Trial** · No card required · Free credits: $1 · OpenAI-compatible

[Homepage](https://targon.com) · [Signup](https://targon.com)

**Rate Limits**
- Pay-per-use against trial credit

**Models** (2)
- `deepseek-ai/DeepSeek-V3` (128k context)
- `meta-llama/Llama-3.3-70B-Instruct` (131k context)

**How to Sign Up**
1. Sign up at targon.com
2. Verify email
3. Get API key from dashboard

**Caveats**
- Small starter credit
- Smaller / less mature than OpenRouter

## Discontinued / No Longer Free

These providers previously offered free tier but have since changed pricing or shut down.

- **Chutes** ([site](https://chutes.ai)) — Free tier removed July 2025 due to abuse; Now requires paid top-up
- **DeepInfra** ([site](https://deepinfra.com)) — Removed free credits; minimal funding required to use API
- **DeepSeek Platform** ([site](https://www.deepseek.com)) — No free tier as of 2026; DeepSeek models still free via OpenRouter, NVIDIA NIM, GitHub Models
- **xAI Grok API** ([site](https://x.ai)) — Earlier $25/month free credit promo discontinued; Grok 3/4 available via paid API or via GitHub Models for free

---

_Auto-generated from `data/providers.json`. Contributions welcome — edit the JSON, the READMEs regenerate via CI._
