import socket
from datetime import datetime

targetIp = input("Enter  The Target's Ip ")

startTime = datetime.now()
for port in range(1,1025):
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM) # socket.AF_INET 's mean's use the  ipv4 version  and  socket.SOCK_STREM 's mean use the TCP protocol 
    s.settimeout(0.5)
    result = s.connect_ex((targetIp,port))
    if result == 0:
        print(f"port {port} is open ")
    s.close()
end_time = datetime.now()
print(f"The Scanning Completed in {startTime-end_time}") 