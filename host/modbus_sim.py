import argparse,sys
def crc16(data):
 c=0xffff
 for b in data:
  c^=b
  for _ in range(8): c=(c>>1)^0xa001 if c&1 else c>>1
 return c
def response(req,registers=(123,456)):
 if len(req)!=8: raise ValueError("request must have 8 bytes")
 c=crc16(req[:-2])
 if req[-2:]!=bytes((c&255,c>>8)): raise ValueError("bad request CRC")
 unit,fn=req[:2];a=int.from_bytes(req[2:4],"big");n=int.from_bytes(req[4:6],"big")
 if fn!=3 or n<1 or n>10 or a+n>len(registers): payload=bytes((unit,fn|128,2))
 else: payload=bytes((unit,3,n*2))+b"".join(int(x).to_bytes(2,"big") for x in registers[a:a+n])
 c=crc16(payload);return payload+bytes((c&255,c>>8))
def main():
 p=argparse.ArgumentParser();p.add_argument("hex_request");a=p.parse_args()
 try: print(response(bytes.fromhex(a.hex_request)).hex(" "))
 except ValueError as e: print("error:",e,file=sys.stderr);return 2
 return 0
if __name__=="__main__":raise SystemExit(main())
