import platform

system = platform.system()
release = platform.release()
version = platform.version()

print("---- Starting System Info ----")
print(f"System: {system}\nRelease: {release}\nVersion: {version}\n---- End ----")
