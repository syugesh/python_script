import argparse
import subprocess
import getpass
import socket


def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True).strip()
    except Exception:
        return "N/A"


def get_distro():
    return run_cmd("uname -a")


def get_memory():
    return run_cmd("free -h")   


def get_cpu():
    return run_cmd("lscpu")


def get_user():
    return getpass.getuser()


def get_load():
    return run_cmd("uptime")


def get_ip():
    return run_cmd("hostname -I")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("-d", action="store_true")
    parser.add_argument("-m", action="store_true")
    parser.add_argument("-c", action="store_true")
    parser.add_argument("-u", action="store_true")
    parser.add_argument("-l", action="store_true")
    parser.add_argument("-i", action="store_true")

    args = parser.parse_args()


    if args.d:
        print("Distro Info:", get_distro())

    if args.m:
        print("Memory Info:", get_memory())

    if args.c:
        print("CPU Info:", get_cpu())

    if args.u:
        print("User:", get_user())

    if args.l:
        print("Load Avg:", get_load())

    if args.i:
        print("IP Address:", get_ip())


if __name__ == "__main__":
    main()