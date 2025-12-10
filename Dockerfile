# Stage 1: Compile C++ to WebAssembly
FROM emscripten/emsdk:3.1.39 AS builder

WORKDIR /src

# Copy C++ source
COPY engine.cpp .

# Compile to WASM with embind support
# IMPORTANT: Use -s EXPORT_ES6=0 for UMD-style export
RUN emcc engine.cpp -o engine.js \
    -lembind \
    -s MODULARIZE=1 \
    -s EXPORT_NAME="createEngineModule" \
    -s ALLOW_MEMORY_GROWTH=1 \
    -s ENVIRONMENT=web \
    -O2

# Verify compilation succeeded
RUN ls -la engine.js engine.wasm

# Stage 2: Python runtime
FROM python:3.11-slim

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Copy static files
COPY static/ ./static/

# Copy compiled WASM from builder stage
COPY --from=builder /src/engine.js ./static/
COPY --from=builder /src/engine.wasm ./static/

EXPOSE 5000

CMD ["python", "app.py"]