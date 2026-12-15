#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
runtime_root="$project_root/.local-ai/runtime"
cuda_runtime_root="$project_root/.local-ai/build-cuda129/bin"
download_root="$project_root/.local-ai/downloads"
model_root="$project_root/.local-ai/models"
llama_version="${ARAYESHI_LLAMA_VERSION:-b10428}"
model_alias="${ARAYESHI_LOCAL_AI_MODEL:-gemma3:4b-it}"
runtime_archive="$download_root/llama-$llama_version-vulkan.tar.gz"
server_bin="$runtime_root/llama-server"
model_file="$model_root/gemma-3-4b-it-Q4_K_M.gguf"
model_size=2489757856
model_sha256="882e8d2db44dc554fb0ea5077cb7e4bc49e7342a1f0da57901c0802ea21a0863"
runtime_sha256="d5a4b3c3b93648372df50d0649d614e643ed9fd918400b6a35e07c110f67f1a8"
loader="/lib64/ld-linux-x86-64.so.2"
exec_root="${TMPDIR:-/tmp}/arayeshi-llama-$llama_version"

mkdir -p "$runtime_root" "$download_root" "$model_root"

install_runtime() {
  if [[ ! -f "$server_bin" ]]; then
    curl --fail --location --retry 5 --retry-all-errors --continue-at - \
      "https://github.com/ggml-org/llama.cpp/releases/download/$llama_version/llama-$llama_version-bin-ubuntu-vulkan-x64.tar.gz" \
      --output "$runtime_archive"
    echo "$runtime_sha256  $runtime_archive" | sha256sum --check --status
    tar --extract --gzip --file "$runtime_archive" --directory "$runtime_root" \
      --strip-components=1
  fi
}

install_model() {
  current_size="$(stat --format='%s' "$model_file" 2>/dev/null || echo 0)"
  if [[ "$current_size" -ne "$model_size" ]]; then
    curl --fail --location --retry 5 --retry-all-errors --continue-at - \
      "https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF/resolve/main/gemma-3-4b-it-Q4_K_M.gguf" \
      --output "$model_file"
  fi
  echo "$model_sha256  $model_file" | sha256sum --check --status
}

run_server() {
  # The shared workspace can be mounted without Unix executable bits. A small runtime-only
  # copy on the local executable filesystem lets llama.cpp discover CPU and Vulkan backends.
  mkdir -p "$exec_root"
  if [[ -f "$cuda_runtime_root/llama-server" ]]; then
    source_runtime="$cuda_runtime_root"
    echo "local-ai: using CUDA runtime (NVIDIA GPU)" >&2
  else
    source_runtime="$runtime_root"
    echo "local-ai: using portable Vulkan runtime" >&2
  fi
  cp -a "$source_runtime/." "$exec_root/"
  chmod u+x "$exec_root/llama-server"
  exec "$exec_root/llama-server" \
    --model "$model_file" \
    --alias "$model_alias" \
    --host 127.0.0.1 \
    --port 11434 \
    --ctx-size 4096 \
    --gpu-layers 99 \
    --jinja \
    --reasoning off \
    --reasoning-format none
}

case "${1:-serve}" in
  install)
    install_runtime
    install_model
    "$loader" --library-path "$runtime_root" "$server_bin" --version
    ;;
  serve)
    install_runtime
    install_model
    run_server
    ;;
  pull)
    install_model
    ;;
  status)
    curl --fail --silent --show-error http://127.0.0.1:11434/health
    ;;
  *)
    echo "usage: scripts/local-ai.sh [install|serve|pull|status]" >&2
    exit 2
    ;;
esac
