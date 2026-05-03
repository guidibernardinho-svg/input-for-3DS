from network import Network

class InputController:
    def __init__(self):
        self.net = Network()

    def connect(self):
        self.net.send("CONNECT")

    def press_a(self):
        self.net.send("A_DOWN")

    def release_a(self):
        self.net.send("A_UP")
