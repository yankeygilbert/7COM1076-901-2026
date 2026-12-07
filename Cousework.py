#!/usr/bin/env python

import sys

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi
from mininet.node import Controller


def courseworkTopo():
    net = Mininet_wifi(controller=Controller)

    c0 = net.addController('c0')

    info("**** Creating nodes ****\n")
    #Access Points
    ap1 = net.addAccessPoint('ap1', ssid='LecRoom',passwd='25021954', encrypt='wpa2',mac='00:00:00:00:00:06',
                             failMode="standalone", mode='g', channel='1', position='30,50,0')
    ap2 = net.addAccessPoint('ap2', ssid='LecRoom', passwd='25021954', encrypt='wpa2',mac='00:00:00:00:00:07',
                             failMode='standalone',mode='g', channel='6', position='30,100,0')
    ap3 = net.addAccessPoint('ap3', ssid='LecRoom',passwd='25021954', encrypt='wpa2', mac='00:00:00:00:00:08',
                             failMode="standalone", mode='g', channel='11', position='30,150,0')
    ap4 = net.addAccessPoint('ap4', ssid='LecRoom',passwd='25021954', encrypt='wpa2', mac='00:00:00:00:00:09',
                             failMode="standalone", mode='g', channel='1', position='150,100,0')
    ap5 = net.addAccessPoint('ap5', ssid='LecRoom', passwd='25021954', encrypt='wpa2',mac='00:00:00:00:00:aa',
                             failMode="standalone",mode='g', channel='6', position='170,50,0' )

    #Stations
    sta1 = net.addStation('sta1', passwd='25021954', encrypt='wpa2', position='10,0,0',mac='00:00:00:00:00:01', ip='192.168.1.10/28')
    sta2 = net.addStation('sta2', passwd='25021954', encrypt='wpa2',position='10,5,0',mac='00:00:00:00:00:02',ip='192.168.1.7/28')
    sta3 = net.addStation('sta3',passwd='25021954', encrypt='wpa2' ,position='10,10,0',mac='00:00:00:00:00:03',ip='192.168.1.8/28')
    sta4 = net.addStation('sta4', passwd='25021954', encrypt='wpa2',position='10,15,0',mac='00:00:00:00:00:04',ip='192.168.1.9/28')
    sta5 = net.addStation('sta5', passwd='25021954', encrypt='wpa2',position='170,45,0',mac='00:00:00:00:00:05',ip='192.168.1.11/28')

    s1= net.addSwitch('s1')
    s2= net.addSwitch('s2')
    s3= net.addSwitch('s3')
    s4= net.addSwitch('s4')

    net.setPropagationModel(model="logDistance", exp=4.2)


    info("**** Configure Nodes *** \n")
    net.configureNodes()

 
    info("*** Connecting APs ***\n")
    net.addLink(ap1,s1)
    net.addLink(s1,ap2)
    net.addLink(ap2,s2)
    net.addLink(s2,ap3)
    net.addLink(ap3,s3)
    net.addLink(s3,ap4)
    net.addLink(ap4,s4)
    net.addLink(s4,ap5)



    info("*** starting network ***\n")

    net.plotGraph(max_x=200, max_y=200)


   #Mobility
    net.startMobility(time=0, mob_rep=1, reverse=False)

    net.mobility(sta1, 'start', time=10, position='10,0,0')
    net.mobility(sta1, 'stop',  time=20, position='30,40,0')
    

    net.mobility(sta2, 'start', time=30, position='10,5,0')
    net.mobility(sta2, 'stop',  time=60, position='30,90,0')


    net.mobility(sta3, 'start', time=25, position='10,10,0')
    net.mobility(sta3, 'stop',  time=60, position='30,140,0')


    net.mobility(sta4, 'start', time=30, position='10,15,0')
    net.mobility(sta4, 'stop',  time=60, position='150,90,0')
   

    net.mobility(sta5, 'start', time=30, position='170,45,0')
    net.mobility(sta5, 'stop',  time=60, position='10,0,0')

    net.stopMobility(time=65)


    net.build()
    c0.start()

    ap1.start([c0])
    ap2.start([c0])
    ap3.start([c0])
    ap4.start([c0])
    ap5.start([c0])
    
    s1.start([c0])
    s2.start([c0])
    s3.start([c0])
    s4.start([c0])
   
 
    info("*** Running CLI\n")
    CLI(net)

    info("*** Stopping network\n")
    net.stop()



if __name__ == '__main__':
    setLogLevel('info')
    courseworkTopo()


