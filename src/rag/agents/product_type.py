"""Enum de produtos suportados (Req 12.1)."""

from __future__ import annotations

from enum import Enum


class ProductType(str, Enum):
    ASR = "asr"
    BIO = "bio"
    TRD = "trd"
    TTS = "tts"

    @classmethod
    def from_str(cls, value: str) -> "ProductType":
        try:
            return cls(value.lower())
        except ValueError as exc:
            valid = ", ".join(p.value for p in cls)
            raise ValueError(f"produto inválido: {value!r} (use um de {valid})") from exc


PRODUCT_DISPLAY_NAMES: dict[ProductType, str] = {
    ProductType.ASR: "Reconhecimento de Fala (ASR)",
    ProductType.BIO: "Biometria de Voz (BIO)",
    ProductType.TRD: "Transcrição de Diálogos (TRD)",
    ProductType.TTS: "Texto-Fala (TTS)",
}
