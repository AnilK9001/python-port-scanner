import socket
import threading
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

print("="*50)
print("Python Port Scanning Tool.")
print("="*50)


website = input("Enter the target ip or hostname: ")
try:
    ip = socket.gethostbyname(website)
    print("Target Ip: "+ip)

except socket.gaierror:
    print("Hostname could not be resolved.")
    exit()

open_port= []

def scan_port(port):
    s=  socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)


    try:
        result = s.connect_ex((ip,port))
        if result == 0:
           print(f"[Open] Port {port}")
           open_port.append(port)
    except socket.error:
        print(f"Could not connect to port {port}")
    finally:
         s.close()

start_time = datetime.now()
print("\n Scanning Started...")

with ThreadPoolExecutor(max_workers = 100) as executor:
      executor.map(scan_port, range(1, 10000))
#  for port in range(1,10000):
#    thread = threading.Thread(target=scan_port, args=(port,))
#    thread.start()



print("+"*50)
print("Scanning Completed.")
print("Open Ports: "+str(sorted(open_port)))
print("Time taken : ", datetime.now() - start_time)


#save the file
with open("result.txt","w")as file:
    file.write("Target Ip: "+ip+"\n")
    file.write("Open Ports: "+str(sorted(open_port)))

print("\n Result saved in result.txt file.")
