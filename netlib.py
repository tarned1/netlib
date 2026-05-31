import socket

class Server:
    def __init__(self, host: str = "0.0.0.0", port: int = 54000):
        self.host = host
        self.port = port

        self.listen_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.listen_socket.bind((self.host, self.port))
        self.listen_socket.listen()

        print(f"Server listening on {self.host}:{self.port}")

        self.client_socket, self.client_address = self.listen_socket.accept()

        print(f"Client connected: {self.client_address}")

    def get_client_socket(self):
        return self.client_socket

    def close(self):
        self.listen_socket.close()
        self.client_socket.close()

class Client:
    def __init__(self, server_ip: str, port: int = 54000):
        self.server_ip = server_ip
        self.port = port

        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((self.server_ip, self.port))

        print(f"Client connected: {self.server_ip}:{self.port}")

    def close(self):
        self.client_socket.close()