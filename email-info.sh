
#!/bin/bash

read -p "Enter Email Address: " email

# Validate email
if [[ "$email" =~ ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$ ]]; then

    username="${email%@*}"
    domain="${email#*@}"
    extension="${domain##*.}"

    echo "------------------------"
    echo "Email Information"
    echo "------------------------"
    echo "Email     : $email"
    echo "Username  : $username"
    echo "Domain    : $domain"
    echo "Extension : .$extension"

else
    echo "Invalid Email Address!"
fi
