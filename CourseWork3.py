from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import info, setLogLevel
from mininet.net import Mininet
from mininet.node import OVSController
from mininet.topo import Topo


class CloudTopo(Topo):

  def build(self):
    # Add 3 switches
    s1 = self.addSwitch('s1')
    s2 = self.addSwitch('s2')
    s3 = self.addSwitch('s3')

    # Add 2 hosts
    h1 = self.addHost('h1')
    h2 = self.addHost('h2')

    # Connect switches in a linear chain: s1 -- s2 -- s3
    self.addLink(s1, s2)
    self.addLink(s2, s3)

    # Connect hosts to the outer switches
    self.addLink(h1, s3)
    self.addLink(h2, s1)


def run():
  topo = CloudTopo()
  net = Mininet(topo=topo, controller=OVSController, link=TCLink)

  # Add NAT 
  nat = net.addNAT(connect='s3')
  nat.configDefault()

  net.start()

  # Configure DNS inside h1 so it can resolve onrender.com
  h1 = net.get('h1')
  h1.cmd('echo "nameserver 8.8.8.8" > /etc/resolv.conf')

  info('*** Network ready. Opening CLI...\n')
  CLI(net)
  #net.stop()


if __name__ == '__main__':
  setLogLevel('info')
  run()