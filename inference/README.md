# AuraForest Acoustic Inference Pipeline (`inference/`)

Production audio preprocessing, model loading, classification postprocessing, and open-set unknown-sound discovery for AuraForest Sentinel.

---

## Module Overview

| File | Key Classes | Responsibility |
| :--- | :--- | :--- |
| `preprocessor.py` | `PreProcessor` | Converts raw PCM arrays or audio files into training-matched normalized log-mel spectrograms. |
| `model_loader.py` | `ModelLoader` | Resolves and loads trained checkpoints (`mobilenet_v3_small` or `aura_cnn`) from `models/checkpoints/` via `ConfigManager`. |
| `device.py` | `DeviceManager` | Selects compute backend (`cuda` when available, else `cpu`). |
| `postprocessor.py` | `PostProcessor` | Applies softmax normalization, maps class indices via `LabelEncoder`, and applies `unknown_threshold` gating (default `0.45`). |
| `types.py` | `PredictionResult` | Dataclass carrying `label`, `class_id`, `confidence`, `top_k`, and `inference_time_ms`. |
| `predictor.py` | `Predictor` | End-to-end production inference orchestrator integrating `MultiEventAnalyzer` and `UnknownDiscoveryManager` (DBSCAN open-set clustering). |

---

## Training-Matched Signal Pipeline (`PreProcessor`)

```text
Mono PCM / Audio File
  -> Resample to 16,000 Hz mono
  -> Standardize to 5.0 seconds (truncate or zero-pad)
  -> Peak normalization
  -> Mel Spectrogram (n_fft=1024, hop_length=512, n_mels=128, fmin=20 Hz, fmax=8000 Hz, power=2.0)
  -> log power_to_db(ref=np.max)
  -> Per-spectrogram z-score normalization
  -> Classifier Tensor -> PostProcessor -> PredictionResult
```

---

## Unknown Sound & Multi-Event Integration

`Predictor` supports open-set discovery (`enable_unknown_discovery=True` by default, `unknown_confidence_threshold=0.60`, `unknown_margin_threshold=0.15`, `unknown_buffer_size=500`, `unknown_clustering_batch_size=30`) so ambiguous or novel acoustic signatures are buffered with embeddings for DBSCAN clustering and Field Ranger review rather than forced into incorrect threat categories.

---

## Running Inference Tests

```powershell
.\.venv\Scripts\pytest tests/inference -q
```
