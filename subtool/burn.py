import os
import shutil
import subprocess


def has_libass() -> bool:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
    return " subtitles " in r.stdout


def _esc(path: str) -> str:
    return path.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def burn(video: str, srt: str, out: str, font: str = "Arial", size: int = 22,
         margin_v: int = 30, soft_fallback: bool = True) -> str:
    """Hard-burn subs. If ffmpeg lacks libass, fall back to a soft (toggleable) subtitle track."""
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("ffmpeg not found")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    if has_libass():
        style = f"FontName={font},FontSize={size},Outline=2,Shadow=0,MarginV={margin_v}"
        vf = f"subtitles='{_esc(srt)}':force_style='{style}'"
        cmd = ["ffmpeg", "-y", "-i", video, "-vf", vf, "-c:a", "copy", out]
    elif soft_fallback:
        print("[warn] ffmpeg không có libass -> chỉ gắn sub dạng soft track (bật/tắt được). "
              "Muốn burn cứng: brew install homebrew-ffmpeg/ffmpeg/ffmpeg --with-libass")
        cmd = ["ffmpeg", "-y", "-i", video, "-i", srt, "-c", "copy", "-c:s", "mov_text", out]
    else:
        raise RuntimeError("ffmpeg thiếu libass, không burn cứng được")
    subprocess.run(cmd, check=True)
    return out
