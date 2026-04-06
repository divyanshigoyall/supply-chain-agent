# Use lightweight Python image
FROM python:3.13-slim

# Install uv (fast dependency manager)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Copy project files
COPY . /app

# Ensure logs are visible immediately
ENV PYTHONUNBUFFERED=1

# Install dependencies using uv.lock
RUN uv sync --locked

# Default port (Cloud Run / local override)
ENV PORT=8080
EXPOSE 8080

# Run MCP server
CMD ["uv", "run", "server.py"]