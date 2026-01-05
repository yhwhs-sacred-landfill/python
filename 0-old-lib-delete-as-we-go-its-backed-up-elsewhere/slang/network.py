#!/usr/bin/env python3

__all__ = [
    'interfaces',
    'defaultgateway',
    'ipaddressinfo',
    'ipaddress',
    'broadcastaddress',
    'subnetmask',
    'defaultiface',
]

import netifaces

from slang.dicts import localdict

const_to_family = netifaces.address_families
family_to_const = {v:k for k,v in const_to_family.items()}

def interfaces():
    return netifaces.interfaces()

def defaultgateway():
    gateways = netifaces.gateways()
    default = gateways['default']
    if len(default) > 1:
        raise ValueError(f"Multiple default gateways. "
            f"Generalize slang.net.gateways function.")
    const, (addr, iface) = gateways['default'].popitem()
    family = const_to_family[const]
    return localdict("addr iface family")

def ipaddressinfo(family='AF_INET'):
    gateway = defaultgateway()
    ifaddresses = netifaces.ifaddresses(gateway['iface'])
    const = family_to_const[family]
    results = ifaddresses[const]
    assert len(results) == 1, results
    [result] = results
    return gateway | result

def ipaddress():
    return ipaddressinfo()['addr']

def broadcastaddress():
    return ipaddressinfo()['broadcast']

def subnetmask():
    return ipaddressinfo()['netmask']

def defaultiface():
    return defaultgateway()['iface']

