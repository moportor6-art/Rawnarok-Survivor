import struct, sys
def conv(b):
    assert b[:4]==b'\x1bLua' and b[4]==0x51
    fmt, endian, isz, szt, insz, numsz, integral = b[5], b[6], b[7], b[8], b[9], b[10], b[11]
    assert szt==4 and isz==4 and numsz==8, (isz,szt,numsz)
    p=[12]; out=bytearray(b[:12]); out[8]=8
    def rd(n): v=b[p[0]:p[0]+n]; p[0]+=n; return v
    def i(): v=struct.unpack('<I',rd(4))[0]; out.extend(struct.pack('<I',v)); return v
    def s():
        n=struct.unpack('<I',rd(4))[0]; out.extend(struct.pack('<Q',n))
        if n: out.extend(rd(n))
    def fn():
        s(); i(); i(); out.extend(rd(4))
        n=i(); out.extend(rd(4*n))
        n=i()
        for _ in range(n):
            t=rd(1)[0]; out.append(t)
            if t==1: out.extend(rd(1))
            elif t==3: out.extend(rd(8))
            elif t==4: s()
        n=i()
        for _ in range(n): fn()
        n=i(); out.extend(rd(4*n))      # lineinfo
        n=i()
        for _ in range(n): s(); i(); i()  # locvars
        n=i()
        for _ in range(n): s()           # upvalues
    fn(); return bytes(out)
