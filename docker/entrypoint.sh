#!/usr/bin/env bash
set -euo pipefail

# Render config file from environment variables if needed
CONFIG_FILE=${ODOO_CONFIG:-/etc/bobocorp/bobocorp.conf}
DATA_DIR=${DATA_DIR:-/var/lib/odoo}
ADDONS_PATH=${ADDONS_PATH:-/workspace/addons}
HOST=${HOST:-0.0.0.0}
PORT=${PORT:-8069}
WORKERS=${WORKERS:-0}
LIMIT_TIME_CPU=${LIMIT_TIME_CPU:-60}
LIMIT_TIME_REAL=${LIMIT_TIME_REAL:-120}
LIMIT_MEMORY_SOFT=${LIMIT_MEMORY_SOFT:-268435456}
LIMIT_MEMORY_HARD=${LIMIT_MEMORY_HARD:-536870912}
LOG_LEVEL=${LOG_LEVEL:-info}
ODOO_ADMIN_PASSWD=${ODOO_ADMIN_PASSWD:-admin}

DB_HOST=${DB_HOST:-db}
DB_PORT=${DB_PORT:-5432}
DB_USER=${DB_USER:-odoo}
DB_PASSWORD=${DB_PASSWORD:-odoo}
DB_NAME=${DB_NAME:-postgres}

mkdir -p "$(dirname "$CONFIG_FILE")" "$DATA_DIR"

if [ ! -s "$CONFIG_FILE" ]; then
  cat > "$CONFIG_FILE" <<EOF
[options]
; Common
addons_path = ${ADDONS_PATH}
data_dir = ${DATA_DIR}
db_host = ${DB_HOST}
db_port = ${DB_PORT}
db_user = ${DB_USER}
db_password = ${DB_PASSWORD}
log_level = ${LOG_LEVEL}
admin_passwd = ${ODOO_ADMIN_PASSWD}
proxy_mode = True
server_wide_modules = base,web,bobocorp_branding
; HTTP
http_interface = ${HOST}
http_port = ${PORT}
; Workers and limits for dev (tweak as needed)
workers = ${WORKERS}
limit_time_cpu = ${LIMIT_TIME_CPU}
limit_time_real = ${LIMIT_TIME_REAL}
limit_memory_soft = ${LIMIT_MEMORY_SOFT}
limit_memory_hard = ${LIMIT_MEMORY_HARD}
EOF
fi

exec "$@"
