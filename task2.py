#!/usr/bin/env python3
# 7COM2008 Task 2 - SDN campus network controlled by ONOS
# Student ID: 25097244    TCP server: Server 1, TCP client: H1, port 1152

from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel, info

ONOS_IP = '127.0.0.1'     # ONOS runs in Docker on this same VM
ONOS_PORT = 6653


def build_network():
    net = Mininet(controller=None, switch=OVSSwitch)

    info('*** Adding ONOS as the remote controller\n')
    net.addController('c0', controller=RemoteController,
                      ip=ONOS_IP, port=ONOS_PORT)

    info('*** Adding one switch per room\n')
    s1 = net.addSwitch('s1', dpid='0000000000000001', protocols='OpenFlow13')  # Room A
    s2 = net.addSwitch('s2', dpid='0000000000000002', protocols='OpenFlow13')  # Room B
    s3 = net.addSwitch('s3', dpid='0000000000000003', protocols='OpenFlow13')  # Room C
    s4 = net.addSwitch('s4', dpid='0000000000000004', protocols='OpenFlow13')  # Room D
    s5 = net.addSwitch('s5', dpid='0000000000000005', protocols='OpenFlow13')  # Room E
    s6 = net.addSwitch('s6', dpid='0000000000000006', protocols='OpenFlow13')  # Room F
    s7 = net.addSwitch('s7', dpid='0000000000000007', protocols='OpenFlow13')  # Server room

    info('*** Adding PCs and servers with fixed IP and MAC\n')
    h1 = net.addHost('h1', ip='172.16.1.1/16', mac='00:00:00:00:01:01')
    h2 = net.addHost('h2', ip='172.16.1.2/16', mac='00:00:00:00:01:02')
    h3 = net.addHost('h3', ip='172.16.1.3/16', mac='00:00:00:00:01:03')
    h4 = net.addHost('h4', ip='172.16.1.4/16', mac='00:00:00:00:01:04')
    h5 = net.addHost('h5', ip='172.16.1.5/16', mac='00:00:00:00:01:05')
    h6 = net.addHost('h6', ip='172.16.1.6/16', mac='00:00:00:00:01:06')
    server1 = net.addHost('server1', ip='172.16.2.1/16', mac='00:00:00:00:02:01')
    server2 = net.addHost('server2', ip='172.16.2.2/16', mac='00:00:00:00:02:02')

    info('*** Connecting each PC to its room switch\n')
    net.addLink(h1, s1)
    net.addLink(h2, s2)
    net.addLink(h3, s3)
    net.addLink(h4, s4)
    net.addLink(h5, s5)
    net.addLink(h6, s6)
    net.addLink(server1, s7)
    net.addLink(server2, s7)

    info('*** Building the ring: A-B-C-D-Server room-E-F-back to A\n')
    # The ring has a loop. ONOS learns the topology with LLDP and its
    # reactive forwarding app installs one loop free path per flow.
    net.addLink(s1, s2)
    net.addLink(s2, s3)
    net.addLink(s3, s4)
    net.addLink(s4, s7)
    net.addLink(s7, s5)
    net.addLink(s5, s6)
    net.addLink(s6, s1)

    info('*** Starting network\n')
    net.start()

    info('*** Run pingall first so ONOS can discover every host\n')
    CLI(net)

    info('*** Stopping network\n')
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    build_network()