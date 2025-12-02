import subprocess

result = subprocess.run(["systemctl", "is-active", "--quiet", "nginx"])
if result.returncode == 0:
    print("Nginx active")
else:
    print("Nginx down")
