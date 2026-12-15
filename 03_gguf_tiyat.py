# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Convierte Tiyat a GGUF: un archivo portátil para Android
#
# [<img src="https://tachiwin.org/tachiwin-badge-sm.png" alt="Tachiwin" height="42">](https://tachiwin.org)
#
# En los cuadernos anteriores entrenamos **Tiyat** y generamos texto con JAX y Flax.
# Esa implementación es ideal para investigar, pero una aplicación Android necesita
# un formato compacto y autocontenido. **GGUF** es el formato que usa `llama.cpp`, la
# biblioteca que permite ejecutar el modelo sin GPU y sin JAX.
#
# En este cuaderno vamos a:
#
# 1. descargar los pesos publicados y el tokenizador desde Hugging Face;
# 2. traducir la arquitectura de Tiyat arch1 a la arquitectura `gpt2` de GGUF;
# 3. escribir un archivo maestro en precisión F32;
# 4. cuantizarlo a F16, Q8_0, Q4_0, Q4_K_M y una variante 4-bit con tablas de
#    vocabulario en 8 bits;
# 5. verificar la estructura, el tokenizador y la generación;
# 6. publicar los archivos aprobados y un manifiesto en un repositorio de
#    Hugging Face.
#
# > Tiyat arch1 **no** es un GPT-2: es un Transformer decoder-only propio. Lo
# > escribimos como `gpt2` porque la disposición de sus tensores coincide con la
# > arquitectura `gpt2` de `llama.cpp` (embeddings aprendidos, LayerNorm con sesgo,
# > GELU, 12 bloques, 24 cabezas, vocabulario de 64,000). No se cambia la arquitectura
# > ni se comparten embeddings.
#
# Este cuaderno está pensado para ejecutarse en CPU, por ejemplo en Google Colab.
# La conversión principal tarda menos de un minuto; compilar las herramientas de
# `llama.cpp` para cuantizar puede tardar algunos minutos.

# %% [markdown]
# ## 0. Prepara el espacio de trabajo
#
# Necesitamos `huggingface_hub`, `safetensors`, `numpy` y `gguf`. Si estás en una
# sesión nueva de Colab, descomenta la instalación. Para la cuantización también
# se compila `llama.cpp` desde código fuente, sin CUDA.
#
# No escribas tokens en el cuaderno. La autenticación se toma de la sesión de
# Hugging Face, de la variable de entorno `HF_TOKEN` o del panel de secretos de
# Colab.

# %%
# !pip install -q -U "huggingface_hub" "safetensors" "numpy" "gguf" "tokenizers"

# %%
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np

# %% [markdown]
# ## 1. Configuración
#
# El repositorio de origen contiene los pesos y el tokenizador. El repositorio de
# destino es donde publicaremos los GGUF. Ajusta las banderas según lo que quieras
# hacer:
#
# - `DO_QUANTIZE`: compila `llama.cpp` con el modo de tokenizador `tiyat` y genera
#   las variantes cuantizadas a partir del F32;
# - `PUSH_TO_HUB`: crea el repositorio de destino y sube los archivos publicados;
# - `PRIVATE_REPO`: crea el repositorio como privado (recomendado hasta revisar los
#   resultados);
# - `PUBLISH_VARIANTS`: tipos de cuantización que se suben. El F32 se conserva
#   localmente y el F16 es opcional.
#
# El modo `tiyat` del tokenizador requiere un parche pequeño en `llama.cpp`;
# aplicamos el mismo cambio que la aplicación Android usa. El parche y el commit de
# `llama.cpp` están fijados aquí para que el resultado sea reproducible.

# %%
MODEL_REPO = "tachiwin/tiyat_alpha_arch1"
TARGET_REPO = "tachiwin/tiyat_alpha_arch1-GGUF"
SOURCE_REVISION = "f9737af3f0838e67013aa71f20b76c5160b8267f"

WORK_DIR = Path("tiyat_gguf_work")
SOURCE_DIR = WORK_DIR / "source"
OUT_DIR = WORK_DIR / "gguf"

DO_QUANTIZE = True
PUSH_TO_HUB = True
PRIVATE_REPO = True
VERIFY_REPRODUCIBILITY = True
PUBLISH_VARIANTS = ["Q8_0", "Q4_K_M"]

LLAMA_CPP_REPO = "https://github.com/ggml-org/llama.cpp.git"
LLAMA_CPP_COMMIT = "08c00f2becc85024ef5cb4d705e402bf9a65b0a0"
LLAMA_DIR = WORK_DIR / "llama.cpp"

SOURCE_FILES = ["config.json", "tokenizer.json", "tokenizer_config.json", "model.safetensors"]

MODEL_NAME = "tiyat-arch1-alpha"
QUANT_FILES = {
    "F32": f"{MODEL_NAME}-F32.gguf",
    "F16": f"{MODEL_NAME}-F16.gguf",
    "Q8_0": f"{MODEL_NAME}-Q8_0.gguf",
    "Q4_0": f"{MODEL_NAME}-Q4_0.gguf",
    "Q4_K_M": f"{MODEL_NAME}-Q4_K_M.gguf",
    "Q4_0_Q8EMBD": f"{MODEL_NAME}-Q4_0-q8embd.gguf",
}
QUANT_COMMANDS = {
    "F16": (["F16"], []),
    "Q8_0": (["Q8_0"], []),
    "Q4_0": (["Q4_0"], []),
    "Q4_K_M": (["Q4_K_M"], []),
    "Q4_0_Q8EMBD": (["Q4_0"], ["--token-embedding-type", "q8_0", "--output-tensor-type", "q8_0"]),
}

SOURCE_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

print("Repositorio de origen :", MODEL_REPO, "@", SOURCE_REVISION)
print("Repositorio de destino:", TARGET_REPO, "(privado)" if PRIVATE_REPO else "(público)")
print("Directorio de trabajo :", WORK_DIR.resolve())

# %% [markdown]
# ## 2. Autenticación con Hugging Face
#
# Buscamos un token ya disponible, sin imprimirlo ni escribirlo en el cuaderno.
# Si no existe, se abre un inicio de sesión interactivo.

