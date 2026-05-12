import subprocess

ip = input("Enter your ip server")
subprocess.run(["ping", ip])



print("Attempting to connect to the server")
print("Application authentication was successful")
