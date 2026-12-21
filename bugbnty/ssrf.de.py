import ipaddress
import socket
from urllib.parse import urlparse
import requests


def is_safe_url(target_url: str, allowed_hosts: set[str]) -> bool:

    parsed = urlparse(target_url)


    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        return False


    if parsed.hostname.lower() not in allowed_hosts:
        return False
    try:

        addr_info = socket.getaddrinfo(parsed.hostname, parsed.port or 443, type=socket.SOCK_STREAM)

    except socket.gaierror:
        return False


    for _, _, _, _, sockaddr in addr_info:
        ip = ipaddress.ip_address(sockaddr[0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_multicast or ip.is_reserved:
            return False
    return True


def fetch_safe(target_url: str, allowed_hosts: set[str]) -> str | None:


    if not is_safe_url(target_url, allowed_hosts):
        return None
    response = requests.get(target_url, allow_redirects=False, timeout=5)


    response.raise_for_status()


    return response.text
