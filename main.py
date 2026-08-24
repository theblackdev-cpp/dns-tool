# A Textual Interface for dns_manager.py

from __future__ import print_function
from dns_manager import test_all_dns

# Gestione cross-version per l'input da terminale
try:
	get_input = raw_input
except NameError:
	get_input = input

def main():
	while True:
		print("\n################################")
		print("#         DNS TOOL             #")
		print("################################")
		print("# 1. TEST DNS                  #")
		print("# 2. EXIT                      #")
		print("################################")
		
		choice = get_input("\n$ ")
		
		if choice == "1":
			print("\nTesting DNS servers...\n")
			results = test_all_dns()
			
			for name, dns, elapsed, status in results:
				if elapsed is not None:
					print("[*] {:<18} {:<15} {:.3f}s".format(name, dns, elapsed))
				else:
					print("[-] {:<18} {:<15} OFFLINE".format(name, dns))
					
		elif choice == "2":
			print("Goodbye!")
			break
			
		else:
			print("Invalid option.")
			
if __name__ == "__main__": 
	main()
