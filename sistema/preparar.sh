#!/bin/bash
# Recrea el entorno en /home/claude. Uso: bash sistema/preparar.sh
set -e
D="$(cd "$(dirname "$0")" && pwd)"; H=/home/claude
mkdir -p $H/v $H/ti/package $H/ti/out $H/bh/out $H/tts $H/m
cp "$D/base/lib.py" $H/v/; cp "$D/base/ship.py" $H/ti/; cp "$D/base/land-50m.json" $H/ti/package/
cp "$D"/titanic/*.py $H/ti/; cp "$D"/agujero/* $H/bh/
pip install --break-system-packages -q cairocffi opencv-python-headless soundfile numpy scipy 2>&1 | grep -i "^error" || true
[ -d $H/venv ] || python3 -m venv --system-site-packages $H/venv
$H/venv/bin/pip install -q "sherpa-onnx==1.12.40" scipy
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d $H/tts/vits-piper-es_ES-davefx-medium ] || curl -sSL --fail $R/tts-models/vits-piper-es_ES-davefx-medium.tar.bz2 | tar xj -C $H/tts
[ -d $H/m/sherpa-onnx-whisper-turbo ] || curl -sSL --fail $R/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 | tar xj -C $H/m
cd $H/bh && gcc -O3 -march=native -ffast-math -shared -fPIC bh.c -o bh.so -lm
echo LISTO
