import os
import subprocess

# Clever Cloud exposes the port inside "PORT"
# but this PORT is used by the proxy, so we use our own safe port (ex: 5000)
app_port = "5000"

cmd = [
    "streamlit", "run", "app.py",
    "--server.port", app_port,
    "--server.address", "0.0.0.0"
]

print(f"Launching Streamlit on port {app_port} ...")
subprocess.run(cmd)
