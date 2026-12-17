#!/usr/bin/env python3
# Student ID: 25097244    Assigned UDP port: 5608

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

STUDENT_ID = '25097244'    # used as the WPA2 password on every node


def build_network():
    net = Mininet_wifi()

    info('*** Adding access points\n')
    # Channels 1 and 6 do not overlap in the 2.4 GHz band.
    # failMode standalone lets each AP forward frames without a controller.
    ap1 = net.addAccessPoint('ap1', ssid='UH-WiFi-AP1', mode='g', channel='1',
                             model='DI524', encrypt='wpa2', passwd=STUDENT_ID,
                             failMode='standalone', mac='00:00:00:00:a1:01',
                             position='20,50,0', range=30)
    ap2 = net.addAccessPoint('ap2', ssid='UH-WiFi-AP2', mode='g', channel='6',
                             model='DI524', encrypt='wpa2', passwd=STUDENT_ID,
                             failMode='standalone', mac='00:00:00:00:a2:01',
                             position='75,50,0', range=30)

    info('*** Adding stations on Class C network 192.168.10.0/24\n')
    # STA1 is mobile, so its start and end points are set with net.mobility()
    sta1 = net.addStation('sta1', mac='00:00:00:00:10:11',
                          ip='192.168.10.11/24', encrypt='wpa2',
                          passwd=STUDENT_ID, min_v=1, max_v=5)
    # The UDP station is fixed near AP2
    udp = net.addStation('udp', mac='00:00:00:00:10:22',
                         ip='192.168.10.22/24', encrypt='wpa2',
                         passwd=STUDENT_ID, position='85,40,0')

    info('*** Configuring WiFi nodes\n')
    net.configureWifiNodes()

    info('*** Wired link between the APs (linear topology)\n')
    net.addLink(ap1, ap2)

    info('*** Opening the graph window\n')
    net.plotGraph(max_x=110, max_y=100)

    info('*** Mobility: STA1 walks 45 m in 10 s (4.5 m/s)\n')
    net.startMobility(time=0, mob_rep=1, reverse=False)
    net.mobility(sta1, 'start', time=10, position='25,40,0')
    net.mobility(sta1, 'stop', time=20, position='70,40,0')
    net.stopMobility(time=21)

    info('*** Starting network\n')
    net.build()
    ap1.start([])
    ap2.start([])

    info('*** Wait about 25 s for STA1 to reach AP2, then run the tests\n')
    CLI(net)

    info('*** Stopping network\n')
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    build_network()