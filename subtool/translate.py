from typing import List

from .srt import Segment


def translate(segments: List[Segment], source: str = "zh-CN", target: str = "vi") -> List[Segment]:
    from deep_translator import GoogleTranslator

    tr = GoogleTranslator(source=source, target=target)
    texts = [s.text for s in segments]
    out: List[str] = []
    for i in range(0, len(texts), 20):  # batch to keep requests small
        out.extend(tr.translate_batch(texts[i : i + 20]))
    return [Segment(s.start, s.end, t or s.text) for s, t in zip(segments, out)]
