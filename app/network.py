import socket

class Network:
    def __init__(self, ip="192.168.0.10", port=5000):
        self.ip = ip
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def send(self, msg):
        self.sock.sendto(msg.encode(), (self.ip, self.port))
