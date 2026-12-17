#!/usr/bin/env python3
# 7COM2008 Task 3 - Reaching a cloud web site (render.com) from Mininet
# Student ID: 25097244
# H1 and H2 connect to s1. The chain s1-s2-s3 ends at a NAT node,
# which shares the VM internet connection with the Mininet hosts.

from mininet.net import Mininet
from mininet.node import OVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel, info


def build_network():
    # Private subnet chosen so it does not clash with VirtualBox NAT (10.0.2.0/24)
    net = Mininet(controller=None, switch=OVSSwitch, ipBase='192.168.50.0/24')

    info('*** Adding hosts\n')
    h1 = net.addHost('h1', ip='192.168.50.1/24', mac='00:00:00:00:03:01')
    h2 = net.addHost('h2', ip='192.168.50.2/24', mac='00:00:00:00:03:02')

    info('*** Adding three switches (standalone learning switches)\n')
    s1 = net.addSwitch('s1', failMode='standalone')
    s2 = net.addSwitch('s2', failMode='standalone')
    s3 = net.addSwitch('s3', failMode='standalone')

    info('*** Adding links\n')
    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(s1, s2)
    net.addLink(s2, s3)

    info('*** Adding NAT gateway on s3 (this is the path to the cloud)\n')
    # addNAT also sets 192.168.50.254 as the default route of h1 and h2
    net.addNAT('nat0', connect=s3, ip='192.168.50.254/24')

    info('*** Starting network\n')
    net.start()

    info('*** DNS fix: hosts use a public DNS server to resolve web names\n')
    h1.cmd('echo "nameserver 8.8.8.8" > /etc/resolv.conf')

    info('*** Test: open "xterm h1" and use curl or lynx\n')
    CLI(net)

    info('*** Stopping network\n')
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    build_network()