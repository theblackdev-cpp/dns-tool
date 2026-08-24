# A simple DNS Manager
# By TheBlackDev-cpp
# My discord: xrynkn.sys

# CODE:

from __future__ import print_function
import requests
import threading
import time
import urllib3

# Fallback del timer per Python < 3.3
get_time = getattr(time, 'perf_counter', time.time)

# Disabilita i warning SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

DNS_SERVERS = {
	"AdGuard": "94.140.14.14",
	"AdGuard Secondary": "94.140.15.15",
	"CloudFlare": "1.1.1.1",
	"Google": "8.8.8.8",
	"Quad9": "9.9.9.9"
}

results = []
lock = threading.Lock()

def test_dns(name, dns):
	url = "https://{0}/".format(dns)
	
	start = get_time()
	
	try:
		response = requests.get(
			url,
			timeout=3,
			verify=False
		)
		
		elapsed = get_time() - start
		
		with lock:
			results.append((name, dns, elapsed, response.status_code))
			
	except requests.RequestException:
		with lock:
			results.append((name, dns, None, None))
			
def test_all_dns():
	global results
	results = []
	threads = []
	
	for name, dns in DNS_SERVERS.items():
		thread = threading.Thread(
			target=test_dns,
			args=(name, dns)
		)
		threads.append(thread)
		thread.start()
		
	for thread in threads:
		thread.join()
		
	results.sort(key=lambda x: (x[2] is None, x[2]))
	return results
