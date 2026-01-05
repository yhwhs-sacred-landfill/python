#!./python3

import socket
import struct

"""
    Raw sockets on Linux.

    Run this on the remote machine
    sudo tcpdump -XXvvnns0 host <shannon_ip> and port <tcp_dst>

    where shannon_ip comes from running ifconfig on shannon
    and tcp_dst is defined below.
"""

# some imports
import socket, sys, time


def checksum(msg):
    """
    Packet checksum
    """
    s = 0

    # loop taking 2 characters at a time
    for i in range(0, len(msg), 2):
        w = int(msg[i]) + (int(msg[i + 1]) << 8)
        s = s + w

    s = (s >> 16) + (s & 0xFFFF)
    s = s + (s >> 16)

    # complement and mask to 4 byte short
    s = ~s & 0xFFFF

    return s


def main():

    # create a raw socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_RAW)
    except socket.error as e:
        print(e)
        sys.exit(1)

    # tell kernel not to put in headers, since we are providing it,
    # when using IPPROTO_RAW this is not necessary.
    # s.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

    # now start constructing the packet
    packet = b""

    src_ip = "192.168.4.56"
    dst_ip = "192.168.4.38"  # or socket.gethostbyname('www.google.com')

    # ip header fields
    ip_ihl = 5
    ip_ver = 4
    ip_tos = 0
    ip_tot_len = 0  # kernel will fill the correct total length
    ip_id = 54321   # id of this packet
    ip_frag_off = 0
    ip_ttl = 255
    ip_proto = socket.IPPROTO_TCP
    ip_check = 0  # kernel will fill the correct checksum
    ip_saddr = socket.inet_aton(src_ip)  # spoof the src ip address if you want to
    ip_daddr = socket.inet_aton(dst_ip)

    ip_ihl_ver = (ip_ver << 4) + ip_ihl

    # the ! in the pack format string means network order
    ip_header = struct.pack(
        "!BBHHHBBH4s4s",
        ip_ihl_ver,
        ip_tos,
        ip_tot_len,
        ip_id,
        ip_frag_off,
        ip_ttl,
        ip_proto,
        ip_check,
        ip_saddr,
        ip_daddr,
    )

    # tcp header fields
    tcp_src = 1234  # src port
    tcp_dst = 666   # dst port
    tcp_seq = 454
    tcp_ack_seq = 0
    tcp_doff = 5  # 4 bit field, size of tcp header, 5 * 4 = 20 bytes

    # tcp flags
    tcp_fin = 0
    tcp_syn = 1
    tcp_rst = 0
    tcp_psh = 0
    tcp_ack = 0
    tcp_urg = 0
    tcp_window = socket.htons(5840)  # maximum allowed window size
    tcp_check = 0
    tcp_urg_ptr = 0

    tcp_offset_res = (tcp_doff << 4) + 0
    tcp_flags = (
        tcp_fin
        + (tcp_syn << 1)
        + (tcp_rst << 2)
        + (tcp_psh << 3)
        + (tcp_ack << 4)
        + (tcp_urg << 5)
    )

    # the ! in the pack format string means network order
    tcp_header = struct.pack(
        "!HHLLBBHHH",
        tcp_src,
        tcp_dst,
        tcp_seq,
        tcp_ack_seq,
        tcp_offset_res,
        tcp_flags,
        tcp_window,
        tcp_check,
        tcp_urg_ptr,
    )

    user_msg = "Hello, how are you"
    user_data = user_msg.encode()

    # pseudo header fields
    src_address = socket.inet_aton(src_ip)
    dst_address = socket.inet_aton(dst_ip)
    placeholder = 0
    protocol = socket.IPPROTO_TCP
    tcp_length = len(tcp_header) + len(user_data)

    psh = struct.pack("!4s4sBBH", src_address, dst_address, placeholder, protocol, tcp_length)
    psh = psh + tcp_header + user_data

    tcp_check = checksum(psh)
    # print tcp_checksum

    # make the tcp header again and fill the correct checksum - remember checksum is NOT in network byte order
    tcp_header = (
        struct.pack(
            "!HHLLBBH",
            tcp_src,
            tcp_dst,
            tcp_seq,
            tcp_ack_seq,
            tcp_offset_res,
            tcp_flags,
            tcp_window,
        )
        + struct.pack("H", tcp_check)
        + struct.pack("!H", tcp_urg_ptr)
    )

    # final full packet - syn packets dont have any data
    packet = ip_header + tcp_header + user_data

    # increase count to send more packets
    count = 3

    for i in range(count):
        print("sending packet...")
        # Send the packet finally - the port specified has no effect
        s.sendto(
            packet,
            (dst_ip, 0)
        )  # put this in a loop if you want to flood the target
        print("send")
        time.sleep(1)

    print("all packets send")


main()
