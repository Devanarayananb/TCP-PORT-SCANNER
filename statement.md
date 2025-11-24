# Project Statement: TCP Port Scanner

## Problem Statement

The objective of this project is to address the need for identifying open TCP ports on individual hosts or across a range of hosts within a network. In network administration and cybersecurity, it is crucial to understand which services are exposed to the network to assess potential vulnerabilities, ensure compliance, and maintain a secure infrastructure. Manual checking of ports is inefficient and impractical for large networks. Therefore, a straightforward and effective tool is required to automate this discovery process, providing insights into the network's attack surface.

## Scope of the Project

This project delivers a command-line utility for performing basic TCP port scanning. Its primary scope includes:

*   **Single Host Scan:** The ability to scan a specified IP address for open TCP ports within a user-defined range.
*   **Result Reporting:** Displaying identified open ports on the console and saving them into a structured CSV file for further analysis.

The project does not include advanced scanning techniques (e.g., SYN scans, UDP scans), service version detection, or vulnerability exploitation.

## Target Users

The primary target users for this TCP Port Scanner include:

*   **Network Administrators:** For quick assessment of network services and configuration verification.
*   **Security Professionals:** For initial reconnaissance in penetration testing or security audits to identify exposed services.
*   **Students and Learners:** As an educational tool to understand the fundamentals of network scanning and socket programming.

## High-Level Features

*   **Flexible Target Specification:** Scan either a single IP address or an entire IP network segment.
*   **Customizable Port Range:** Users can define the starting and ending ports for the scan.
*   **Clear Console Feedback:** Provides real-time updates on discovered open ports.
*   **Data Export:** Generates CSV reports (`Host_report.csv`) of all identified open ports for easy record-keeping and integration with other tools.
