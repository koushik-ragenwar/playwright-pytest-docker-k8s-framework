# ============================================================
# STAGE 1 — Builder
# We install dependencies here, separate from the final image.
# This is called a multi-stage build — it keeps the final
# image smaller by not including build tools we don't need
# at runtime.
# ============================================================
FROM python:3.12-slim AS builder

# Why python:3.12-slim?
# 'python:3.12' is the official Python image (based on Debian Linux).
# '-slim' is a stripped-down version — smaller, faster to download.
# Every FROM line creates a new layer in the image.

# Set the working directory inside the container.
# All subsequent commands run from this path.
# Think of it as: cd /app
WORKDIR /app

# Copy ONLY requirements first (before the rest of your code).
# Why? Docker caches each layer. If requirements.txt didn't change,
# Docker reuses the cached pip install layer — much faster rebuilds.
COPY requirements.txt .

# Install Python dependencies
# --no-cache-dir: don't cache downloaded packages (smaller image)
# --upgrade pip: make sure pip itself is current
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ============================================================
# STAGE 2 — Final image
# We start fresh from the same base, copy only what we need.
# The builder stage's temporary files are discarded.
# ============================================================
FROM python:3.12-slim

# Install system dependencies that Playwright browsers need.
# Playwright's Chromium requires these Linux libraries to run.
# These are NOT Python packages — they're OS-level packages
# installed with 'apt-get' (Debian's package manager).
RUN apt-get update && apt-get install -y \
    # Fonts
    fonts-liberation \
    # Graphics libraries Chromium needs
    libatk-bridge2.0-0 \
    libatk1.0-0 \
    libcups2 \
    libdbus-1-3 \
    libdrm2 \
    libgbm1 \
    libgtk-3-0 \
    libnss3 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxkbcommon0 \
    libxrandr2 \
    libxshmfence1 \
    xdg-utils \
    # Clean up apt cache to shrink image size
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy installed Python packages from the builder stage.
# This is the key multi-stage trick — we get the packages
# without the build infrastructure.
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Install Playwright browser binaries (Chromium only — smaller).
# We only install chromium because it covers ~95% of web traffic
# and keeps the image size manageable.
RUN playwright install chromium && \
    playwright install-deps chromium

# Copy your project code into the container.
# The dot on the left = everything in your project folder.
# The dot on the right = the WORKDIR (/app).
COPY . .

# Create the reports directory inside the container.
# Tests write reports/screenshots here, which we'll mount
# back to our local machine using volumes.
RUN mkdir -p reports/logs reports/screenshots

# Set environment variables with sensible defaults.
# These can be overridden when running the container.
ENV HEADLESS=true
ENV BROWSER=chromium
ENV PYTHONPATH=/app
# PYTHONUNBUFFERED=1 ensures Python output appears immediately
# in Docker logs (not buffered — important for seeing test progress)
ENV PYTHONUNBUFFERED=1

# The default command when someone runs this container.
# This is what executes when you do 'docker run qa-framework'.
# It can be overridden by appending a command to 'docker run'.
CMD ["pytest", "tests/", "-v", "--tb=short"]