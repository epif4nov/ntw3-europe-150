"""Build named cinematic overrides for NTW3 v9.4. No automatic installation."""
from pathlib import Path
import hashlib, re, struct, xml.etree.ElementTree as ET
from scan import d, idx, read
src = d / "NTW3/Standard/fx1.pack"
out = Path(__file__).resolve().parents[1] / "outputs/NTW3_Cinematic.pack"
xml, dust, cam = r"effects\landbattle.xml", r"effects\unit_dust_parameters.txt", r"cameras\battle_cameras.txt"
sha = lambda b: hashlib.sha256(b).hexdigest()
idx0 = idx(src)
old = {k: read(idx0[k]) for k in (xml,dust,cam)}
assert [sha(old[k]) for k in (xml,dust,cam)] == [
 "6fc67388b8cda1844759fd63d63896a1cd45f1ab7536f902cd38d590fdf1b2ca",
 "06adde0d0915bc61c2c3e4bbc3a9d93436ab09fb01a8721abb76a71b90b21362",
 "a44710f69061371758d6bfcb113ce3f05018e341671d1a974d6ae41e35d50e31"], "Base assets changed"
def one(data, before, after):
    assert data.count(before)==1, before
    return data.replace(before,after,1)
attr = b"SCRIPTED_EFFECT_PARTICLE_ATTRIBUTE_RANGES"
controls = [
 (b"musket_1",attr,b"life_range",b"variance(4.000000,2.000000)",b"variance(5.000000,2.000000)"),
 (b"musket_1",b"SCALE_INFO",b"secondary_target_scale_range_metres",b"vector(variance(2.500000,2.500000),variance(0.500000,0.200000))",b"vector(variance(2.800000,2.500000),variance(0.500000,0.200000))"),
 (b"musket_2",attr,b"life_range",b"variance(10.000000,2.000000)",b"variance(11.000000,2.000000)"),
 (b"landgun_med_3",attr,b"life_range",b"variance(1.000000,0.300000)",b"variance(1.200000,0.300000)")]
dust_edits = [(b"cavalry_running\t\t0.15",b"cavalry_running\t\t0.18"),(b"cavalry_charging\t0.30",b"cavalry_charging\t0.34")]
cam_edits = [(b"max_horizontal\t\t0//4",b"max_horizontal\t\t0.08//4"),(b"max_vertical\t\t0//4",b"max_vertical\t\t0.12//4"),(b"max_pitch\t\t\t0//1",b"max_pitch\t\t\t0.06//1")]
def apply(data,undo=False):
    data=data.copy()
    for name,tag,key,a,b in controls:
        if undo: a,b=b,a
        block=re.findall(rb"<SCRIPTED_EFFECT_INFO name='"+name+rb"'[^>]*>.*?</SCRIPTED_EFFECT_INFO>",data[xml],re.S)
        assert len(block)==1
        element=re.findall(b"<"+tag+rb"\b[^>]+>",block[0])
        assert len(element)==1
        def av(x): return b" "+key+b"='"+x+b"'"
        data[xml]=one(data[xml],block[0],one(block[0],element[0],one(element[0],av(a),av(b))))
    for k,edits in [(dust,dust_edits),(cam,cam_edits)]:
        for a,b in edits:
            data[k]=one(data[k],*( (b,a) if undo else (a,b) ))
    return data
new=apply(old)
assert apply(new,undo=True)==old
assert ET.fromstring(new[xml]).tag == "EFFECTS_MANAGER"
for name,tag,key,a,b in controls:
    nodes=[n for n in ET.fromstring(new[xml]).iter("SCRIPTED_EFFECT_INFO") if n.get("name")==name.decode()]
    v=list(nodes[0].iter(tag.decode()))
    assert len(nodes)==len(v)==1 and v[0].get(key.decode())==b.decode()
keys=sorted(new)
index=b"".join(struct.pack("<I",len(new[k]))+k.encode("ascii")+b"\0" for k in keys)
raw=struct.pack("<4s5I",b"PFH0",3,0,0,len(keys),len(index))+index+b"".join(new[k] for k in keys)
if out.exists(): assert out.read_bytes()==raw, "Refusing to overwrite an existing different file"
else:
    with out.open("xb") as f: f.write(raw)
assert {k:read(v) for k,v in idx(out).items()}==new
print("PFH0/3 VERIFIED; 3 entries; 9 explicitly reversible attribute edits.")
for k in keys:print(k,len(new[k]),sha(new[k]))
print(out,out.stat().st_size,sha(raw))
