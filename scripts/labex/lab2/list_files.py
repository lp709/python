import subprocess

result = subprocess.run(["ls", "-la"], capture_output=True)
output_string = result.stdout.decode("utf-8")

print("--- Command Output ---")
print(output_string)
