from common import tcp_scan, csvoutput

def scanRange(network, startPort, endPort):
    """ Starts a TCP scan on a given IP address range """

    print('[*] Starting TCP port scan on network %s.0' % network)
    all_openports = []

    # Iterate over a range of host IP addresses and scan each target
    for host in range(1, 255):
        ip = network + '.' + str(host)
        all_openports.extend(tcp_scan(ip, startPort, endPort))

    print('\n[*]NOTE csv File will Only create if open port is found','[+] TCP scan on network %s.0 complete' % network)
    if all_openports:
        print('Open Ports List saved as CSV \n''\n NOTE csv File will Only create if open port is found')
        csvoutput(all_openports,"Ranged_report.csv")