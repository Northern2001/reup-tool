from typing import List

from .srt import Segment


def transcribe(video: str, model_size: str = "small", language: str = "zh") -> List[Segment]:
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="auto", compute_type="auto")
    segments, _ = model.transcribe(video, language=language, vad_filter=True)
    return [Segment(s.start, s.end, s.text) for s in segments if s.text.strip()]