# %%
def ensure_hf_auth() -> str:
    from huggingface_hub import HfApi, get_token, login

    token = os.environ.get("HF_TOKEN") or get_token()
    if not token:
        try:
            from google.colab import userdata  # type: ignore

            token = userdata.get("HF_TOKEN")
        except Exception:
            token = None
    if not token:
        login()
        token = get_token()
    if not token:
        raise RuntimeError("No hay sesión de Hugging Face. Ejecuta huggingface_hub.login().")
    info = HfApi(token=token).whoami()
    print("Autenticado como:", info.get("name"))
    return token


def sha256_file(path: Path, chunk_size: int = 1 << 20) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for block in iter(lambda: file.read(chunk_size), b""):
            digest.update(block)
    return digest.hexdigest()


HF_TOKEN = ensure_hf_auth()

# %% [markdown]
# ## 3. Descarga los archivos de origen
#
# Descargamos los archivos en una revisión fija del repositorio y guardamos su
# SHA-256. El convertidor lee `model.safetensors`; el formato NPZ original contiene
# los mismos parámetros, pero Safetensors evita cualquier deserialización insegura.

# %%
from huggingface_hub import hf_hub_download

source_paths: dict[str, Path] = {}
source_hashes: dict[str, dict[str, Any]] = {}
for filename in SOURCE_FILES:
    path = Path(
        hf_hub_download(
            MODEL_REPO,
            filename,
            revision=SOURCE_REVISION,
            local_dir=SOURCE_DIR,
            token=HF_TOKEN,
        )
    )
    source_paths[filename] = path
    source_hashes[filename] = {
        "sha256": sha256_file(path),
        "size_bytes": path.stat().st_size,
    }
    print(f"{filename:24s} {path.stat().st_size / 1e6:8.2f} MB  {source_hashes[filename]['sha256'][:16]}…")

(OUT_DIR / "source_hashes.json").write_text(
    json.dumps(source_hashes, indent=2, sort_keys=True), encoding="utf-8"
)

# %% [markdown]
# ## 4. Reglas de conversión
#
# Los pesos de Tiyat están guardados como los ve Flax, no como los espera
# `llama.cpp`. Las reglas son estrictas:
#
# - cada tensor lineal se transpone (Flax guarda entrada × salida y GGUF salida × entrada);
# - las tablas de embeddings no se transpasan;
# - las consultas, claves y valores se aplanan de `768 × 24 × 32` a `768 × 768`, se
#   transpasan y se apilan en orden Q, K, V; la salida hace el proceso inverso;
# - el estado se carga siempre en `float32`, así los archivos cuantizados se derivan
#   todos del maestro F32 y el redondeo ocurre una sola vez;
# - si sobra o falta un tensor, o si una forma no coincide, el convertidor falla.
#
# La arquitectura GGUF es `gpt2` con 12 bloques, dimensión 768, 24 cabezas,
# feed-forward 3072, contexto máximo 918 y épsilon de LayerNorm `1e-6`. El
# tokenizador es BPE byte a byte sin predivisión (`tokenizer.ggml.pre = "tiyat"`),
# no añade BOS automáticamente y tiene 64,000 tokens.

# %%
EMBED_DIM = 768
NUM_LAYERS = 12
NUM_HEADS = 24
HEAD_DIM = EMBED_DIM // NUM_HEADS
FF_DIM = 3072
VOCAB_SIZE = 64000
MAX_CONTEXT = 918
LAYER_NORM_EPS = 1e-6

BOS_TOKEN = "<|startoftext|>"
EOS_TOKEN = "<|endoftext|>"
PAD_TOKEN = "<|pad|>"


def expected_output_shapes() -> dict[str, tuple[int, ...]]:
    shapes: dict[str, tuple[int, ...]] = {
        "token_embd.weight": (VOCAB_SIZE, EMBED_DIM),
        "position_embd.weight": (MAX_CONTEXT, EMBED_DIM),
        "output_norm.weight": (EMBED_DIM,),
        "output_norm.bias": (EMBED_DIM,),
        "output.weight": (VOCAB_SIZE, EMBED_DIM),
    }
    for layer in range(NUM_LAYERS):
        prefix = f"blk.{layer}"
        shapes.update(
            {
                f"{prefix}.attn_norm.weight": (EMBED_DIM,),
                f"{prefix}.attn_norm.bias": (EMBED_DIM,),
                f"{prefix}.attn_qkv.weight": (3 * EMBED_DIM, EMBED_DIM),
                f"{prefix}.attn_qkv.bias": (3 * EMBED_DIM,),
                f"{prefix}.attn_output.weight": (EMBED_DIM, EMBED_DIM),
                f"{prefix}.attn_output.bias": (EMBED_DIM,),
                f"{prefix}.ffn_norm.weight": (EMBED_DIM,),
                f"{prefix}.ffn_norm.bias": (EMBED_DIM,),
                f"{prefix}.ffn_up.weight": (FF_DIM, EMBED_DIM),
                f"{prefix}.ffn_up.bias": (FF_DIM,),
                f"{prefix}.ffn_down.weight": (EMBED_DIM, FF_DIM),
                f"{prefix}.ffn_down.bias": (EMBED_DIM,),
            }
        )
    return shapes


def tensor_order() -> list[str]:
    order = ["token_embd.weight", "position_embd.weight"]
    for layer in range(NUM_LAYERS):
        prefix = f"blk.{layer}"
        order += [
            f"{prefix}.attn_norm.weight",
            f"{prefix}.attn_norm.bias",
            f"{prefix}.attn_qkv.weight",
            f"{prefix}.attn_qkv.bias",
            f"{prefix}.attn_output.weight",
            f"{prefix}.attn_output.bias",
            f"{prefix}.ffn_norm.weight",
            f"{prefix}.ffn_norm.bias",
            f"{prefix}.ffn_up.weight",
            f"{prefix}.ffn_up.bias",
            f"{prefix}.ffn_down.weight",
            f"{prefix}.ffn_down.bias",
        ]
    order += ["output_norm.weight", "output_norm.bias", "output.weight"]
    return order


def load_source_weights(path: Path) -> dict[str, np.ndarray]:
    if path.suffix == ".safetensors":
        from safetensors import safe_open

        with safe_open(str(path), framework="numpy") as handle:
            return {
                name: np.asarray(handle.get_tensor(name), dtype=np.float32)
                for name in handle.keys()
            }
    if path.suffix == ".npz":
        with np.load(path, allow_pickle=False) as npz:
            return {name: np.asarray(npz[name], dtype=np.float32) for name in npz.files}
    raise ValueError(f"Formato de pesos no soportado: {path}")


