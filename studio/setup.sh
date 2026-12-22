#!/bin/bash
cd "$(dirname "$0")"; set -e
pip install -q --break-system-packages playwright onnxruntime phonemizer-fork espeakng-loader soundfile numpy pillow 2>&1 | grep -vi "warn\|notice" || true
[ -f kokoro-multi-lang-v1_0/model.onnx ] || { curl -sL --retry 3 -o k.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2; tar xjf k.tar.bz2; rm k.tar.bz2; }
ls /usr/bin/google-chrome /usr/bin/chromium 2>/dev/null | head -1 || python3 -m playwright install chromium
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband && python3 -c "import tts; print('voice ready')"
