# DNS Benchmark tool                                                                                           /\_/\
                                                                                                              ( o.o )
A lightweight, multi-threaded DNS response time testing tool written in Python. Compatible                     > ^ <
across Python 2.7 and Python 3.x versions.

> **Created on:** August 24, 2026 in Rome, italy at 4PM (italian time)
> **Status:** End of Life (EOL) / Archived - No future versions will be released.


---
                                                                                                              
## OVERVIEW

This tool allows you to measure and compare the latancy of various DNS servers concurrently using Python's threading capatibilities.
Results are automatically sorted from fastest to slowest for clear comparision.

### KEY FEATURES

- **Multi-threaded:** Tests multiple DND servers in parallel for maximum speed.
- **Cross-Version Compatibility:** Fully supported on both **Python 2.7** and **Python 3.x** environments.
- **Simple TUI:** Lightweight terminal user interface.

---

## Requirements & Installation

1. **Clone the repository:**
   '''bash
   git clone [https://github.com/theblackdev-cpp/dns-tool.git](https://github.com/theblackdev-cpp/dns-tool.git)
   cd dns-benchmark-tool
   '''
   
2. **Install dependencies**
'''bash
pip install requests urllib3
'''

or

'''bash
pip3 install requests urllib3
'''

3. Launch the script using Python
'''bash
python main.py
'''

or

'''bash
python3 main.py
'''

---

# EXAMPLES!!

1. Terminal interface:

###########################
#        DNS TOOL         #
###########################
# 1. TEST DNS             #
# 2. EXIT                 #
###########################

$ 1

2. Example Output:

Testing DNS servers...

[*] Quad9              9.9.9.9         0.332s
[*] CloudFlare         1.1.1.1         0.497s
[*] Google             8.8.8.8         0.559s
[*] AdGuard Secondary  94.140.15.15    0.733s
[*] AdGuard            94.140.14.14    0.736s

---

# LICENSE

THIS PROJECT IS OPEN-SOURCE AND AVAILABLE UNDER THE **BSD LICENSE**.


# MY DISCORD!!!!!!!

xrynkn.sys
