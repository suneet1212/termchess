import socket
import time
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--dest_ip", type=str, help="destination IP of other peer", required=True)
ap.add_argument("--dest_port", type=int, help="destination port of other peer", required=True)
ap.add_argument("--source_port", type=int, help="source port of this peer", required=True)
args = ap.parse_args()

UDP_IP = args.dest_ip
DEST_PORT = args.dest_port
SRC_PORT=args.source_port
MESSAGE = "hello peer!"

print("UDP target IP:", UDP_IP)
print("UDP target port:", DEST_PORT)
print("message:", MESSAGE)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # UDP
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("0.0.0.0", SRC_PORT))
for _ in range(10):
    sock.sendto(bytes(MESSAGE, "utf-8"), (UDP_IP, DEST_PORT))
    time.sleep(0.5)
sock.close()

