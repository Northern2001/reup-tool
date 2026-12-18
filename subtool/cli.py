import argparse
import os
import sys

from .burn import burn
from .srt import write_srt
from .transcribe import transcribe
from .translate import translate

VIDEO_EXT = {".mp4", ".mov", ".mkv", ".avi", ".webm"}


def process(video: str, outdir: str, args) -> None:
    base = os.path.splitext(os.path.basename(video))[0]
    os.makedirs(outdir, exist_ok=True)
    print(f"==> {video}")
    segs = transcribe(video, args.model, args.src_whisper)
    write_srt(segs, os.path.join(outdir, f"{base}.{args.src_whisper}.srt"))
    vi = translate(segs, args.src_translate, args.target)
    srt_vi = os.path.join(outdir, f"{base}.{args.target}.srt")
    write_srt(vi, srt_vi)
    if not args.srt_only:
        burn(video, srt_vi, os.path.join(outdir, f"{base}_sub.mp4"),
             font=args.font, size=args.size)
    print(f"    xong: {outdir}")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="subtool", description="Auto sub Trung -> Việt cho video bạn có quyền sử dụng")
    p.add_argument("input", help="file video hoặc thư mục chứa video")
    p.add_argument("-o", "--out", default="output", help="thư mục đầu ra")
    p.add_argument("--model", default="small", help="Whisper model: tiny/base/small/medium/large-v3")
    p.add_argument("--src-whisper", default="zh", help="mã ngôn ngữ nguồn cho Whisper")
    p.add_argument("--src-translate", default="zh-CN", help="mã ngôn ngữ nguồn cho dịch")
    p.add_argument("--target", default="vi", help="ngôn ngữ đích")
    p.add_argument("--font", default="Arial")
    p.add_argument("--size", type=int, default=22)
    p.add_argument("--srt-only", action="store_true", help="chỉ xuất file .srt, không render video")
    args = p.parse_args(argv)

    if os.path.isdir(args.input):
        vids = sorted(os.path.join(args.input, f) for f in os.listdir(args.input)
                      if os.path.splitext(f)[1].lower() in VIDEO_EXT)
    else:
        vids = [args.input]
    if not vids:
        print("Không tìm thấy video nào.", file=sys.stderr)
        return 1
    for v in vids:
        process(v, args.out, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
