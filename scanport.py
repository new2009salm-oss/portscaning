import socket

ip_addr = input("Enter IP:")

for port in range(1,65535):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = s.connect_ex((ip_addr , port))
    if result == 0:
        print(f"port is open {port}")
    else:
        print(f"port is open {port}")