def load_tokenizer_metadata(tokenizer_json: Path, tokenizer_config_json: Path):
    import gguf
    from tokenizers import Tokenizer as HFTokenizer

    data = json.loads(tokenizer_json.read_text(encoding="utf-8"))
    config = json.loads(tokenizer_config_json.read_text(encoding="utf-8"))
    model = data["model"]
    if model["type"] != "BPE":
        raise ValueError(f"Se esperaba tokenizador BPE y se encontró {model['type']!r}")

    vocab = model["vocab"]
    if len(vocab) != VOCAB_SIZE:
        raise ValueError(f"El vocabulario tiene {len(vocab)} tokens, se esperaban {VOCAB_SIZE}")

    tokens: list[str | None] = [None] * VOCAB_SIZE
    for token, idx in vocab.items():
        if not 0 <= idx < VOCAB_SIZE:
            raise ValueError(f"Id fuera de rango para {token!r}: {idx}")
        if tokens[idx] is not None:
            raise ValueError(f"Id duplicado en el vocabulario: {idx}")
        tokens[idx] = token

    added = {entry["content"]: entry for entry in data.get("added_tokens", [])}
    for content, entry in added.items():
        if vocab.get(content) != entry["id"]:
            raise ValueError(f"Token añadido inconsistente: {content!r}")
        if not entry.get("special", False):
            raise ValueError(f"Token añadido no especial; no sabemos cómo clasificarlo: {content!r}")

    token_types: list[int] = []
    for idx, token in enumerate(tokens):
        if token is None:
            token = f"[unused{idx}]"
            tokens[idx] = token
            token_types.append(int(gguf.TokenType.UNUSED))
        elif token in added:
            token_types.append(int(gguf.TokenType.CONTROL))
        else:
            token_types.append(int(gguf.TokenType.NORMAL))

    raw_merges = model["merges"]
    merges: list[str] = []
    for merge in raw_merges:
        if isinstance(merge, str):
            merges.append(merge)
        elif isinstance(merge, (list, tuple)) and len(merge) == 2:
            merges.append(f"{merge[0]} {merge[1]}")
        else:
            raise ValueError(f"Formato de merge no reconocido: {merge!r}")

    for key, expected in [("bos_token", BOS_TOKEN), ("eos_token", EOS_TOKEN), ("pad_token", PAD_TOKEN)]:
        if config.get(key) != expected:
            raise ValueError(f"tokenizer_config.json: {key}={config.get(key)!r}, se esperaba {expected!r}")

    special_ids = {}
    for name in (BOS_TOKEN, EOS_TOKEN, PAD_TOKEN):
        if name not in vocab:
            raise ValueError(f"Falta el token especial {name!r}")
        special_ids[name] = int(vocab[name])

    # Comprobamos que el post-procesador no inserte BOS/EOS por su cuenta.
    hf_tokenizer = HFTokenizer.from_file(str(tokenizer_json))
    plain = hf_tokenizer.encode("hola", add_special_tokens=False).ids
    with_special = hf_tokenizer.encode("hola", add_special_tokens=True).ids
    if plain != with_special or (plain and plain[0] == special_ids[BOS_TOKEN]):
        raise ValueError("El tokenizador añade tokens especiales automáticamente; revisar add_bos_token")

    return {
        "tokens": tokens,
        "token_types": token_types,
        "merges": merges,
        "bos_id": special_ids[BOS_TOKEN],
        "eos_id": special_ids[EOS_TOKEN],
        "pad_id": special_ids[PAD_TOKEN],
        "add_bos_token": False,
        "control_count": len(added),
    }


