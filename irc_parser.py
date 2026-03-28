#!/usr/bin/env python3
"""IRC protocol message parser and builder."""
import re
def parse(line):
    line=line.strip()
    prefix=None;tags=None
    if line.startswith("@"):
        tag_str,line=line[1:].split(" ",1)
        tags={k:v for k,v in (t.split("=",1) if "=" in t else (t,"") for t in tag_str.split(";"))}
    if line.startswith(":"):
        prefix,line=line[1:].split(" ",1)
    parts=line.split(" :",1)
    args=parts[0].split()
    command=args.pop(0)
    if len(parts)>1: args.append(parts[1])
    nick=user=host=None
    if prefix:
        m=re.match(r"([^!]+)!([^@]+)@(.+)",prefix)
        if m: nick,user,host=m.groups()
        else: nick=prefix
    return {"tags":tags,"prefix":prefix,"nick":nick,"user":user,"host":host,"command":command,"params":args}
def build(command,*params,prefix=None):
    msg=""
    if prefix: msg+=f":{prefix} "
    msg+=command
    for i,p in enumerate(params):
        if i==len(params)-1 and (" " in p or p.startswith(":")): msg+=f" :{p}"
        else: msg+=f" {p}"
    return msg
if __name__=="__main__":
    tests=[":nick!user@host PRIVMSG #channel :Hello World",
        "PING :server.example.com",
        ":server 001 nick :Welcome to IRC",
        "@time=2026-03-28T12:00:00Z :nick!u@h PRIVMSG #ch :tagged message"]
    for t in tests:
        p=parse(t);print(f"{t[:50]:50s} => cmd={p['command']} nick={p['nick']} params={p['params']}")
    msg=build("PRIVMSG","#test","Hello from Python!")
    assert parse(msg)["params"]==["#test","Hello from Python!"]
    print("IRC parser OK")
