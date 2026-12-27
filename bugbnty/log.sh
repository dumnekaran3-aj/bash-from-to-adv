#!/bin/bash

LOG_FILE="${1:-/var/log/nginx/access.log}"

if [[ ! -f "$LOG_FILE" ]]; then
    echo "Error: Log file '$LOG_FILE' not found."
    exit 1
fi

echo "=== Log Summary for: $LOG_FILE ==="
echo "Total Requests: $(wc -l < "$LOG_FILE")"

echo -e "\n--- Top 10 Requesting IP Addresses ---"
awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -n 10

echo -e "\n--- HTTP Status Code Breakdown ---"
awk '{print $9}' "$LOG_FILE" | grep -E '^[0-9]{3}$' | sort | uniq -c | sort -nr

echo -e "\n--- Top 5 Requested Endpoints ---"
awk '{print $7}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -n 5

echo -e "\n--- Recent 404 / 500 Errors (Last 5) ---"
grep -E ' (404|500|502|503) ' "$LOG_FILE" | tail -n 5