def convert_to_gguf(weights_path: Path, tokenizer_json: Path, tokenizer_config_json: Path, out_path: Path) -> dict[str, Any]:
    import gguf

    source = load_source_weights(weights_path)
    used: set[str] = set()

    def take(name: str) -> np.ndarray:
        if name not in source:
            raise KeyError(f"Tensor de origen faltante: {name}")
        if name in used:
            raise ValueError(f"Tensor de origen usado más de una vez: {name}")
        used.add(name)
        return source.pop(name)

    def take_shape(name: str, shape: tuple[int, ...]) -> np.ndarray:
        array = take(name)
        if tuple(array.shape) != shape:
            raise ValueError(f"{name}: forma {tuple(array.shape)}, se esperaba {shape}")
        return array

    expected_shapes = expected_output_shapes()
    order = tensor_order()
    if len(order) != len(set(order)) or set(order) != set(expected_shapes):
        raise AssertionError("La lista de tensores esperados está inconsistente")

    output: dict[str, np.ndarray] = {}

    def put(name: str, array: np.ndarray) -> None:
        if name not in expected_shapes:
            raise ValueError(f"Tensor de salida no esperado: {name}")
        if name in output:
            raise ValueError(f"Tensor de salida duplicado: {name}")
        expected = expected_shapes[name]
        if tuple(array.shape) != expected:
            raise ValueError(f"{name}: forma {tuple(array.shape)}, se esperaba {expected}")
        output[name] = np.ascontiguousarray(array, dtype=np.float32)

    put("token_embd.weight", take_shape("embedding/token_emb/embedding", (VOCAB_SIZE, EMBED_DIM)))
    put("position_embd.weight", take_shape("embedding/pos_emb/embedding", (MAX_CONTEXT, EMBED_DIM)))

    for layer in range(NUM_LAYERS):
        src = f"transformer_blocks/{layer}"
        dst = f"blk.{layer}"

        put(f"{dst}.attn_norm.weight", take_shape(f"{src}/ln1/scale", (EMBED_DIM,)))
        put(f"{dst}.attn_norm.bias", take_shape(f"{src}/ln1/bias", (EMBED_DIM,)))

        q = take_shape(f"{src}/attention/query/kernel", (EMBED_DIM, NUM_HEADS, HEAD_DIM))
        k = take_shape(f"{src}/attention/key/kernel", (EMBED_DIM, NUM_HEADS, HEAD_DIM))
        v = take_shape(f"{src}/attention/value/kernel", (EMBED_DIM, NUM_HEADS, HEAD_DIM))
        qkv_w = np.concatenate(
            [
                q.reshape(EMBED_DIM, EMBED_DIM).T,
                k.reshape(EMBED_DIM, EMBED_DIM).T,
                v.reshape(EMBED_DIM, EMBED_DIM).T,
            ],
            axis=0,
        )
        qb = take_shape(f"{src}/attention/query/bias", (NUM_HEADS, HEAD_DIM)).reshape(EMBED_DIM)
        kb = take_shape(f"{src}/attention/key/bias", (NUM_HEADS, HEAD_DIM)).reshape(EMBED_DIM)
        vb = take_shape(f"{src}/attention/value/bias", (NUM_HEADS, HEAD_DIM)).reshape(EMBED_DIM)
        qkv_b = np.concatenate([qb, kb, vb], axis=0)
        put(f"{dst}.attn_qkv.weight", qkv_w)
        put(f"{dst}.attn_qkv.bias", qkv_b)

        out_w = take_shape(f"{src}/attention/out/kernel", (NUM_HEADS, HEAD_DIM, EMBED_DIM))
        put(f"{dst}.attn_output.weight", out_w.reshape(EMBED_DIM, EMBED_DIM).T)
        put(f"{dst}.attn_output.bias", take_shape(f"{src}/attention/out/bias", (EMBED_DIM,)))

        put(f"{dst}.ffn_norm.weight", take_shape(f"{src}/ln2/scale", (EMBED_DIM,)))
        put(f"{dst}.ffn_norm.bias", take_shape(f"{src}/ln2/bias", (EMBED_DIM,)))

        up_w = take_shape(f"{src}/ffn/layers/0/kernel", (EMBED_DIM, FF_DIM))
        put(f"{dst}.ffn_up.weight", up_w.T)
        put(f"{dst}.ffn_up.bias", take_shape(f"{src}/ffn/layers/0/bias", (FF_DIM,)))

        down_w = take_shape(f"{src}/ffn/layers/2/kernel", (FF_DIM, EMBED_DIM))
        put(f"{dst}.ffn_down.weight", down_w.T)
        put(f"{dst}.ffn_down.bias", take_shape(f"{src}/ffn/layers/2/bias", (EMBED_DIM,)))

    put("output_norm.weight", take_shape("ln_final/scale", (EMBED_DIM,)))
    put("output_norm.bias", take_shape("ln_final/bias", (EMBED_DIM,)))
    put("output.weight", take_shape("output_layer/kernel", (EMBED_DIM, VOCAB_SIZE)).T)

    if source:
        raise ValueError(f"Tensores de origen sin usar: {sorted(source)[:10]} (total {len(source)})")
    if len(used) != 197:
        raise ValueError(f"Se usaron {len(used)} tensores de origen, se esperaban 197")
    missing = set(expected_shapes) - set(output)
    if missing:
        raise ValueError(f"Tensores de salida faltantes: {sorted(missing)}")
    if len(output) != 149:
        raise AssertionError(f"Se esperaban 149 tensores y se generaron {len(output)}")

    tokenizer = load_tokenizer_metadata(tokenizer_json, tokenizer_config_json)

    writer = gguf.GGUFWriter(str(out_path), "gpt2")
    writer.add_name(MODEL_NAME)
    writer.add_license("apache-2.0")
    writer.add_file_type(0)  # F32
    writer.add_uint32("gpt2.context_length", MAX_CONTEXT)
    writer.add_uint32("gpt2.embedding_length", EMBED_DIM)
    writer.add_uint32("gpt2.block_count", NUM_LAYERS)
    writer.add_uint32("gpt2.feed_forward_length", FF_DIM)
    writer.add_uint32("gpt2.attention.head_count", NUM_HEADS)
    writer.add_float32("gpt2.attention.layer_norm_epsilon", LAYER_NORM_EPS)
    writer.add_tokenizer_model("gpt2")
    writer.add_tokenizer_pre("tiyat")
    writer.add_token_list(tokenizer["tokens"])
    writer.add_token_types(tokenizer["token_types"])
    writer.add_token_merges(tokenizer["merges"])
    writer.add_bos_token_id(tokenizer["bos_id"])
    writer.add_eos_token_id(tokenizer["eos_id"])
    writer.add_pad_token_id(tokenizer["pad_id"])
    writer.add_add_bos_token(tokenizer["add_bos_token"])

    for name in order:
        writer.add_tensor(name, output[name])

    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_tensors_to_file()
    writer.close()

    return {
        "tensor_count": len(output),
        "token_count": len(tokenizer["tokens"]),
        "merge_count": len(tokenizer["merges"]),
        "control_count": tokenizer["control_count"],
        "bos_id": tokenizer["bos_id"],
        "eos_id": tokenizer["eos_id"],
        "pad_id": tokenizer["pad_id"],
        "size_bytes": out_path.stat().st_size,
        "sha256": sha256_file(out_path),
    }

# %% [markdown]
# ## 5. Escribe el maestro F32
#
# El archivo F32 es la referencia de todo lo demás. Se conserva localmente y no se
# publica: las variantes cuantizadas se generan siempre a partir de él, nunca unas
# de otras.

# %%
config = json.loads((SOURCE_DIR / "config.json").read_text(encoding="utf-8"))
expected_config = {
    "maxlen": MAX_CONTEXT,
    "embed_dim": EMBED_DIM,
    "num_transformer_blocks": NUM_LAYERS,
    "feed_forward_dim": FF_DIM,
    "num_heads": NUM_HEADS,
    "vocab_size": VOCAB_SIZE,
    "tie_embeddings": False,
}
for key, value in expected_config.items():
    if config.get(key) != value:
        raise ValueError(f"config.json: {key}={config.get(key)!r}, se esperaba {value!r}")

master_path = OUT_DIR / QUANT_FILES["F32"]
conversion_info = convert_to_gguf(
    SOURCE_DIR / "model.safetensors",
    SOURCE_DIR / "tokenizer.json",
    SOURCE_DIR / "tokenizer_config.json",
    master_path,
)
print(json.dumps(conversion_info, indent=2))
(OUT_DIR / "conversion_info.json").write_text(json.dumps(conversion_info, indent=2), encoding="utf-8")

