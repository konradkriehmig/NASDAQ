import socket
import time


# create udp socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
message = b"10"
address = "10.0.0.255"
port = 8080


while True:
	s.sendto(message, (address, port))
	time.sleep(2)
