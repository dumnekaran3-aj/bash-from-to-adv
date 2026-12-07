
#!/bin/bash

# =====================================
#       CLEAN API RESPONSE VIEWER
# =====================================

# Colors
GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
RESET='\033[0m'
BOLD='\033[1m'

# API URL
API_URL="$1"

# Check URL
if [[ -z "$API_URL" ]]; then
    echo -e "${RED}Usage: ./api_viewer.sh <API_URL>${RESET}"
    exit 1
fi

clear

echo -e "${CYAN}"
echo "======================================"
echo "          API RESPONSE VIEWER"
echo "======================================"
echo -e "${RESET}"

echo -e "${YELLOW}[*] Fetching API response...${RESET}"

# Fetch API
RESPONSE=$(curl -s -w "\n%{http_code}" "$API_URL")

# Extract status code
HTTP_CODE=$(echo "$RESPONSE" | tail -n 1)
BODY=$(echo "$RESPONSE" | sed '$d')

# Check HTTP status
if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
    echo -e "${RED}[!] API Request Failed${RESET}"
    echo -e "${RED}HTTP Status: $HTTP_CODE${RESET}"
    echo "$BODY"
    exit 1
fi

echo -e "${GREEN}[+] API Connected Successfully${RESET}"
echo -e "${BLUE}HTTP Status: $HTTP_CODE${RESET}"

echo ""
echo -e "${CYAN}========== API RESPONSE ==========${RESET}"

# Format JSON
if command -v jq &> /dev/null; then
    echo "$BODY" | jq .
else
    echo -e "${YELLOW}[!] jq not installed. Raw response:${RESET}"
    echo "$BODY"
fi

echo ""
echo -e "${CYAN}==================================${RESET}"
echo -e "${GREEN}[+] Done!${RESET}"