# %% [markdown]
# ## 6. Compila `llama.cpp` y cuantiza
#
# `llama-quantize` necesita cargar el GGUF, así que su vocabulario debe entender el
# modo `tiyat`. Aplicamos el parche de tokenizador (el mismo que usa la aplicación
# Android) y compilamos solo las herramientas necesarias: `llama-quantize`,
# `llama-tokenize` y `llama-completion`.
#
# Si ya habías compilado en una ejecución anterior, se reutiliza el binario.
# Desactivamos CUDA y las descargas de red porque la cuantización es solo CPU.

# %%
TIYAT_PRETOKENIZER_PATCH = """\
diff --git a/src/llama-vocab.cpp b/src/llama-vocab.cpp
--- a/src/llama-vocab.cpp
+++ b/src/llama-vocab.cpp
@@ -512,6 +512,9 @@ struct llm_tokenizer_bpe : llm_tokenizer {
                     "\\\\p{Han}+",
                 };
                 break;
+            case LLAMA_VOCAB_PRE_TYPE_TIYAT:
+                regex_exprs = {}; // ByteLevel with use_regex=false: no pre-splitting
+                break;
             case LLAMA_VOCAB_PRE_TYPE_SUPERBPE:
                 regex_exprs = {
                     "\\\\p{N}+",
@@ -2731,6 +2734,10 @@ void llama_vocab::impl::load(llama_model_loader & ml, const LLM_KV & kv) {
                 tokenizer_pre == "cohere2moe") {
                 pre_type = LLAMA_VOCAB_PRE_TYPE_TINY_AYA;
                 clean_spaces = false;
+            } else if (
+                tokenizer_pre == "tiyat") {
+                pre_type = LLAMA_VOCAB_PRE_TYPE_TIYAT;
+                clean_spaces = false;
             } else if (
                 tokenizer_pre == "superbpe") {
                 pre_type = LLAMA_VOCAB_PRE_TYPE_SUPERBPE;
diff --git a/src/llama-vocab.h b/src/llama-vocab.h
--- a/src/llama-vocab.h
+++ b/src/llama-vocab.h
@@ -36,6 +36,7 @@ enum llama_vocab_pre_type {
     LLAMA_VOCAB_PRE_TYPE_MINERVA           = 27,
     LLAMA_VOCAB_PRE_TYPE_DEEPSEEK3_LLM     = 28,
     LLAMA_VOCAB_PRE_TYPE_GPT4O             = 29,
+    LLAMA_VOCAB_PRE_TYPE_TIYAT             = 999,
     LLAMA_VOCAB_PRE_TYPE_SUPERBPE          = 30,
     LLAMA_VOCAB_PRE_TYPE_TRILLION          = 31,
     LLAMA_VOCAB_PRE_TYPE_BAILINGMOE        = 32,
"""


def run(cmd: list[str], cwd: Path | None = None, timeout: int | None = None) -> subprocess.CompletedProcess:
    result = subprocess.run(cmd, cwd=cwd, timeout=timeout, capture_output=True, text=True)
    if result.returncode != 0:
        tail = (result.stdout or "")[-2000:] + "\n" + (result.stderr or "")[-2000:]
        raise RuntimeError(f"Falló {' '.join(cmd)}\n{tail}")
    return result


def ensure_llama_cpp() -> dict[str, Path]:
    bin_dir = LLAMA_DIR / "build" / "bin"
    tools = {
        "quantize": bin_dir / "llama-quantize",
        "tokenize": bin_dir / "llama-tokenize",
        "completion": bin_dir / "llama-completion",
    }
    stamp = LLAMA_DIR / "build" / ".tiyat-build"
    if all(path.exists() for path in tools.values()) and stamp.exists() and stamp.read_text().strip() == LLAMA_CPP_COMMIT:
        print("Reutilizando llama.cpp compilado en", bin_dir)
        return tools

    if not (LLAMA_DIR / ".git").exists():
        if LLAMA_DIR.exists():
            shutil.rmtree(LLAMA_DIR)
        run(["git", "clone", "--filter=blob:none", LLAMA_CPP_REPO, str(LLAMA_DIR)])
    run(["git", "fetch", "--depth", "1", "origin", LLAMA_CPP_COMMIT], cwd=LLAMA_DIR)
    run(["git", "checkout", "--detach", LLAMA_CPP_COMMIT], cwd=LLAMA_DIR)
    run(["git", "reset", "--hard", LLAMA_CPP_COMMIT], cwd=LLAMA_DIR)

    patch_path = (WORK_DIR / "tiyat-pretokenizer.patch").resolve()
    patch_path.write_text(TIYAT_PRETOKENIZER_PATCH, encoding="utf-8")
    check = subprocess.run(["git", "apply", "--check", str(patch_path)], cwd=LLAMA_DIR, capture_output=True, text=True)
    if check.returncode != 0:
        raise RuntimeError(f"El parche de tokenizador no aplica:\n{check.stderr}")
    run(["git", "apply", str(patch_path)], cwd=LLAMA_DIR)

    run(
        [
            "cmake", "-B", "build",
            "-DCMAKE_BUILD_TYPE=Release",
            "-DGGML_CUDA=OFF",
            "-DLLAMA_CURL=OFF",
            "-DGGML_NATIVE=ON",
            "-DLLAMA_BUILD_TESTS=OFF",
            "-DLLAMA_BUILD_EXAMPLES=OFF",
            "-DLLAMA_BUILD_SERVER=OFF",
        ],
        cwd=LLAMA_DIR,
    )
    run(
        ["cmake", "--build", "build", "--target", "llama-quantize", "llama-tokenize", "llama-completion", "-j4"],
        cwd=LLAMA_DIR,
    )
    stamp.write_text(LLAMA_CPP_COMMIT, encoding="utf-8")
    return tools


def quantize_all(tools: dict[str, Path]) -> dict[str, Path]:
    outputs: dict[str, Path] = {"F32": master_path}
    for quant, (type_args, option_args) in QUANT_COMMANDS.items():
        out_path = OUT_DIR / QUANT_FILES[quant]
        if out_path.exists():
            out_path.unlink()
        result = run(
            [str(tools["quantize"]), *option_args, str(master_path), str(out_path), *type_args],
            timeout=1800,
        )
        print(f"--- {quant}: {out_path.stat().st_size / 1e6:.1f} MB")
        print((result.stdout or "").strip().splitlines()[-1] if result.stdout else "")
        outputs[quant] = out_path
    return outputs


