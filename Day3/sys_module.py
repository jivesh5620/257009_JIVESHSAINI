import sys

print("Python Version: ",sys.version)
print("Platform: ",sys.platform)
print("Executable Path: ",sys.executable)
print("Module Search Paths: ",sys.path)
print("Loaded Modules: ",list(sys.modules.keys())[:10])  # Displaying only first 10 modules for brevity 
print("Current Recursion Limit: ",sys.getrecursionlimit())
sys.setrecursionlimit(1500)
