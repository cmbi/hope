import os


def is_blocked_ip(ip_address):
    blocked_list_path = "blocked_ips"

    if not os.path.isfile(blocked_list_path):
        return False

    with open("blocked_ips", "r") as f:
        blocked_ips = f.read().split()
        return str(ip_address) in blocked_ips