quantized_paths: dict[str, Path] = {"F32": master_path}
if DO_QUANTIZE:
    llama_tools = ensure_llama_cpp()
    quantized_paths = quantize_all(llama_tools)
else:
    llama_tools = None
    print("Cuantización omitida (DO_QUANTIZE=False)")

# %% [markdown]
# ## 7. Verificación básica
#
# Antes de publicar comprobamos:
#
# 1. **Estructura**: cada GGUF tiene versión 3, 149 tensores con los nombres y
#    formas esperadas, y los metadatos exactos de la especificación.
# 2. **Tokenizador**: comparamos los ids producidos por `llama-tokenize` (con el
#    parche `tiyat`) contra `tokenizers` de Hugging Face, con
#    `add_special_tokens=False`, en un corpus con espacios, acentos, apóstrofos,
#    dígitos, emoji, saltos de línea y código.
# 3. **Generación**: una continuación breve no vacía; además comparamos la
#    generación codiciosa F32 contra F16 en cinco prompts (puerta 4).
# 4. **Reproducibilidad**: si está activada, convertimos otra vez y comparamos el
#    SHA-256 del archivo maestro (puerta 7).
#
# Las puertas que requieren JAX, texto reservado o la app Android no se ejecutan
# aquí y quedan registradas como pendientes en el manifiesto.

# %%
import gguf

READER_EXPECTED_METADATA = {
    "general.architecture": "gpt2",
    "general.name": MODEL_NAME,
    "general.license": "apache-2.0",
    "gpt2.context_length": MAX_CONTEXT,
    "gpt2.embedding_length": EMBED_DIM,
    "gpt2.block_count": NUM_LAYERS,
    "gpt2.feed_forward_length": FF_DIM,
    "gpt2.attention.head_count": NUM_HEADS,
    "tokenizer.ggml.model": "gpt2",
    "tokenizer.ggml.pre": "tiyat",
    "tokenizer.ggml.bos_token_id": 1,
    "tokenizer.ggml.eos_token_id": 2,
    "tokenizer.ggml.padding_token_id": 0,
    "tokenizer.ggml.add_bos_token": False,
}


def read_gguf(path: Path):
    reader = gguf.GGUFReader(str(path))
    version = int(reader.fields["GGUF.version"].contents())
    fields = {}
    for key, field in reader.fields.items():
        if key.startswith("GGUF."):
            continue
        fields[key] = field.contents()
    return reader, fields, version


def verify_structure(path: Path, check_exact_keys: bool) -> dict[str, Any]:
    reader, fields, version = read_gguf(path)
    if version != 3:
        raise ValueError(f"{path}: versión GGUF {version}, se esperaba 3")

    tensors = {tensor.name: tensor for tensor in reader.tensors}
    expected_shapes = expected_output_shapes()
    if len(reader.tensors) != 149 or set(tensors) != set(expected_shapes):
        missing = sorted(set(expected_shapes) - set(tensors))
        extra = sorted(set(tensors) - set(expected_shapes))
        raise ValueError(f"{path}: tensores incorrectos; faltan={missing[:5]} sobran={extra[:5]}")
    for name, expected in expected_shapes.items():
        gguf_expected = tuple(reversed(expected))
        got = tuple(int(x) for x in tensors[name].shape)
        while len(got) > len(gguf_expected) and got[-1] == 1:
            got = got[:-1]
        if got != gguf_expected:
            raise ValueError(f"{path}: {name} tiene forma GGUF {got}, se esperaba {gguf_expected}")

    for key, expected in READER_EXPECTED_METADATA.items():
        if key not in fields:
            raise ValueError(f"{path}: falta metadato {key}")
        got = fields[key]
        if isinstance(expected, float):
            ok = abs(float(got) - expected) < 1e-9
        else:
            ok = got == expected
        if not ok:
            raise ValueError(f"{path}: {key}={got!r}, se esperaba {expected!r}")

    eps = float(fields["gpt2.attention.layer_norm_epsilon"])
    if abs(eps - 1e-6) > 1e-9:
        raise ValueError(f"{path}: layer_norm_epsilon={eps!r}")

    file_type = fields.get("general.file_type")
    if file_type is None:
        raise ValueError(f"{path}: falta general.file_type")

    if check_exact_keys:
        expected_keys = set(READER_EXPECTED_METADATA) | {
            "gpt2.attention.layer_norm_epsilon",
            "general.file_type",
            "tokenizer.ggml.tokens",
            "tokenizer.ggml.token_type",
            "tokenizer.ggml.merges",
        }
        got_keys = set(fields)
        if got_keys != expected_keys:
            raise ValueError(
                f"{path}: metadatos inesperados: faltan={sorted(expected_keys - got_keys)} sobran={sorted(got_keys - expected_keys)}"
            )

    tokens = fields["tokenizer.ggml.tokens"]
    token_types = [int(x) for x in fields["tokenizer.ggml.token_type"]]
    merges = fields["tokenizer.ggml.merges"]
    if len(tokens) != VOCAB_SIZE or len(token_types) != VOCAB_SIZE:
        raise ValueError(f"{path}: vocabulario o tipos con longitud incorrecta")
    if len(tokens) != len(set(tokens)):
        raise ValueError(f"{path}: tokens duplicados en el vocabulario")
    if tokens[1] != BOS_TOKEN or tokens[2] != EOS_TOKEN or tokens[0] != PAD_TOKEN:
        raise ValueError(f"{path}: tokens especiales en ids inesperados")
    control_count = sum(1 for t in token_types if t == int(gguf.TokenType.CONTROL))
    if control_count != 282:
        raise ValueError(f"{path}: {control_count} tokens de control, se esperaban 282")
    if any(t not in (int(gguf.TokenType.NORMAL), int(gguf.TokenType.CONTROL)) for t in token_types):
        raise ValueError(f"{path}: tipos de token inesperados")

    return {
        "path": str(path),
        "tensor_count": len(tensors),
        "token_count": len(tokens),
        "merge_count": len(merges),
        "control_count": control_count,
        "file_type": int(file_type),
        "size_bytes": path.stat().st_size,
        "sha256": sha256_file(path),
    }


