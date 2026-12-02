<div align="center">

<img src=".github/banner.svg" width="100%" alt="Local LLM Lab: running and measuring Qwen3 8B locally through Ollama" />

<img src="https://img.shields.io/badge/ollama-local_runtime-0D1219?style=flat-square&logo=ollama&logoColor=00D9FF&labelColor=080B10" alt="Ollama" />
<img src="https://img.shields.io/badge/model-Qwen3_8B_Q4__K__M-0D1219?style=flat-square&labelColor=080B10" alt="Qwen3 8B Q4_K_M" />
<img src="https://img.shields.io/badge/hardware-Apple_M4_·_16_GB-0D1219?style=flat-square&logo=apple&logoColor=E6EDF3&labelColor=080B10" alt="Apple M4, 16 GB" />

</div>

## Overview

A hands-on lab for learning how **local large language models** work, from runtime and quantisation up through APIs, streaming and performance measurement. It will later cover RAG and agents. Everything runs on-device, with no cloud inference.

```mermaid
flowchart LR
    P["Python client<br/>ollama SDK"] -->|REST :11434| S["Ollama server"]
    C["Ollama CLI"] --> S
    S --> W["Qwen3 8B · GGUF · Q4_K_M<br/>~5.2 GB, external SSD"]
    W --> HW["Apple M4 CPU / GPU<br/>unified memory"]
    S -->|token stream + timing stats| P

    classDef s fill:#0B2230,stroke:#00D9FF,color:#E6EDF3
    class P,C,S,W,HW s
```

## Modules

| Folder | What it covers |
|---|---|
| [`01-ollama`](01-ollama/README.md) | The runtime: parameters, quantisation (Q4_K_M), GGUF, context length, model storage on an external SSD |
| `02-python-api` | `basic_chat.py`: calling the model from Python with the `ollama` SDK |
| `03-streaming` | `streaming.py`: token-by-token streaming with `stream=True` and the thinking mode disabled |
| `04-benchmarking` | `benchmark.py`: reads Ollama's timing fields to report prompt tokens, generated tokens, prompt-processing time, generation time and **tokens/sec** |

## Run it

```bash
# 1. install Ollama (https://ollama.com) and pull the model
ollama pull qwen3:8b

# 2. Python client
git clone https://github.com/Niranjan20061907/local-llm-lab.git
cd local-llm-lab
python3 -m venv .venv && source .venv/bin/activate
pip install ollama

python 03-streaming/streaming.py
python 04-benchmarking/benchmark.py
```

## Roadmap

- [x] Install Ollama and keep model storage on an external SSD
- [x] Run Qwen3 8B locally; Ollama CLI and REST API
- [x] Connect Python to Ollama
- [x] Streaming responses
- [ ] Benchmark local inference (script written; results to be recorded in `04-benchmarking/results.md`)
- [ ] Model parameters (temperature, context window, `num_predict`)
- [ ] Vision models
- [ ] Embeddings and RAG, then a local PDF assistant
- [ ] AI agents and a complete local AI application

---

<div align="center"><sub><code>02 // AI &amp; INTELLIGENT SYSTEMS</code> · part of <a href="https://github.com/Niranjan20061907">Niranjan K's portfolio</a></sub></div>
