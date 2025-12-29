#-*-coding:utf-8-*-
import time
import os
from mitmproxy import ctx
from mitmproxy import flow
import re

#过滤白名单，过滤掉模拟器自己产生的流量以及对分析无用的请求
white_list=[line.strip() for line in open('request_white_domain.txt','r',encoding='utf-8').readlines()]
try:
    os.mkdir('./urls')
except:
    pass
timestamp = time.time()
timestruct = time.localtime(timestamp)
time_string = time.strftime('%Y-%m-%d', timestruct)
url_file=f'./urls/urls_{time_string}.txt'


def request(flow):
    try:
        request = flow.request
        raw_url = request.pretty_url
        sever_host=request.host
        server_ip=flow.server_conn.ip_address[0]
        if not any([True for white in white_list if white in raw_url]):
            #如果传入的就是一个ip，直接滤过
            if re.match(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$",sever_host) or re.match(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$",sever_host.split(':')[0]):
                pass
            else:
                data=[raw_url,sever_host,server_ip]
                print((data))
                save_url(data)
    except TypeError:
        ctx.log.warn("服务器IP解析出错，请尝试更换端口！")


def save_url(*data):
    with open(url_file,'a',encoding='utf-8')as f:
        f.write('\t'.join(*data)+'\n')
