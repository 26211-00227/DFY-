from pathlib import Path
import hashlib
root = Path(__file__).resolve().parent
out = root / "build"
out.mkdir(exist_ok=True)
movie = b"".join((root / "video" / f"part{i:02d}").read_bytes() for i in range(7))
if hashlib.sha256(movie).hexdigest() != "1180486279ad88ad3e7c249a426e471a8e543d6c3c2283c89cb8a09f2023a95f":
    raise ValueError("视频分段不完整")
s=(root / "index.html").read_text(encoding="utf-8").replace("['星云','Nebula']","['星云','Nebula'],['广州塔','Canton Tower']").replace('i=7;i<11','i=7;i<12').replace('if(id===7){\n     let r=.279',"""if(id===11){
     let t=R(),q=floor(R()*24)*TAU/24;
     if(R()<.24)t=floor(t*48)/48;
     let u=.111*(1-t),w=.078*t;
     x=u*cos(q)+w*cos(q+2.72);z=u*sin(q)+w*sin(q+2.72);y=.55*t-.33;
     if(R()<.055){x*=.045;z*=.045;y=.22+t*.126}
     col=ramp([blue,ice,indigo,[1,.19,.51],pearl],t);b*=1.45
   }else if(id===7){
     let r=.279""").replace("if(id>=7){a+=","if(id===11){a+=t*.34;b=.08;rz=0}else if(id>=7){a+=").replace("id<=5?'0'+(id+1)","id===11?'GZ':id<=5?'0'+(id+1)").replace('<h3>经典形态</h3>','<h3>粒子形态</h3>').replace('<h2>互动与画质</h2>','<h2>互动与画质</h2><button class="wide" id="filmBtn">▷　观看 60 秒巡航</button>').replace('</body>',"""<dialog id="film" style="background:#061020;color:white;border:1px solid #526178;border-radius:15px;padding:10px;margin:auto;width:min(92vw,960px)"><form method="dialog" style="text-align:right"><button style="color:white;padding:10px">关闭 ×</button></form><video controls playsinline preload="none" style="width:100%;max-height:74vh" src="cruise.mp4"></video></dialog>
<script>
const filmBox=document.querySelector('#film'),clip=filmBox.querySelector('video');
let resumeScore;
document.querySelector('#filmBtn').onclick=()=>{stopGuest();resumeScore=[...document.querySelectorAll('audio')].find(a=>!a.paused);resumeScore?.pause();filmBox.showModal();clip.play().catch(()=>{})};
filmBox.onclose=()=>{clip.pause();resumeScore?.play().catch(()=>{})};
filmBox.onkeydown=e=>e.stopPropagation()
</script></body>""")
assert 'q+2.72' in s and s.count('filmBtn')==2
(out / "cruise.mp4").write_bytes(movie)
(out / "index.html").write_bytes(s.encode("utf-8"))
print(out / "index.html")
