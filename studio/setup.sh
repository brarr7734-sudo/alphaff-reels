#!/bin/bash
cd "$(dirname "$0")"; set -e
pip install -q --break-system-packages playwright sherpa-onnx soundfile numpy pillow 2>&1 | grep -vi "warn\|notice" || true
[ -f supertonic3/voice.bin ] || { curl -sL --retry 3 -o s.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2; mkdir -p supertonic3; tar xjf s.tar.bz2 -C supertonic3 --strip-components=1; rm s.tar.bz2; }
ls /usr/bin/google-chrome /usr/bin/chromium 2>/dev/null | head -1 || python3 -m playwright install chromium
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband && python3 -c "from build import tts; tts('promo','नमस्ते!'); print('voice ready')"
