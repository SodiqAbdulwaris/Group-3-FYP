# Local Ollama profile · R05

Profiled 2026-12-31 on one team laptop. The model ran locally and these are measurements; only the router's `fake-local` answer is a fixture. Adapter integration is R11.

## Environment

| Field | Value |
|---|---|
| OS | Microsoft Windows 11 Home, version 10.0.26300, build 26300 |
| GPU / VRAM | NVIDIA GeForce RTX 4070 Laptop GPU, 8188 MiB |
| GPU driver | 621.40 |
| Ollama engine | 0.40.26 (`ollama version is 0.40.26`) |
| Runner | llamacpp |
| Model tag | `local-qwen2.5-vl-3b-q4_k_m:latest` |
| Model | Qwen2.5-VL-3B-Instruct, about 3B parameters |
| Quantisation | Q4_K_M |
| Context limit | 8192 (`PARAMETER num_ctx 8192`) |
| Model manifest digest | `feeaea99b801b1c63c04fe4d74e19f9a97946e53026a14b39dd94a8d6898fd36` |
| Base GGUF SHA-256 | `05bdb16fe7d58999e9e1d73317f5d1960362dfd514f87932eb8f4548fa35dfd7` |
| Model size on disk | 1,929,901,056 bytes |

## Choice and licence

Waris, the ticket owner, chose this model on 31 December 2026 because it was already on the laptop and fits the 8 GB GPU memory.

Licence: `qwen-research`. The Qwen Research License Agreement allows use, reproduction, modification and distribution for non-commercial research or evaluation purposes only; commercial use requires a licence from Alibaba Cloud. Read it at https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct.

## Reproduction

Download the GGUF from Hugging Face:

- Repository: `lmstudio-community/Qwen2.5-VL-3B-Instruct-GGUF`
- Revision: `eb53c7b9020ec28c234e98cc318ea905cbe2973c`
- File: https://huggingface.co/lmstudio-community/Qwen2.5-VL-3B-Instruct-GGUF/resolve/eb53c7b9020ec28c234e98cc318ea905cbe2973c/Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf

Check that the downloaded file's SHA-256 is `05bdb16fe7d58999e9e1d73317f5d1960362dfd514f87932eb8f4548fa35dfd7` before importing it.

Keep the downloaded GGUF and the Modelfile in the same folder, outside Git. The Modelfile used:

```text
FROM ./Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf
PARAMETER num_ctx 8192
```

```sh
ollama create local-qwen2.5-vl-3b-q4_k_m -f Modelfile
```

The weights are not committed to Git. No hosted calls were made.

Measurements used the same prompt on every run:

```sh
ollama stop local-qwen2.5-vl-3b-q4_k_m
ollama run --verbose local-qwen2.5-vl-3b-q4_k_m "Explain what a message queue is in one sentence."
```

The timings below were collected from the local Ollama `/api/chat` response with `stream: false` and the same prompt, converting its nanosecond fields to milliseconds. GPU memory was sampled with `nvidia-smi` every 100 ms; baseline was 403 MiB before loading.

"Cold" means the model was unloaded from the GPU with `ollama stop`, not that the laptop was restarted or that the GGUF file was read from disk for the first time.

The very first run after importing the model took 153,233 ms in total: load 81,794 ms, prompt eval 66,008 ms (30 tokens) and eval 5,407 ms (22 tokens). That run is not in the table below.

The four-run set was repeated: two earlier `ollama run --verbose` capture attempts failed after their cold run while parsing the CLI timing output, so the complete set below was measured once more through `/api/chat`.

## Timings

| Run | Total (ms) | Load (ms) | Prompt tokens | Prompt eval (ms) | Eval tokens | Eval (ms) | Peak GPU memory (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cold | 6732.8 | 5943.9 | 30 | 266.1 | 46 | 498.8 | 2834 |
| Warm 1 | 272.7 | 8.1 | 30 | 10.4 | 26 | 244.1 | 2834 |
| Warm 2 | 332.9 | 7.9 | 30 | 10.8 | 33 | 307.4 | 2834 |
| Warm 3 | 324.4 | 8.5 | 30 | 10.6 | 31 | 295.6 | 2834 |

Observed memory: peak card usage was 2834 MiB on every run, about 2431 MiB above the 403 MiB baseline. `ollama ps` reported 2.4 GB, 100% GPU, context 8192.

Warm 1 being slower is not caused by the prompt cache. The first answer after a pause is slower: prompt eval took 221 ms after 15 and after 30 idle seconds, and about 10 ms when runs followed each other. The reason is not proven; an idle GPU slowing down is likely.