def flatten_field(value: Any) -> Any:
    if isinstance(value, np.ndarray) and value.ndim == 0:
        return value.item()
    return value


structure_results = {}
for quant, path in quantized_paths.items():
    info = verify_structure(path, check_exact_keys=(quant == "F32"))
    structure_results[quant] = info
    print(
        f"[estructura OK] {quant:12s} tipo={info['file_type']} "
        f"{info['tensor_count']} tensores  {info['size_bytes'] / 1e6:.1f} MB  "
        f"sha256={info['sha256'][:16]}…"
    )

# %% [markdown]
# ### Tokenizador: `llama.cpp` contra Hugging Face `tokenizers`
#
# Usamos el mismo tipo de casos límite que la aplicación debe soportar. Cualquier
# diferencia bloquea la publicación.

# %%
TOKENIZER_CORPUS = [
    "Había una vez un gato que dormía en el sol.",
    "Érase una vez, en un pueblo de la sierra, alguien encendió la luz.",
    "Tachiwin tiyat kgoxtli laktsu.",
    "Niltze, ken tica? In xochitl in cuicatl.",
    "Once upon a time there was a small model.",
    " hola",
    "hola  mundo",
    "hola ",
    "línea uno\nlínea dos\n\ttabulado",
    "áéíóúüñ ÁÉÍÓÚÜÑ",
    "a\u0301e\u0301i\u0301o\u0301u\u0301",
    "apóstrofo: ' ’ ʼ ꞌ",
    "números 1234567890 3.1416 -42",
    "emoji 😀🚀🌎",
    "def f(x):\n    return x**2  # comentario\n",
    "JSON {\"clave\": [1, 2, 3]}",
    "   espacios al inicio y al final   ",
]


def hf_token_ids(tokenizer_json: Path, texts: list[str]) -> list[list[int]]:
    from tokenizers import Tokenizer as HFTokenizer

    hf_tokenizer = HFTokenizer.from_file(str(tokenizer_json))
    return [hf_tokenizer.encode(text, add_special_tokens=False).ids for text in texts]


def llama_token_ids(tool: Path, model_path: Path, texts: list[str]) -> list[list[int]]:
    results = []
    for text in texts:
        result = run([str(tool), "-m", str(model_path), "-p", text, "--ids", "--no-bos", "--log-disable"])
        lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
        ids = None
        for line in reversed(lines):
            if line.startswith("[") and line.endswith("]"):
                ids = json.loads(line)
                break
        if ids is None:
            raise ValueError(f"llama-tokenize no devolvió ids para {text!r}:\n{result.stdout}")
        results.append([int(x) for x in ids])
    return results


tokenizer_results = {}
if llama_tools is not None:
    expected_ids = hf_token_ids(SOURCE_DIR / "tokenizer.json", TOKENIZER_CORPUS)
    for quant, path in quantized_paths.items():
        got_ids = llama_token_ids(llama_tools["tokenize"], path, TOKENIZER_CORPUS)
        mismatches = [
            (text, expected, got)
            for text, expected, got in zip(TOKENIZER_CORPUS, expected_ids, got_ids)
            if expected != got
        ]
        if mismatches:
            print("Primera diferencia:", mismatches[0])
            raise ValueError(f"{quant}: {len(mismatches)} textos tokenizan distinto que Hugging Face")
        tokenizer_results[quant] = {"cases": len(TOKENIZER_CORPUS), "identical": True}
        print(f"[tokenizador OK] {quant:12s} {len(TOKENIZER_CORPUS)}/{len(TOKENIZER_CORPUS)} casos idénticos")
else:
    print("Verificación de tokenizador omitida (sin llama.cpp)")

# %% [markdown]
# ### Generación y puerta 4: F32 contra F16
#
# Ejecutamos generación codiciosa (`temperature=0`) con `llama-completion`. La
# puerta 4 compara el texto generado por F32 y F16 en cinco prompts; si difiere, se
# registra como no aprobada y no se oculta.

# %%
GENERATION_PROMPTS = [
    "Había una vez un niño que",
    "En un pueblo de la sierra",
    "Once upon a time there was",
    "La lengua totonaca se habla en",
    "def suma(a, b):\n    return a + b\n\n",
]


def generate_text(tool: Path, model_path: Path, prompt: str, max_new_tokens: int = 64) -> str:
    result = run(
        [
            str(tool),
            "-m", str(model_path),
            "-p", prompt,
            "-n", str(max_new_tokens),
            "--temp", "0",
            "--seed", "42",
            "--no-display-prompt",
            "--no-warmup",
            "--simple-io",
            "-c", str(MAX_CONTEXT),
        ],
        timeout=900,
    )
    return result.stdout


generation_results: dict[str, Any] = {}
if llama_tools is not None:
    sample_output = generate_text(llama_tools["completion"], quantized_paths["Q8_0"], GENERATION_PROMPTS[0], max_new_tokens=32)
    if not sample_output.strip():
        raise ValueError("La generación de prueba produjo texto vacío")
    print("--- Muestra Q8_0 ---")
    print(GENERATION_PROMPTS[0] + sample_output[:400])
    generation_results["sample_non_empty"] = True

    gate4_results = []
    if "F16" in quantized_paths:
        for prompt in GENERATION_PROMPTS:
            f32_text = generate_text(llama_tools["completion"], quantized_paths["F32"], prompt, max_new_tokens=64)
            f16_text = generate_text(llama_tools["completion"], quantized_paths["F16"], prompt, max_new_tokens=64)
            gate4_results.append({"prompt": prompt, "identical": f32_text == f16_text})
        gate4_pass = all(item["identical"] for item in gate4_results)
        generation_results["gate4"] = {"passed": gate4_pass, "cases": gate4_results}
        print(f"[puerta 4] F32 vs F16: {'IDÉNTICOS' if gate4_pass else 'DIFERENCIAS'}")
    else:
        generation_results["gate4"] = {"passed": False, "reason": "F16 no generado"}
else:
    print("Generación omitida (sin llama.cpp)")

# %% [markdown]
# ### Reproducibilidad
#
# Convertimos otra vez a un archivo temporal y exigimos el mismo SHA-256. El
# archivo temporal se borra al terminar.

