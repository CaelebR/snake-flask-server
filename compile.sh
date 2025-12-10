#!/bin/bash

docker run --rm \
  -v $(pwd):/src \
  emscripten/emsdk:latest \
  emcc snake.cpp \
    -o static/engine.js \
    -lembind \
    -s MODULARIZE=1 \
    -s EXPORT_ES6=1 \
    -s EXPORT_NAME=createEngineModule \
    -s ALLOW_MEMORY_GROWTH=1 \
    -O3

echo "✓ Compiled snake.cpp → static/engine.js + static/engine.wasm"