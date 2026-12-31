"""ONNX classifier used by the app (no TensorFlow needed at runtime)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from sankritix.config import IMAGE_SIZE

_MEAN = np.array([0.485, 0.456, 0.406], np.float32)
_STD = np.array([0.229, 0.224, 0.225], np.float32)


class OnnxModel:
    def __init__(self, path: str | Path) -> None:
        import onnxruntime as ort

        self.session = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])

    def _run(self, batch: np.ndarray) -> list[np.ndarray]:
        x = ((batch / 255.0 - _MEAN) / _STD).transpose(0, 3, 1, 2).astype(np.float32)
        return self.session.run(None, {"x": x})

    def predict(self, batch: np.ndarray, verbose: int = 0) -> np.ndarray:
        return self._run(batch)[0]

    def attention_overlay(self, image: Image.Image, class_index: int) -> Image.Image:
        resized = image.convert("RGB").resize(IMAGE_SIZE)
        cam = self._run(np.asarray(resized, np.float32)[None])[1][0, class_index]
        cam = np.maximum(cam, 0)
        cam = cam / cam.max() if cam.max() > 0 else cam
        heat = Image.fromarray(np.uint8(255 * cam)).resize(IMAGE_SIZE, Image.Resampling.BILINEAR)
        heat = np.asarray(heat, np.float32) / 255
        colors = np.stack([np.full_like(heat, 255), heat * 190, np.zeros_like(heat)], -1)
        return Image.blend(resized, Image.fromarray(colors.astype(np.uint8)), alpha=0.35)
