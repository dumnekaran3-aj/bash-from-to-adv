#!/bin/bash


read -p "if u use this tool :: y/n :: "

ip=$(ifconfig)

fil=$(echo "$ip" | grep -iE "inet")

echo "$fil"
