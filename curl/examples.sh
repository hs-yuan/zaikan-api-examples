#!/usr/bin/env bash
set -euo pipefail

API="${ZAIKAN_API_URL:-https://api.zaikan.design/v1}"

echo "==> 1. Fetch public model catalog (no auth required)"
MODELS_JSON="$(curl -sS "$API/models")"
printf '%s\n' "${MODELS_JSON:0:600}..."
echo ""

echo "==> 2. Estimate credits for a 4s 720p video (no charge)"
curl -sS -X POST "$API/models/estimate" \
  -H "Content-Type: application/json" \
  -d '{"model_id":"video/v41","resolution":"720p","duration_sec":4,"aspect_ratio":"16:9"}'
echo ""
