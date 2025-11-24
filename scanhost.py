import csv
from common import tcp_scan, csvoutput

def scanHost(ip, startPort, endPort):
    """ Starts a TCP scan on a given IP address """

    print('[*] Starting TCP port scan on host %s' % ip)

    # Begin TCP scan on host
    openports  = tcp_scan(ip, startPort, endPort)

    print('\n[*]NOTE csv File will Only create if open port is found','\n[+] TCP scan on host %s complete' % ip)

    if openports:
        print('Open Ports List saved as CSV \n')
        csvoutput(openports,"Host_report.csv")