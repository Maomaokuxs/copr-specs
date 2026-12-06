#!/bin/bash
# FlClashCore 的 sing-tun 只把路由写进 2022 表，却漏了把流量送进该表的 ip rule，这里补上。
/usr/sbin/ip rule add priority 9001 from all lookup 2022 suppress_prefixlength 0 2>/dev/null || true
