#!/bin/bash

line() {
    echo
    echo "========== $1 =========="
}

if [[ $EUID -ne 0 ]]; then
    echo "Please run with sudo"
    exit 1
fi

REPORT="security_report_$(date +%F_%H-%M).txt"
umask 077
exec > >(tee "$REPORT") 2>&1

line "System Info"
hostname
uname -r
uptime

line "Logged-in Users"
who

line "Recent Logins"
last -n 5

line "Failed SSH Logins"
if [[ -f /var/log/auth.log ]]; then
    grep "Failed password" /var/log/auth.log | tail -n 10
else
    journalctl _COMM=sshd | grep "Failed password" | tail -n 10
fi

line "Users with UID 0"
awk -F: '$3 == 0 {print $1}' /etc/passwd

line "Empty Password Accounts"
awk -F: '$2 == "" {print $1}' /etc/shadow

line "Listening Ports"
ss -tulnp

line "Top Processes"
ps aux --sort=-%cpu | head -n 6

line "World-Writable Files in /etc"
find /etc -type f -perm -0002

line "SUID Files"
find /usr -type f -perm -4000

line "Disk Usage"
df -h

line "Done"
echo "Report saved: $REPORT"
