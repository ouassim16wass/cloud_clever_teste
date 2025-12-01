import os
import subprocess

port = os.environ.get("PORT", "8080")  # Clever Cloud sets this
cmd = [
    "streamlit", "run", "app.py",
    "--server.port", port,
    "--server.address", "0.0.0.0"
]

print(f"Launching Streamlit on port {port} ...")
subprocess.run(cmd)
