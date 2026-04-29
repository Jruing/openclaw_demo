#!/usr/bin/env python3
"""
IP 地址范围合并工具
将连续的 IP 地址范围合并为 CIDR 子网表示
"""

import ipaddress
from typing import List, Tuple


def ip_to_int(ip: str) -> int:
    """将 IP 地址转换为整数"""
    return int(ipaddress.IPv4Address(ip))


def int_to_ip(num: int) -> str:
    """将整数转换为 IP 地址"""
    return str(ipaddress.IPv4Address(num))


def range_to_cidrs(start_ip: str, end_ip: str) -> List[str]:
    """
    将一个 IP 范围转换为 CIDR 子网列表
    
    Args:
        start_ip: 起始 IP 地址
        end_ip: 结束 IP 地址
    
    Returns:
        CIDR 子网列表
    """
    start = ip_to_int(start_ip)
    end = ip_to_int(end_ip)
    
    cidrs = []
    
    while start <= end:
        # 计算从当前 IP 开始，能够容纳的最大块大小
        # 块大小必须是 2 的幂次，且不能超过剩余范围
        
        # 找到当前地址的最低位 1 的位置（对齐要求）
        if start == 0:
            max_mask = 32
        else:
            # 计算从 start 开始的最大对齐块
            max_mask = 0
            temp = start
            while temp % 2 == 0 and max_mask < 32:
                max_mask += 1
                temp //= 2
        
        # 计算剩余范围内能容纳的最大块
        remaining = end - start + 1
        
        # 找到不超过剩余范围的最大 2 的幂次
        max_block_size = 1
        block_bits = 0
        while max_block_size * 2 <= remaining and block_bits < max_mask:
            max_block_size *= 2
            block_bits += 1
        
        # 计算子网掩码
        mask = 32 - block_bits
        
        # 添加 CIDR
        cidrs.append(f"{int_to_ip(start)}/{mask}")
        
        # 移动到下一个块
        start += max_block_size
    
    return cidrs


def merge_ip_range(start_ip: str, end_ip: str) -> List[str]:
    """
    合并 IP 范围为 CIDR 子网（使用 ipaddress 标准库）
    
    Args:
        start_ip: 起始 IP 地址
        end_ip: 结束 IP 地址
    
    Returns:
        CIDR 子网列表
    """
    start = ipaddress.IPv4Address(start_ip)
    end = ipaddress.IPv4Address(end_ip)
    
    # 使用 ipaddress 内置方法
    networks = list(ipaddress.summarize_address_range(start, end))
    
    return [str(network) for network in networks]


def main():
    # 定义 IP 范围
    start_ip = "192.168.1.1"
    end_ip = "192.168.1.50"
    
    print(f"IP 范围: {start_ip} - {end_ip}")
    print(f"总 IP 数: {ip_to_int(end_ip) - ip_to_int(start_ip) + 1}")
    print("-" * 50)
    
    # 方法 1: 使用标准库
    print("\n【方法 1】使用 ipaddress 标准库:")
    cidrs = merge_ip_range(start_ip, end_ip)
    for cidr in cidrs:
        network = ipaddress.IPv4Network(cidr)
        print(f"  {cidr}  ->  {network.network_address} - {network.broadcast_address} ({network.num_addresses} 个 IP)")
    
    print(f"\n共 {len(cidrs)} 个子网")
    
    # 方法 2: 手动计算（展示原理）
    print("\n" + "=" * 50)
    print("\n【方法 2】手动计算 CIDR:")
    cidrs_manual = range_to_cidrs(start_ip, end_ip)
    for cidr in cidrs_manual:
        network = ipaddress.IPv4Network(cidr)
        print(f"  {cidr}  ->  {network.network_address} - {network.broadcast_address} ({network.num_addresses} 个 IP)")
    
    print(f"\n共 {len(cidrs_manual)} 个子网")
    
    # 验证两种方法结果一致
    print("\n" + "=" * 50)
    if cidrs == cidrs_manual:
        print("✓ 两种方法结果一致")
    else:
        print("✗ 结果不一致，请检查")


if __name__ == "__main__":
    main()
