# Use official slim Python image
FROM python:3.10-slim

# Install system utilities if needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create a non-root user required by Hugging Face (UID 1000)
RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

# Set working directory to the user's home folder (guarantees write permissions)
WORKDIR /home/user/app

# Copy requirements file (using the lightweight API dependencies)
COPY --chown=user:user requirements-api.txt requirements.txt
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy the rest of the application files
COPY --chown=user:user . .

# Expose port 7860 as required by Hugging Face Spaces
EXPOSE 7860

ENV HOST=0.0.0.0
ENV PORT=7860
ENV HEADLESS=true
ENV PYTHONUNBUFFERED=1

# Run uvicorn on port 7860
CMD ["python", "-m", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "7860"]
