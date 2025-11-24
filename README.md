# TCP Port Scanner

## Overview

This is a simple, command-line TCP port scanner written in Python. It is designed to scan a single host on a network to identify open TCP ports. Scan results are displayed in the terminal and automatically saved to a CSV file for analysis if open ports are found.

This project was developed as a practical application of network programming concepts.

## Features

*   **Host Scanning:** Scan a single target IP address.
*   **Custom Port Selection:** Specify the exact port or range of ports to scan.
*   **Console Output:** View open ports in real-time in the terminal.
*   **CSV Reporting:** Automatically save a list of found open ports to `Host_report.csv`.

## Technologies & Tools

*   **Language:** Python 3
*   **Core Libraries:**
    *   `socket` for low-level network connections.
    *   `sys` for command-line argument parsing.
    *   `csv` for writing reports.

## Installation & Usage

### Prerequisites

*   Python 3 must be installed on your system.

### Installation

No special installation is required. Simply download or clone the project files:

```bash
git clone https://github.com/Devanarayananb/TCP-PORT-SCANNER.git
cd TCP-PORT-SCANNER
```

### How to Run

The script is run from the command line and has two primary modes: scanning a single host or scanning a network range.

#### 1. Scan a Single Host

Use the following command structure to scan a single IP address:

```bash
python main.py <IP address> <start port> <end port>
```

**Example:**

```bash
python main.py 192.168.1.10 1 1000
```

**Example Output:**

```
[*] Starting TCP port scan on host 192.168.1.10
[+] 192.168.1.10:80/TCP Open
[+] 192.168.1.10:443/TCP Open
[*] TCP scan on host 192.168.1.10 complete
Open Ports List saved as CSV
```

This will also create a `Host_report.csv` file with the results.

## Instructions for Testing

You can easily test the scanner on your local machine.

1.  **Start a simple service:** Open a terminal and run a simple Python web server on a known port (e.g., port 8000).

    ```bash
    python -m http.server 8000
    ```

2.  **Scan for the service:** Open a second terminal and run the port scanner to check for the port you just opened on your local machine (`127.0.0.1`).

    ```bash
    python main.py 127.0.0.1 7999 8001
    ```

3.  **Verify the output:** The scanner should report that port 8000 is open.

    ```
    [*] Starting TCP port scan on host 127.0.0.1
    [+] 127.0.0.1:8000/TCP Open
    [*] TCP scan on host 127.0.0.1 complete
    Open Ports List saved as CSV
    ```
