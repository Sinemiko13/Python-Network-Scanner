# Python Network Service Scanner

A professional TCP port scanner designed for service discovery and network reconnaissance. This tool demonstrates core networking concepts such as the TCP Three-Way Handshake.

## Key Features
- **Efficient Scanning:** Quickly iterates through common ports (1-1024).
- **Service Mapping:** Identifies protocol names (e.g., DNS, HTTP) using system-level socket calls.
- **Robust Error Handling:** Managed timeouts and connection error handling for stable execution.

## Technical Details
The scanner utilizes the `socket` library to attempt connections. By analyzing the return codes of `connect_ex`, it determines the state of the target port without crashing on closed connections.

## How to Run
# 1. Clone this repo
# 2. Run: `python scanner.py`
# 3. Enter target IP (e.g., 8.8.8.8)
