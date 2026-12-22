class Server:
    name = None
    ip = None
    status = None
    os = None


    def __init__(self, server_name = 'Невідомий', server_ip = 'Невідомий', server_status = 'Невідомий', server_os = 'Невідомий'):
        self.create_server(server_name, server_ip, server_status, server_os)
        self.get_servers()


    def create_server(self, server_name, server_ip, server_status, server_os):
        self.name = server_name
        self.ip = server_ip
        self.status = server_status
        self.os = server_os


    def get_servers(self):
        print(f'Назва сервера {self.name}, Айпі сервера: {self.ip}, Статус сервера: {self.status}, Операційна система сервера: {self.os}')


srv01 = Server('SRV01', '192.168.0.10', 'ONLINE', 'WINDOWS')
srv02 = Server()
print(srv01)