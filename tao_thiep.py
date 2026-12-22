#!/usr/bin/env python3
"""Chạy: python tao_thiep.py -> tạo index.html (đặt cùng thư mục với nhac.m4a)."""
import json
from pathlib import Path

TEN = "My Daydream"
KY_TEN = "Your Love"
MAT_KHAU = "2412"
LOI_CHUC = ['Sắp đến ngày lễ Giáng Sinh, trời đã bắt đầu lạnh rồi, Em nhớ mặc áo ấm vào nhé ♡', 'Anh gửi tới Em một vài lời chúc nho nhỏ. Chúc Em có một Giáng Sinh an lành, ấm áp, ngập tràn yêu thương cùng những điều hạnh phúc nhất. Mong Em sẽ luôn nở nụ cười xinh trên môi, và mong rằng những điều tốt đẹp sẽ đến bên Em.']

HTML = r"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Merry Christmas</title>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Quicksand:wght@600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%;overflow:hidden;background:#111c45;color:#fff;font:600 15px/1.55 Quicksand,system-ui,sans-serif}
canvas{position:fixed;inset:0;width:100%;height:100%}
.over{position:fixed;inset:0;display:flex;overflow:auto;padding:calc(16px + env(safe-area-inset-top)) 16px calc(16px + env(safe-area-inset-bottom))}
#lock{flex-direction:column;align-items:center;text-align:center}
#lock>:first-child{margin-top:auto}#lock>:last-child{margin-bottom:auto}
h1{font:700 40px/1.3 "Dancing Script",cursive;color:#ffe29a}
#dots{font-size:30px;letter-spacing:12px;margin:8px 0 12px;color:#ffc6d9}
#pad{display:grid;grid-template-columns:repeat(3,72px);gap:12px}
button{font:700 20px Quicksand,system-ui,sans-serif;height:60px;border:1px solid #ffffff33;border-radius:20px;background:#ffffff18;color:#fff}
button:active{background:#ff8fb1}
#card,#again{display:none}
#paper{position:relative;margin:auto;width:100%;max-width:380px;background:#fff1ee;color:#6a2942;padding:40px 20px 20px 40px;border-radius:6px;box-shadow:8px 9px 0 #f3d98b,0 16px 40px #000a;transform:rotate(-1deg);text-align:center}
#paper::before{content:"";position:absolute;left:12px;top:44px;bottom:12px;width:12px;background:radial-gradient(circle,#2a1020 5px,transparent 6px) 0 0/12px 27px}
#paper::after{content:"🎀";position:absolute;right:-10px;top:-32px;font-size:40px}
#paper p{white-space:pre-line}
h2{font:700 34px "Dancing Script",cursive;color:#d6336c}
#paper p{margin-top:10px}
#paper p.chuc{font-size:18px;font-weight:700;color:#d6336c}
#paper p.ky{font:700 30px "Dancing Script",cursive;text-align:right;color:#1f6b45}
#paper button{margin-top:14px;height:42px;padding:0 18px;font-size:14px;background:#d6336c}
#again{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom));height:44px;padding:0 20px;font-size:15px;background:#d6336c;white-space:nowrap}
#view{position:fixed;inset:0;display:none;background:#2a1c22}
#view video{width:100%;height:100%;object-fit:cover}
#mc{position:absolute;left:0;right:0;top:calc(9% + env(safe-area-inset-top));text-align:center;white-space:nowrap;font:700 36px "Dancing Script",cursive;color:#fff3c4}
#mc span{display:inline-block;white-space:pre;animation:nhay 2.4s ease-in-out infinite}
@keyframes nhay{0%,100%{transform:translateY(0);text-shadow:0 0 6px #ffb020,0 1px 4px #000a}50%{transform:translateY(-7px);text-shadow:0 0 18px #ffd36b,0 0 34px #ff8a3d}}
#wipe{position:fixed;inset:0;z-index:5;pointer-events:none;background:radial-gradient(circle,#fff,#cfe0ff 40%,#111c45);clip-path:circle(0);display:flex;align-items:center;justify-content:center;font-size:64px}
</style></head><body>
<audio id="nhac" src="nhac.m4a" loop preload="auto"></audio>
<canvas id="c"></canvas>
<section id="lock" class="over">
 <h1 id="chao"></h1>
 <p id="msg">Em Nhập Mật Khẩu Để Mở Quà Nhé 🎁</p>
 <div id="dots">♡♡♡♡</div><div id="pad"></div>
</section>
<div id="view"><video src="noel.mp4" muted loop playsinline preload="auto"></video><div id="mc"></div></div>
<div id="wipe">❄️🎄❄️</div>
<section id="card" class="over"><div id="paper">
 <h2>Merry Christmas 🥰</h2> <button id="hide">Ngắm Cảnh Noel 🎄</button>
</div></section>
<button id="again">Đọc Lại Thiệp 💌</button>
<script>
// ===== SỬA Ở ĐÂY =====
const TEN=__TEN__;      // tên người nhận (nên dưới 15 ký tự)
const KY_TEN=__KY__;    // chữ ký
const PASS=__PASS__;    // mật khẩu: đúng 4 chữ số
const LOI_CHUC=__TEXT__;
// =====================
const TEXT=[...LOI_CHUC,'Giáng Sinh Vui Vẻ Nhé,\n'+TEN+'!',KY_TEN];
document.querySelector('#chao').textContent='Gửi Em, '+TEN;
const $=s=>document.querySelector(s),c=$('#c'),g=c.getContext('2d');
let W,H,start=0,code='',timer,hearts=[];
function size(){const d=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;g.setTransform(d,0,0,d,0,0)}
addEventListener('resize',size);size();
[1,2,3,4,5,6,7,8,9,'',0,'⌫'].forEach(k=>{const b=document.createElement(k===''?'span':'button');b.textContent=k;if(k!=='')b.onclick=()=>press(''+k);$('#pad').append(b)});
function dots(){$('#dots').textContent='♥'.repeat(code.length)+'♡'.repeat(4-code.length)}
function press(k){
 if(start)return;
 code=k==='⌫'?code.slice(0,-1):(code+k).slice(0,4);dots();
 if(code.length<4)return;
 if(code===PASS){start=performance.now();$('#nhac').play().catch(()=>{});$('#lock').style.display='none';setTimeout(card,12000)}
 else{$('#msg').textContent='Chưa Đúng Rồi, Em Thử Lại Nhé 🥺';code='';setTimeout(dots,400)}
}
function card(){
 $('#card').style.display='flex';$('#again').style.display='none';
 document.querySelectorAll('#paper p').forEach(p=>p.remove());
 const ps=TEXT.map((_,i)=>{const p=document.createElement('p');if(i===TEXT.length-2)p.className='chuc';if(i===TEXT.length-1)p.className='ky';$('#hide').before(p);return p});
 clearInterval(timer);
 ps.forEach((p,i)=>{p.style.minHeight='';p.textContent=TEXT[i];p.style.minHeight=p.offsetHeight+'px';p.textContent=''});
 let l=0,i=0;timer=setInterval(()=>{if(l>=TEXT.length)return clearInterval(timer);ps[l].textContent=TEXT[l].slice(0,++i);if(i>=TEXT[l].length){l++;i=0}},40);
}
const vid=$('#view video');
[...'Merry Christmas\n~'+TEN+'~'].forEach((ch,i)=>{if(ch==='\n'){$('#mc').append(document.createElement('br'));return}const e=document.createElement('span');e.textContent=ch;e.style.animationDelay=i*.1+'s';$('#mc').append(e)});
let busy=false;
function wipe(swap){
 if(busy)return;busy=true;const w=$('#wipe');
 const a=w.animate([{clipPath:'circle(0%)'},{clipPath:'circle(100%)'}],{duration:650,easing:'ease-in',fill:'forwards'});
 a.onfinish=()=>{swap();const b=w.animate([{clipPath:'circle(100%)',opacity:1},{clipPath:'circle(100%)',opacity:0}],{duration:800,delay:150,fill:'forwards'});
  b.onfinish=()=>{a.cancel();b.cancel();busy=false}};
}
$('#hide').onclick=()=>{vid.currentTime=0;vid.play().catch(()=>{});wipe(()=>{$('#card').style.display='none';$('#view').style.display='block';$('#again').style.display='block'})};
$('#again').onclick=()=>wipe(()=>{$('#view').style.display='none';$('#again').style.display='none';vid.pause();setTimeout(card,2800)});
c.onclick=e=>{for(let i=0;i<8;i++)hearts.push({x:e.clientX,y:e.clientY,vx:Math.random()*80-40,vy:-40-Math.random()*90,a:1})};

const R=Math.random,snow=Array.from({length:100},()=>({x:R(),y:R(),r:R()*2.2+.8,v:R()*.05+.025}));
const box=(x,y,w,h,col)=>{g.fillStyle=col;g.fillRect(x,y,w,h)};
const dot=(x,y,r,col)=>{g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
const em=(s,x,y,z)=>{g.font=z+'px sans-serif';g.textAlign='center';g.fillStyle='#fff';g.fillText(s,x,y)};
function tri(x,y,w,h,col){g.fillStyle=col;g.beginPath();g.moveTo(x-w,y);g.lineTo(x,y-h);g.lineTo(x+w,y);g.fill()}
let t=0,last=0;
function show(at,fn){const a=Math.min(1,Math.max(0,t-at));if(!a)return;g.save();g.globalAlpha=a;g.translate(0,(1-a)*24);fn();g.restore()}
function scene(){
 // khung ảo dọc 390 x 760
 show(0,()=>{box(-200,470,790,500,'#5a2a35');for(let y=495;y<900;y+=28)box(-200,y,790,2,'#44202a')});
 show(.5,()=>{em('🌙',325,95,54);for(let i=0;i<18;i++){g.globalAlpha=.5+.5*Math.sin(t*2+i);dot((i*97)%390,20+(i*53)%170,1.8,'#ffe9a8')}});
 show(1.5,()=>{box(28,195,112,135,'#a83245');box(38,205,92,115,'#1d2f6b');box(81,205,6,115,'#a83245');box(38,258,92,6,'#a83245');em('⛄',62,315,34)});
 show(2.5,()=>{box(130,340,140,130,'#8a3b2e');for(let y=345;y<465;y+=18)box(130,y,140,2,'#6b2a22');box(160,380,80,90,'#1b0b0b');
  em('🔥',200,455,48+Math.sin(t*9)*4);box(118,325,164,18,'#f0c56a');em('🕯️',138,323,30);em('🕯️',262,323,30);
  ['🧦','🧦','🧦'].forEach((s,i)=>em(s,148+i*52,368,26))});
 show(3.8,()=>{const x=310;box(x-9,455,18,35,'#6b3f24');[[460,70,85],[415,58,78],[370,45,70]].forEach(([y,w,h])=>tri(x,y,w,h,'#23804f'));
  for(let i=0;i<14;i++){const y=448-i*10;dot(x+Math.sin(i*2.4)*(y-300)*.33,y,3.5+Math.sin(t*4+i),['#ff5d7a','#ffd36b','#7cc8ff'][i%3])}em('⭐',x,305,34)});
 show(5,()=>{em('🎁',262,500,40);em('🎁',355,505,48);em('🎁',312,515,34)});
 show(6,()=>{g.fillStyle='#b3243b';g.beginPath();g.ellipse(150,565,115,34,0,0,7);g.fill();em('🧸',95,570,56);em('🐱',172,575,52);em('🎅',172,538,26);em('💤',212,532,20+Math.sin(t*2)*3)});
 show(7,()=>{em('🐧',330,590,44+Math.sin(t*3)*2);em('🍪',262,610,30);em('🥛',292,610,30)});
 show(8,()=>{g.font='700 48px "Dancing Script",cursive';g.textAlign='center';g.shadowColor='#ffb020';g.shadowBlur=18;g.fillStyle='#ffd36b';g.fillText('Merry Christmas',195,150);g.fillText(TEN+' ♡',195,660)});
}
function draw(now){
 const dt=Math.min(.05,(now-last)/1000);last=now;t=start?(now-start)/1000:0;
 g.clearRect(0,0,W,H);
 if(start){const s=Math.min(W/390,H/760);g.save();g.translate((W-390*s)/2,(H-760*s)/2);g.scale(s,s);scene();g.restore();
  const x=W+80-((t*70)%(W+400));em('🦌🦌🛷🎅',x,H*.07+Math.sin(t*3)*8,26)}
 snow.forEach(f=>dot(f.x*W+Math.sin(now/900+f.y*20)*14,((f.y+now/1000*f.v)%1)*H,f.r,'#ffffffcc'));
 hearts=hearts.filter(h=>h.a>0);hearts.forEach(h=>{h.x+=h.vx*dt;h.y+=h.vy*dt;h.a-=dt*.7;g.globalAlpha=Math.max(h.a,0);em('💖',h.x,h.y,22);g.globalAlpha=1});
 requestAnimationFrame(draw);
}
requestAnimationFrame(draw);
</script></body></html>
"""

j = lambda v: json.dumps(v, ensure_ascii=False)
html = (HTML.replace("__TEN__", j(TEN)).replace("__KY__", j(KY_TEN))
        .replace("__PASS__", j(MAT_KHAU)).replace("__TEXT__", j(LOI_CHUC)))
Path(__file__).with_name("index.html").write_text(html, encoding="utf-8")
print("Đã tạo index.html")
