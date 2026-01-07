import socket
import threading

TargetIp  =  input("Enter The target's Ip ")

def port_scanner(port):
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((TargetIp,port))
    if result == 0:
        service = socket.getservbyport(port)
        print(f"Port {port} - {service} is Open  ")
    s.close()

for port in range(1,1025):
    thred = threading.Thread(target=port_scanner,args=(port,))
    thred.start()

print("Scan Completed ")