from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController, OVSKernelSwitch, Node
from mininet.cli import CLI


class LinuxRouter(Node):
    """Enables IPv4 forwarding on the router node."""
    def config(self, **params):
        super().config(**params)
        self.cmd('sysctl -w net.ipv4.ip_forward=1')

    def terminate(self):
        self.cmd('sysctl -w net.ipv4.ip_forward=0')
        super().terminate()


class courseworkTopo(Topo):

    def build(self):
        # Hosts on 192.168.1.0/24 (all need defaultRoute='via 192.168.1.1' to reach other subnets)
        h1 = self.addHost('h1', ip='192.168.1.10/24', mac='00:00:00:00:00:01', defaultRoute='via 192.168.1.1')
        h2 = self.addHost('h2', ip='192.168.1.12/24', mac='00:00:00:00:00:02', defaultRoute='via 192.168.1.1')
        h3 = self.addHost('h3', ip='192.168.1.14/24', mac='00:00:00:00:00:03', defaultRoute='via 192.168.1.1')
        h4 = self.addHost('h4', ip='192.168.1.16/24', mac='00:00:00:00:00:04', defaultRoute='via 192.168.1.1')
        h5 = self.addHost('h5', ip='192.168.1.18/24', mac='00:00:00:00:00:05', defaultRoute='via 192.168.1.1')
        h6 = self.addHost('h6', ip='192.168.1.20/24', mac='00:00:00:00:00:06', defaultRoute='via 192.168.1.1')
        h7 = self.addHost('h7', ip='192.168.1.22/24', mac='00:00:00:00:00:07', defaultRoute='via 192.168.1.1')

        # Hosts on 20.0.0.0/8 and 40.0.0.0/8 
        h8 = self.addHost('h8', ip='20.0.0.2/8', mac='00:00:00:00:00:08', defaultRoute='via 20.0.0.1')
        h9 = self.addHost('h9', ip='40.0.0.2/8', mac='00:00:00:00:00:09', defaultRoute='via 40.0.0.1')

        # Router gateway node bridging all 3 subnets
        r1 = self.addNode('r1', cls=LinuxRouter, ip='192.168.1.1/24')

        # Switches (configured with OpenFlow13 so ONOS 3.0 registers all 8 automatically)
        s1 = self.addSwitch('s1', protocols='OpenFlow13')
        s2 = self.addSwitch('s2', protocols='OpenFlow13')
        s3 = self.addSwitch('s3', protocols='OpenFlow13')
        s4 = self.addSwitch('s4', protocols='OpenFlow13')
        s5 = self.addSwitch('s5', protocols='OpenFlow13')
        s6 = self.addSwitch('s6', protocols='OpenFlow13')
        s7 = self.addSwitch('s7', protocols='OpenFlow13')
        s8 = self.addSwitch('s8', protocols='OpenFlow13')

        # Host-to-switch link2
        self.addLink(h1, s1)
        self.addLink(h2, s2)
        self.addLink(h3, s3)
        self.addLink(h4, s4)
        self.addLink(h5, s5)
        self.addLink(h6, s6)
        self.addLink(h7, s7)
        self.addLink(h8, s8)
        self.addLink(h9, s8)

        # Router links (one interface per subnet)
        self.addLink(r1, s7, intfName1='r1-eth0', params1={'ip': '192.168.1.1/24'})
        self.addLink(r1, s8, intfName1='r1-eth1', params1={'ip': '20.0.0.1/8'})
        self.addLink(r1, s8, intfName1='r1-eth2', params1={'ip': '40.0.0.1/8'})

        # Ring Topology switch chain
        self.addLink(s1, s2)
        self.addLink(s2, s3)
        self.addLink(s3, s4)
        self.addLink(s4, s5)
        self.addLink(s5, s6)
        self.addLink(s6, s7)
        self.addLink(s7, s8)
        self.addLink(s8, s1)


topos = {'mytopo': courseworkTopo}

if __name__ == '__main__':
    topo = courseworkTopo()
    net = Mininet(
        topo=topo,
        controller=lambda name: RemoteController(name, ip='0.0.0.0', port=6653),
        switch=OVSKernelSwitch
    )
    net.start()
    CLI(net)
   