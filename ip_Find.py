import socket
domain = input("Enter WEbsite Domain ")

ip = socket.gethostbyname(domain)

print(ip)