# subtool

Tự động tạo sub (Whisper) -> dịch Trung→Việt -> burn sub bằng FFmpeg. Dùng cho video bạn có quyền sử dụng.

```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m subtool.cli video.mp4 -o output
python -m subtool.cli ./videos -o output --model medium
python -m subtool.cli video.mp4 --srt-only
```

Burn cứng cần ffmpeg có libass (`brew install homebrew-ffmpeg/ffmpeg/ffmpeg --with-libass`);
nếu không có, tool gắn sub dạng soft track.
