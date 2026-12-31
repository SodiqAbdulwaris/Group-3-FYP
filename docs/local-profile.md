# Local Ollama profile · R05

Profiled 2026-12-31 on one team laptop. This is a simulated local smoke profile only; adapter integration is R11.

## Environment

| Field | Value |
|---|---|
| OS | Microsoft Windows 11 Home, version 10.0.26300, build 26300 |
| GPU / VRAM | NVIDIA GeForce RTX 4070 Laptop GPU, 8188 MiB |
| GPU driver | 621.40 |
| Ollama engine | 0.40.26 (`ollama version is 0.40.26`) |
| Runner | llamacpp |
| Model tag | `local-qwen-2.5b-VL-Q4_K_M:latest` |
| Model | Qwen2.5-VL-3B-Instruct, 3.1B parameters |
| Quantisation | Q4_K_M |
| Context limit | 8192 (`PARAMETER num_ctx 8192`) |
| Model manifest digest | `feeaea99b801b1c63c04fe4d74e19f9a97946e53026a14b39dd94a8d6898fd36` |
| Base GGUF SHA-256 | `05bdb16fe7d58999e9e1d73317f5d1960362dfd514f87932eb8f4548fa35dfd7` |
| Model size on disk | 1,929,901,056 bytes |

The base GGUF stays outside Git and was imported from the local model store. No hosted calls were made.

## Reproduction

The local Modelfile used:

```text
FROM "C:/Users/SODIQ/S.A Stuffs/Models/Qwen 2.5B Q4_K_M GGUF/Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf"
PARAMETER num_ctx 8192
```

```sh
ollama create local-qwen-2.5b-VL-Q4_K_M -f Modelfile
```

Measurements used the same request on every run:

```sh
ollama stop local-qwen-2.5b-VL-Q4_K_M
ollama run --verbose local-qwen-2.5b-VL-Q4_K_M "Explain what a message queue is in one sentence."
```

"Cold" means after `ollama stop` unloaded the model. The three warm runs followed the cold run without stopping the model. GPU memory was sampled with `nvidia-smi` every 100 ms; baseline was 403 MiB before loading.

## Timings

| Run | Total (ms) | Load (ms) | Prompt tokens | Prompt eval (ms) | Eval tokens | Eval (ms) | Peak GPU memory (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cold | 6650.9 | 6108.3 | 30 | 253.0 | 25 | 282.2 | 2834 |
| Warm 1 | 622.5 | 7.7 | 30 | 221.1 | 24 | 388.9 | 2834 |
| Warm 2 | 265.9 | 7.8 | 30 | 10.1 | 26 | 242.3 | 2834 |
| Warm 3 | 235.8 | 7.0 | 30 | 10.1 | 23 | 212.9 | 2834 |

Observed memory: peak card usage 2834 MiB, about 2431 MiB above the 403 MiB baseline. `ollama ps` reported 2.4 GB, 100% GPU, context 8192. Warm runs reused the prompt cache after Warm 1, so Warm 2 and Warm 3 show much shorter prompt eval times.
