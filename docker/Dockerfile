# Simple Odoo 19 dev image building only Python deps; source is mounted at runtime
FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8

# System dependencies for building Python wheels and libs used by Odoo
RUN apt-get update \ 
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        build-essential \
        gcc \
        git \
        libpq-dev \
        libldap2-dev \
        libsasl2-dev \
        libxml2-dev \
        libxslt1-dev \
        zlib1g-dev \
        libjpeg-dev \
        libffi-dev \
        postgresql-client \
        curl \
        ca-certificates \
        tini \
    && rm -rf /var/lib/apt/lists/*

# Create a virtual environment for cleanliness (optional but nice)
ENV VENV=/opt/venv
RUN python -m venv "$VENV"
ENV PATH="$VENV/bin:$PATH"

# Pre-install Python requirements to cache layers; project code will be mounted
WORKDIR /opt/odoo
COPY requirements.txt ./
RUN pip install --upgrade pip setuptools wheel \ 
    && pip install -r requirements.txt

# Create directories for data and config
RUN mkdir -p /var/lib/odoo /etc/bobocorp
VOLUME ["/var/lib/odoo"]

# Copy entrypoint and default config
COPY docker/entrypoint.sh /entrypoint.sh
COPY docker/bobocorp.conf /etc/bobocorp/bobocorp.conf
RUN chmod +x /entrypoint.sh

# Odoo default ports
EXPOSE 8069 8072

# Work from a neutral app dir; source will be bind-mounted
WORKDIR /workspace

ENTRYPOINT ["/usr/bin/tini", "--", "/entrypoint.sh"]
CMD ["python", "./odoo-bin", "-c", "/etc/bobocorp/bobocorp.conf"]
