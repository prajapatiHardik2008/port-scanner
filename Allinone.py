import socket
import threading
from colorama import Fore, Style, init
def scanner():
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
def ipFinder():
    
    domain = input("Enter WEbsite Domain ")
    try:
        ip = socket.gethostbyname(domain)
        print(ip)
    except socket.gaierror:
        print("Invalid domain or no internet connection")

print(Fore.GREEN+'''
 /$$                                     /$$      /$$           /$$  /$$$$$$        /$$   /$$             /$$    
| $$                                    | $$  /$ | $$          | $$ /$$__  $$      | $$$ | $$            | $$    
| $$        /$$$$$$  /$$$$$$$   /$$$$$$ | $$ /$$$| $$  /$$$$$$ | $$| $$  \__/      | $$$$| $$  /$$$$$$  /$$$$$$  
| $$       /$$__  $$| $$__  $$ /$$__  $$| $$/$$ $$ $$ /$$__  $$| $$| $$$$          | $$ $$ $$ /$$__  $$|_  $$_/  
| $$      | $$  \ $$| $$  \ $$| $$$$$$$$| $$$$_  $$$$| $$  \ $$| $$| $$_/          | $$  $$$$| $$$$$$$$  | $$    
| $$      | $$  | $$| $$  | $$| $$_____/| $$$/ \  $$$| $$  | $$| $$| $$            | $$\  $$$| $$_____/  | $$ /$$
| $$$$$$$$|  $$$$$$/| $$  | $$|  $$$$$$$| $$/   \  $$|  $$$$$$/| $$| $$            | $$ \  $$|  $$$$$$$  |  $$$$/
|________/ \______/ |__/  |__/ \_______/|__/     \__/ \______/ |__/|__/            |__/  \__/ \_______/   \___/  
''')
while True:
    print(Fore.GREEN +"|-----MAIN MENU-----|")
    print(Fore.GREEN +"|-------------------|")
    print(Fore.GREEN +"| 1 : Port Scanning |")
    print(Fore.GREEN+ "| 2 : Ip finder     |")
    print(Fore.RED +  "| 3 : Exit          |")
    print(Fore.GREEN +"|-------------------|")
    choice = int(input("Enter your Choice "))
    if choice == 1:
        scanner()
    elif choice == 2:
        ipFinder()
    else:
        break