# %%
reproducibility_passed = False
if VERIFY_REPRODUCIBILITY:
    second_path = OUT_DIR / "reproducibility-check.gguf"
    second_info = convert_to_gguf(
        SOURCE_DIR / "model.safetensors",
        SOURCE_DIR / "tokenizer.json",
        SOURCE_DIR / "tokenizer_config.json",
        second_path,
    )
    reproducibility_passed = second_info["sha256"] == conversion_info["sha256"]
    second_path.unlink()
    print(f"[reproducibilidad] {'IDÉNTICO' if reproducibility_passed else 'DIFERENTE'}: {second_info['sha256'][:16]}…")
else:
    print("Reproducibilidad omitida (VERIFY_REPRODUCIBILITY=False)")

# %% [markdown]
# ## 8. Manifiesto, portada y publicación
#
# El manifiesto es el contrato con la aplicación: nombre, cuantización, tamaño,
# SHA-256, contexto, tokenizador y puertas aprobadas. Solo se suben las variantes
# elegidas en `PUBLISH_VARIANTS`; el maestro F32 queda local.
#
# La publicación se hace con la API de Hugging Face (sin Git LFS) y el repositorio
# se crea privado si así lo indica `PRIVATE_REPO`.

# %%
gates_passed = [1]
if all(result.get("identical") for result in tokenizer_results.values()) and tokenizer_results:
    gates_passed.append(2)
if generation_results.get("gate4", {}).get("passed"):
    gates_passed.append(4)
if reproducibility_passed:
    gates_passed.append(7)
gates_passed = sorted(set(gates_passed))
gates_not_run = [3, 5, 6, 8]

converter_commit = "unknown"
try:
    converter_commit = run(["git", "rev-parse", "HEAD"]).stdout.strip()
except Exception:
    pass

notebook_path = Path("03_gguf_tiyat.py")
manifest = {
    "model": MODEL_NAME,
    "source_repo": MODEL_REPO,
    "target_repo": TARGET_REPO,
    "source_revision": SOURCE_REVISION,
    "source_files": source_hashes,
    "converter": "03_gguf_tiyat.py",
    "converter_commit": converter_commit,
    "llama_cpp_commit": LLAMA_CPP_COMMIT,
    "context_length": MAX_CONTEXT,
    "tokenizer_pre": "tiyat",
    "visibility": "private" if PRIVATE_REPO else "public",
    "files": [],
    "local_only_variants": [quant for quant in QUANT_FILES if quant not in PUBLISH_VARIANTS],
    "gates_passed": gates_passed,
    "gates_not_run": gates_not_run,
    "gates_note": "Las puertas 3 (logits contra JAX/Flax), 5 (perplejidad con texto reservado), 6 (app Android) y 8 (llama-bench) no se ejecutaron en este cuaderno.",
}
if notebook_path.exists():
    manifest["converter_sha256"] = sha256_file(notebook_path)

for quant in PUBLISH_VARIANTS:
    if quant not in quantized_paths:
        raise ValueError(f"La variante {quant} no fue generada")
    path = quantized_paths[quant]
    info = structure_results.get(quant) or verify_structure(path, check_exact_keys=False)
    manifest["files"].append(
        {
            "name": path.name,
            "quant": quant,
            "size_bytes": info["size_bytes"],
            "sha256": info["sha256"],
            "context_length": MAX_CONTEXT,
            "tokenizer_pre": "tiyat",
            "gates_passed": gates_passed,
            "gates_not_run": gates_not_run,
        }
    )

manifest_path = OUT_DIR / "manifest.json"
manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(manifest, indent=2, ensure_ascii=False))

# %%
CARD = f"""---
license: apache-2.0
language:
- multilingual
pipeline_tag: text-generation
tags:
- gguf
- tiyat
- llama.cpp
---

# Tiyat arch1 alpha — GGUF

Archivos GGUF de [`{MODEL_REPO}`](https://huggingface.co/{MODEL_REPO}) para usarse con
`llama.cpp` (arquitectura `gpt2`, tokenizador `tiyat`, contexto máximo 918 tokens).

Generados con el cuaderno [`03_gguf_tiyat.py`](https://github.com/tachiwin/tiyat_tutorial)
a partir de la revisión `{SOURCE_REVISION}`.

- Arquitectura GGUF: `gpt2`
- Bloques: 12 · dimensión 768 · 24 cabezas · feed-forward 3072
- Vocabulario: 64,000 tokens · BPE byte a byte sin predivisión (`tokenizer.ggml.pre = "tiyat"`)
- Contexto máximo: 918 tokens
- Epsilon de LayerNorm: 1e-6
- `add_bos_token`: false (BOS=`<|startoftext|>` id 1, EOS=`<|endoftext|>` id 2, PAD=`<|pad|>` id 0)

La cuantización se deriva del maestro F32 local. Consulta `manifest.json` para
tamaños, SHA-256 y el estado de las puertas de verificación. La comparación de
logits contra JAX/Flax, la evaluación de perplejidad con texto reservado y las
pruebas dentro de la app Android quedan pendientes.
"""

if PUSH_TO_HUB:
    from huggingface_hub import HfApi

    api = HfApi(token=HF_TOKEN)
    api.create_repo(TARGET_REPO, repo_type="model", private=PRIVATE_REPO, exist_ok=True)
    card_path = OUT_DIR / "README.md"
    card_path.write_text(CARD, encoding="utf-8")
    uploaded = []
    for entry in manifest["files"]:
        path = OUT_DIR / entry["name"]
        api.upload_file(
            path_or_fileobj=str(path),
            path_in_repo=entry["name"],
            repo_id=TARGET_REPO,
            repo_type="model",
        )
        uploaded.append(entry["name"])
    api.upload_file(
        path_or_fileobj=str(manifest_path),
        path_in_repo="manifest.json",
        repo_id=TARGET_REPO,
        repo_type="model",
    )
    api.upload_file(
        path_or_fileobj=str(card_path),
        path_in_repo="README.md",
        repo_id=TARGET_REPO,
        repo_type="model",
    )
    print("Publicado en", TARGET_REPO, ":", uploaded, "+ manifest.json + README.md")
else:
    print("Publicación omitida (PUSH_TO_HUB=False). Archivos locales en", OUT_DIR.resolve())
