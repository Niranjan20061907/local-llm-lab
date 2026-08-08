# 01 - Ollama

## What I learned

Ollama is a local LLM runtime that allows models to be downloaded and executed locally.

## Architecture

User
  ↓
Ollama CLI / API
  ↓
Ollama server
  ↓
Model
  ↓
M4 CPU/GPU
  ↓
Response

## Model

Qwen3 8B

- Parameters: ~8.2B
- Quantization: Q4_K_M
- Format: GGUF
- Model size: ~5.2 GB

## Storage

Models are stored on the external SSD:

/Volumes/Niranjan/Ollama/models

The Mac's internal SSD contains the Ollama application and the Python project.

## Important Concepts

- Parameters
- Quantization
- GGUF
- Context length
- Unified memory
- Model loading
- Inference
- Ollama API