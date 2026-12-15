# -*- coding: utf-8 -*-
"""作品集生成器：一页数据生成 index.html + s1..s9.html + style.css + script.js。
改内容改这里，改完跑  py -3 gen.py 。不要手改 site\ 里的文件。"""
import os, re

VER = "782"   # 改样式或脚本就 +1；HTML 里的 ?v= 和区域图都跟着它走

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')

CSS = r'''

 

@font-face{font-family:"InterSub";src:url(assets/fonts/inter-latin.woff) format("woff");
  font-weight:100 900;font-style:normal;font-display:swap}
@font-face{font-family:"JBMonoSub";src:url(assets/fonts/jbmono-latin.woff) format("woff");
  font-weight:100 800;font-style:normal;font-display:swap}
/* ============================================================
   悬停参数（想自己调就改这里，单位都是秒 / 倍率）
   --hx-sweep      扫光走完一次要多久（原来是 1.15s，调慢 20% = 1.38s）
   --hx-sweep-ease 扫光的缓动
   --hx-enter      鼠标进入时，描边/图片/标题变化的时长
   --hx-leave      鼠标离开后，慢慢变暗的时长
   ============================================================ */
:root{
  --hx-sweep:1.38s;
  --hx-sweep-ease:cubic-bezier(.22,.61,.36,1);
  --hx-enter:.42s;
  --hx-leave:1.15s;
}
:root{
   
  --bg:#070709; --bg1:#0C0C10; --bg2:#131318;
  --ink:#FAFAFC; --ink2:#A2A2AC; --ink3:#8A8A94;
  --line-1:rgba(255,255,255,.08); --line-2:rgba(255,255,255,.14); --line-3:rgba(255,255,255,.32);
  --line:var(--line-2);
  --glass:rgba(255,255,255,.06); --edge:rgba(255,255,255,.14); --rim:rgba(255,255,255,.32);
  --lift:0 40px 90px rgba(0,0,0,.55);
  --acc:#8FB4FF; --acc-1:rgba(143,180,255,.14); --acc-2:rgba(143,180,255,.45);
  --glow:0 0 80px rgba(143,180,255,.18);
  --r-sm:4px; --r-md:10px; --r-lg:18px;
  --pad:clamp(20px,4.4vw,72px); --max:1560px; --nav:56px;
  --sans:"InterSub",Inter,"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif;
   
  --mono:var(--sans);
  --code:"JBMonoSub","JetBrains Mono","SF Mono",Consolas,ui-monospace,monospace;
  --ease:cubic-bezier(.22,1,.36,1);

  /* v680 字号阶梯：7 级，相邻约 1.4–1.5 倍；1920×1080 时 = 12 / 17 / 20 / 30 / 46 / 64 / 168 */
  --t-label:12px; --t-body:17px; --t-lede:clamp(18px,1.04vw,20px);
  --t-h3:clamp(20px,1.56vw,30px); --t-h2:clamp(26px,2.4vw,46px);
  --t-h1:clamp(34px,3.33vw,64px); --t-display:clamp(56px,8.75vw,172px);
}
*{box-sizing:border-box}
html{background:var(--bg);-webkit-text-size-adjust:100%;scroll-behavior:smooth;
  scroll-padding-top:calc(var(--nav) + 10px);scrollbar-color:#2C2C31 #070709;scrollbar-width:thin}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:var(--t-body);line-height:1.7;
  font-optical-sizing:auto;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
a{color:inherit}
::selection{background:#8FB4FF;color:#070709}
:focus-visible{outline:1px solid var(--acc);outline-offset:3px;border-radius:2px}
::-webkit-scrollbar{width:11px;height:11px}
::-webkit-scrollbar-track{background:#070709}
::-webkit-scrollbar-thumb{background:#2A2A31;border-radius:6px;border:3px solid #070709}
::-webkit-scrollbar-thumb:hover{background:#3C3C45}
.wrap{width:100%;max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
section{position:relative}
 
html.snap{scroll-snap-type:none}


nav{position:fixed;top:0;left:0;right:0;height:var(--nav);z-index:60;display:flex;align-items:center;
  background:rgba(7,7,9,.34);backdrop-filter:saturate(170%) blur(20px);-webkit-backdrop-filter:saturate(170%) blur(20px);
  border-bottom:1px solid rgba(255,255,255,.07)}
 
nav::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;pointer-events:none;
  background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.22) 18%,rgba(255,255,255,.12) 52%,rgba(255,255,255,0))}
nav .wrap{display:flex;justify-content:space-between;align-items:center}
nav .me{text-decoration:none;font-size:16px;font-weight:600;letter-spacing:-.012em}
nav ul{display:flex;gap:clamp(14px,1.9vw,30px);list-style:none;margin:0;padding:0}
nav a.lk{position:relative;text-decoration:none;color:var(--ink2);font-size:14px;white-space:nowrap;letter-spacing:.01em;transition:color .3s}
nav a.lk::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:1px;background:var(--acc);
  transform:scaleX(0);transform-origin:left;transition:transform .4s var(--ease)}
nav a.lk.sec{color:var(--ink);font-weight:500;font-size:14.5px}
nav a.lk.sec::before{content:"";position:absolute;left:-11px;top:50%;width:4px;height:4px;
  margin-top:-2px;border-radius:50%;background:var(--acc);opacity:.8;transition:opacity .3s}
nav a.lk.sec:hover::before{opacity:1}
html.onlight nav a.lk.sec{color:#12100E}
html.onlight nav a.lk.sec::before{background:#2F57D0}
@media (max-width:900px){nav a.lk.sec{font-size:12.5px}nav a.lk.sec::before{display:none}}
nav a.lk:hover{color:var(--ink)}
nav a.lk:hover::after{transform:scaleX(1)}
nav, nav a.lk, nav .me{transition:background .35s,color .35s,border-color .35s}
nav ul{transition:opacity .3s}
html.onlight nav{background:rgba(244,242,236,.74);border-bottom-color:rgba(0,0,0,.07);
  backdrop-filter:saturate(160%) blur(20px);-webkit-backdrop-filter:saturate(160%) blur(20px)}
html.onlight nav::before{background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.7) 18%,rgba(255,255,255,0))}
html.onlight nav a.lk::after{background:#2F57D0}
html.onlight nav .me{color:#12100E}
html.onlight nav a.lk{color:#54514B}
html.onlight nav a.lk:hover{color:#12100E}

 
.hero{position:relative;height:100svh;min-height:560px;overflow:hidden;display:flex;align-items:center;background:#000}
.hero video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;
  filter:saturate(.92) contrast(1.06) brightness(.78)}
.hero::before{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
  background:
    radial-gradient(60% 55% at 8% 0%, rgba(143,180,255,.10), transparent 62%),
    radial-gradient(90% 90% at 78% 100%, rgba(0,0,0,.72), transparent 58%)}
.hero::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;background:
  linear-gradient(180deg, rgba(7,7,9,.72) 0%, transparent 28%, transparent 58%, rgba(7,7,9,.94) 100%),
  linear-gradient(90deg, rgba(7,7,9,.86) 0%, rgba(7,7,9,.5) 38%, rgba(7,7,9,.12) 66%, rgba(7,7,9,.3) 100%)}
.hero .inner{position:relative;z-index:2;text-align:left;width:100%;max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.hero .grain{position:absolute;inset:0;z-index:3;pointer-events:none;opacity:.07;
  background-image:url(assets/noise.png);background-size:160px 160px;background-repeat:repeat;mix-blend-mode:overlay}
.kicker{font-size:12px;letter-spacing:.14em;color:var(--acc);opacity:.95;font-weight:500;margin:0 0 24px}
h1.name{font-size:var(--t-display);line-height:.92;letter-spacing:-.05em;margin:0;font-weight:700}
.hero p.sub{margin:clamp(22px,3.6vh,44px) 0 0;max-width:24em;font-size:var(--t-h3);line-height:1.55;color:#ECECEF;font-weight:400;letter-spacing:-.01em;text-wrap:pretty;word-break:keep-all}
.hcontact{margin-top:clamp(32px,5.4vh,60px);display:flex;flex-wrap:wrap;gap:18px 52px}
.hcontact span{font-size:clamp(15.5px,.9vw,17px);color:#E4E4E9;letter-spacing:.01em}
.hcontact i{display:block;font-style:normal;font-size:11.5px;letter-spacing:.08em;color:rgba(255,255,255,.55);margin-bottom:7px}
.scroll{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);z-index:2;
  font-size:11.5px;letter-spacing:.18em;color:rgba(255,255,255,.5)}
.scroll::after{content:"";display:block;width:1px;height:34px;margin:10px auto 0;background:linear-gradient(180deg,rgba(255,255,255,.45),transparent)}

 
.panel{display:flex;align-items:center;padding:calc(var(--nav) + clamp(38px,6vh,80px)) 0 clamp(46px,8vh,90px)}
#intro{padding:0;display:block;background:transparent;overflow:hidden}
#intro .sheet{position:relative;background:rgba(244,242,236,var(--pap,1));color:#12100E;min-height:100svh;
  --ink:#12100E; --ink2:#54514B; --ink3:#6E6A62;
  --line-1:rgba(0,0,0,.08); --line-2:rgba(0,0,0,.16);
  --acc:#2F57D0;
  padding:calc(var(--nav) + clamp(28px,4.4vh,62px)) 0 clamp(34px,5vh,58px);
  clip-path:inset(0 var(--cx,0px) var(--cy,0px) var(--cx,0px) round var(--r,0px));
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 var(--tm,0px));
  mask-image:linear-gradient(180deg,transparent 0,#000 var(--tm,0px))}
#intro .wrap{position:relative;z-index:2}
#intro .sun{position:absolute;left:0;top:0;width:300px;height:300px;pointer-events:none;z-index:1;
  transform:translate(var(--sxp,1690px),var(--syp,-80px));
  opacity:var(--s,0);will-change:transform,opacity}
#intro .sun i{position:absolute;display:block}
#intro .core{inset:0;width:100%;height:100%;border-radius:50%;
   
  background:
    radial-gradient(ellipse 74% 58% at 54% 44%,rgba(255,255,252,1) 0%,rgba(255,252,238,1) 11%,rgba(255,244,216,.92) 25%,rgba(255,228,182,.5) 45%,rgba(255,212,152,.16) 66%,rgba(255,200,132,0) 100%),
    radial-gradient(ellipse 58% 50% at 38% 62%,rgba(255,242,210,.3) 0%,rgba(255,220,168,.09) 48%,rgba(255,200,130,0) 100%);
  filter:blur(11px)}
 
 
#intro .lightimg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:1;
  opacity:var(--s,0);will-change:transform,opacity;
  transform-origin:95.5% 8.5%;
  transform:translate(var(--bdx,0px),var(--bdy,0px)) rotate(var(--tilt,0deg))}
#intro .fade{position:absolute;left:0;right:0;pointer-events:none;z-index:3;
  top:calc(100% - var(--cy,0px) - var(--fh,0px));height:var(--fh,0px);opacity:var(--fbo,0);
  background:linear-gradient(180deg,rgba(5,5,6,0) 0,rgba(5,5,6,.97) 100%)}
#intro .sheet .wrap{opacity:var(--c,1)}
 
#intro .sheet::after{content:"";position:absolute;inset:0;z-index:4;pointer-events:none;
  background-image:url(assets/noise.png);background-size:160px 160px;background-repeat:repeat;
  opacity:.05;mix-blend-mode:multiply}
#intro .tab{position:absolute;top:0;left:0;right:0;height:66px;display:grid;place-items:center;
  font-size:12px;letter-spacing:.2em;opacity:var(--t,0);pointer-events:none;text-indent:.2em;color:#6E6A62}
#intro h2.big{font-size:var(--t-h1);margin-bottom:clamp(18px,2.8vh,32px)}
#intro .lede{font-size:var(--t-lede);line-height:1.78;text-wrap:pretty;word-break:keep-all}
#intro .stops{margin-top:clamp(16px,2.4vh,28px)}
#intro .stop{padding:clamp(13px,2.1vh,23px) 0}
#intro .stop h3{font-size:var(--t-h3);margin-bottom:7px}
#intro .stop p{line-height:1.72;word-break:keep-all}
h2.big{font-size:var(--t-h1);line-height:1.02;letter-spacing:-.042em;margin:0 0 clamp(22px,3.4vh,42px);font-weight:700}
.lede{color:var(--ink2);font-size:var(--t-lede);line-height:1.78;max-width:32em;margin:0}
.stops{border-top:1px solid var(--line-2);margin-top:clamp(22px,3.2vh,48px)}
.stop{display:grid;grid-template-columns:200px 1fr;gap:clamp(20px,4vw,64px);padding:clamp(16px,2.6vh,32px) 0;border-bottom:1px solid var(--line-2)}
.stop .yr{font-family:var(--mono);font-size:12.5px;font-variant-numeric:tabular-nums;color:var(--ink3);letter-spacing:.06em;padding-top:.4em}
.stop h3{font-size:var(--t-h3);margin:0 0 9px;letter-spacing:-.025em;font-weight:500}
.stop p{margin:0;color:var(--ink2);font-size:var(--t-lede);line-height:1.75;max-width:34em}
.stop em{font-style:normal;color:var(--ink);font-weight:700}

 
.works>.wrap{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}
.works{min-height:100svh;background:transparent;display:flex;flex-direction:column;justify-content:center;
  padding:calc(var(--nav) + clamp(10px,1.8vh,22px)) 0 clamp(14px,3vh,34px)}
.headrow{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding-bottom:clamp(10px,1.8vh,20px)}
.headrow h2{font-size:var(--t-h2);letter-spacing:-.04em;margin:0;font-weight:700;line-height:1}
.headrow span{font-size:12px;font-variant-numeric:tabular-nums;letter-spacing:.1em;color:var(--ink3)}
.band{position:relative;display:block;flex:1;min-height:0;overflow:hidden;text-decoration:none;color:inherit;
  border-radius:var(--r-md);background:var(--bg2);border:1px solid var(--line-1);
  margin-top:clamp(8px,1.5vh,18px);transition:border-color .5s var(--ease)}
.band .shot{position:absolute;top:0;right:0;bottom:0;left:auto;width:62%;z-index:0;-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,#000 30%);mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,#000 30%)}
.band .shot img{width:100%;height:100%;object-fit:cover;object-position:center 24%;
  filter:brightness(.7) saturate(.9) contrast(1.06);transform:scale(1.02);
  transition:transform 1.2s var(--ease),filter .7s var(--ease)}
 
.band::before{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
  background:linear-gradient(90deg,rgba(7,7,9,.92) 0%,rgba(7,7,9,.6) 30%,rgba(7,7,9,.12) 46%,rgba(7,7,9,0) 58%)}
.band .cap::before{content:"";position:absolute;left:-10%;right:-6%;top:-40%;bottom:-70%;z-index:-1;pointer-events:none;
  background:radial-gradient(62% 88% at 6% 100%,rgba(7,7,9,.96),rgba(7,7,9,.55) 46%,rgba(7,7,9,0) 78%);filter:blur(8px)}
.band .cap{position:absolute;left:clamp(18px,2.6vw,40px);right:auto;width:min(48%,620px);top:50%;transform:translateY(-50%);z-index:2;
  display:grid;grid-template-columns:auto minmax(0,1fr);align-items:start;gap:clamp(12px,1.8vw,26px)}
.band .no{font-size:12px;letter-spacing:.12em;color:var(--acc);font-variant-numeric:tabular-nums;padding-top:9px}
.band h3{margin:0;font-size:var(--t-h3);letter-spacing:-.035em;font-weight:700;line-height:1.1;text-wrap:balance;word-break:keep-all;
  transition:transform .55s var(--ease)}
.band .d{margin:7px 0 0;color:rgba(240,240,246,.74);font-size:clamp(13.5px,.82vw,16px);line-height:1.5;word-break:keep-all}
.band .go{display:inline-block;margin-top:10px;font-size:13px;color:var(--ink);opacity:0;transform:translateX(-6px);transition:.45s var(--ease);white-space:nowrap}
.band:hover{border-color:rgba(143,180,255,.42)}
.band h3{transition:transform var(--hx-leave) var(--ease)}
.band:hover h3{transform:translateX(8px);transition-duration:var(--hx-enter)}
.band:hover .shot img{transform:scale(1.055);filter:brightness(.94) saturate(1) contrast(1.02)}
.band:hover .go{opacity:1;transform:none}
 
.shot.ph{display:block;background:
  radial-gradient(90% 120% at 12% 0%,rgba(143,180,255,.12),transparent 62%),
  linear-gradient(160deg,#0E0E13,#16161C)}
.shot.ph::before{content:"";position:absolute;inset:0;
  background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);
  background-size:46px 46px;-webkit-mask-image:radial-gradient(72% 110% at 50% 40%,#000,transparent 84%);
  mask-image:radial-gradient(72% 110% at 50% 40%,#000,transparent 84%)}
.shot.ph::after{content:attr(data-n);position:absolute;left:clamp(20px,3.2vw,48px);top:50%;
  transform:translateY(-50%);font-size:clamp(56px,7.6vw,116px);font-weight:700;letter-spacing:-.05em;
  line-height:1;color:rgba(255,255,255,.055);-webkit-text-stroke:1px rgba(255,255,255,.10)}
.shot.ph span{position:absolute;right:clamp(18px,3vw,42px);bottom:clamp(14px,2.6vh,28px);
  font-size:12px;letter-spacing:.08em;color:rgba(255,255,255,.42)}
.shot.txt{display:grid;align-items:center;justify-items:end;padding-right:clamp(24px,7vw,120px);white-space:pre;font-family:var(--code);font-size:14px;line-height:2.05;color:rgba(240,240,246,.66);letter-spacing:.01em;
  background:radial-gradient(70% 120% at 78% 40%,rgba(143,180,255,.10),transparent 62%),linear-gradient(160deg,#0B0B10,#14141A)}
@media (max-width:900px){
  .works{min-height:0;padding-top:calc(var(--nav) + 40px);padding-bottom:32px}
  .band{flex:none;height:clamp(168px,36vh,250px)}
  .band h3{font-size:var(--t-h3)}
  .band .go{display:none}
  .band .shot{left:0;width:100%;
    -webkit-mask-image:none;mask-image:none}
  .band::before{z-index:1;background:linear-gradient(0deg,rgba(7,7,9,.95),rgba(7,7,9,.62) 30%,rgba(7,7,9,.16) 56%,transparent 74%)}
  .band .cap{left:16px;right:16px;width:auto;top:auto;bottom:clamp(12px,2.4vh,20px);
    transform:none;grid-template-columns:auto minmax(0,1fr);gap:10px}
  .band .no{padding-top:7px}
  .band .d{margin-top:5px;font-size:13px;color:rgba(240,240,246,.82)}
}

 
.detail{position:relative;padding:clamp(52px,9vh,110px) 0 clamp(70px,10vh,120px);overflow:hidden}
.detail::before{content:"";position:absolute;left:0;right:0;top:0;height:60vh;pointer-events:none;
  background:radial-gradient(70% 100% at 12% 0%,rgba(143,180,255,.09),transparent 64%)}
.detail>.wrap{position:relative;z-index:1}
.narrow{max-width:1180px}
.back{display:inline-flex;gap:8px;align-items:center;text-decoration:none;color:var(--ink2);font-size:14.5px;
  padding:9px 16px;border-radius:999px;background:var(--glass);border:1px solid var(--line-2);
  backdrop-filter:blur(14px) saturate(150%);-webkit-backdrop-filter:blur(14px) saturate(150%);
  transition:color .25s var(--ease),border-color .25s var(--ease)}
.back:hover{color:var(--ink);border-color:var(--edge)}
.pager{margin-top:clamp(56px,9vh,96px)}
.pager.pager-top{margin:0 0 clamp(6px,1.2vh,14px);justify-content:flex-end}
.detail h1{font-size:var(--t-h1);line-height:1.02;letter-spacing:-.045em;margin:0 0 clamp(24px,4.2vh,40px);font-weight:700;word-break:keep-all;text-wrap:balance}
.meta{font-family:var(--mono);font-size:12.5px;letter-spacing:.06em;color:var(--ink3);margin:26px 0 0}
.ev{margin-top:clamp(40px,7vh,80px)}
@media (max-width:900px){
}
.apps{display:grid;gap:clamp(56px,9vh,104px);margin-top:clamp(34px,6vh,64px)}
.app{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(28px,4vw,64px);align-items:center;
  padding-top:clamp(28px,4vh,44px);border-top:1px solid var(--line)}
.app .ano{font-family:var(--mono);font-size:12px;letter-spacing:.18em;color:var(--acc);margin:0 0 14px}
.app h3{font-size:var(--t-h2);line-height:1.15;letter-spacing:-.03em;margin:0 0 14px;font-weight:700}
.app .aline{color:var(--ink2);font-size:var(--t-lede);line-height:1.75;margin:0;max-width:26em}
.app .tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.app .tags span{font-family:var(--mono);font-size:11px;letter-spacing:.05em;color:var(--ink2);
  border:1px solid var(--line);border-radius:2px;padding:5px 9px}
.app .ameta{font-family:var(--mono);font-size:12px;line-height:1.9;color:var(--ink3);margin:18px 0 0}
.app .amedia{display:flex;justify-content:center}
.app .phone{width:100%;max-width:300px;height:auto;display:block;border-radius:14px;
  border:1px solid rgba(255,255,255,.14);box-shadow:0 30px 60px rgba(0,0,0,.55)}
.devstrip{display:grid;grid-template-columns:1fr 1fr;gap:clamp(12px,2vw,20px);
  margin-top:clamp(50px,8vh,90px);padding-top:clamp(28px,4vh,44px);border-top:1px solid var(--line)}
.devstrip figure{margin:0}
.devstrip img{width:100%;height:auto;display:block;border-radius:8px;border:1px solid rgba(255,255,255,.12)}
.devstrip figcaption{font-family:var(--mono);font-size:11.5px;letter-spacing:.04em;color:var(--ink3);margin-top:10px}
@media (max-width:900px){.app{grid-template-columns:1fr}.devstrip{grid-template-columns:1fr}}
.divider{height:1px;margin:clamp(28px,4vh,50px) 0 clamp(48px,7vh,84px);background:linear-gradient(90deg,var(--acc) 0,rgba(143,180,255,.35) 6%,rgba(255,255,255,.16) 22%,rgba(255,255,255,.16) 82%,transparent 100%)}
.custom .lede{max-width:30em}
.custom .lede + figure{margin-top:clamp(34px,6vh,70px)}

 
.stage{position:relative;width:100%;aspect-ratio:1800/1280;perspective:1700px;perspective-origin:50% 50%}
.stage img{position:absolute;display:block}
.js .stage .l-wall{inset:0;width:100%;height:100%;object-fit:contain;opacity:0;transform:scale(1.05);
  transition:opacity 1s var(--ease),transform 1.25s var(--ease)}
.stage.in .l-wall{opacity:1;transform:scale(1)}
 
.stage .card3d{width:30%;aspect-ratio:760/1136;left:50%;top:50%;transform-origin:50% 50%;
  transform:translate(-50%,-50%) rotateY(0deg);
  transition:left 1.4s var(--ease),top 1.4s var(--ease),transform 1.4s var(--ease);
  filter:brightness(.93) contrast(1.03) drop-shadow(0 30px 50px rgba(0,0,0,.7))}
.stage .c-sop{z-index:3}
.stage .c-flow{z-index:2}
.stage .c-route{z-index:1}
.stage.in .c-sop{left:36%;top:60%;transform:translate(-50%,-50%) rotateY(-17deg)}
.stage.in .c-flow{left:50%;top:49%;transform:translate(-50%,-50%) rotateY(-17deg);transition-delay:.1s}
.stage.in .c-route{left:64%;top:38%;transform:translate(-50%,-50%) rotateY(-17deg);transition-delay:.2s}
@media (prefers-reduced-motion:reduce){ .stage img{transition:none} }
pre.tree{margin:0;font-family:"SF Mono","Cascadia Mono",Consolas,ui-monospace,monospace;font-size:clamp(13.5px,1.15vw,17px);line-height:2;color:var(--ink2);
  white-space:pre;overflow-x:auto;border-left:1px solid var(--line);padding-left:clamp(18px,2.4vw,30px)}
pre.tree b{color:var(--ink);font-weight:600}
 
.ftree{font-family:var(--code);font-size:clamp(13px,1.1vw,16px);line-height:2;color:var(--ink2);
  border-left:1px solid var(--line);padding-left:clamp(18px,2.4vw,30px)}
.ftree .tr{display:grid;grid-template-columns:var(--tcols,26ch) 1fr}
.ftree .tk{white-space:pre}
.ftree .td{white-space:pre}
.ftree b{color:var(--ink);font-weight:500}
.deck{position:relative;width:min(100%,370px);aspect-ratio:735/1040;margin:0 auto clamp(150px,20vh,230px)}
.deck img{position:absolute;left:0;right:0;top:0;width:100%;height:auto;z-index:1;transform-origin:50% 97%;
  filter:brightness(.93) contrast(1.03) drop-shadow(0 26px 52px rgba(0,0,0,.7));transition:transform 1.1s var(--ease)}
.deck[data-open="false"] img:nth-child(1){transform:rotate(-1.4deg)}
.deck[data-open="false"] img:nth-child(2){transform:rotate(-.7deg)}
.deck[data-open="false"] img:nth-child(3){transform:rotate(0deg)}
.deck[data-open="false"] img:nth-child(4){transform:rotate(.7deg)}
.deck[data-open="false"] img:nth-child(5){transform:rotate(1.4deg)}
.deck[data-open="true"] img:nth-child(1){transform:rotate(-26deg)}
.deck[data-open="true"] img:nth-child(2){transform:rotate(-13deg)}
.deck[data-open="true"] img:nth-child(3){transform:rotate(0deg)}
.deck[data-open="true"] img:nth-child(4){transform:rotate(13deg)}
.deck[data-open="true"] img:nth-child(5){transform:rotate(26deg)}
.deck img:nth-child(3){z-index:5}.deck img:nth-child(2),.deck img:nth-child(4){z-index:4}.deck img:nth-child(1),.deck img:nth-child(5){z-index:3}
.deck[data-open="true"] img:nth-child(1),.deck[data-open="true"] img:nth-child(5){transition-delay:0ms}
.deck[data-open="true"] img:nth-child(2),.deck[data-open="true"] img:nth-child(4){transition-delay:90ms}
.deck[data-open="true"] img:nth-child(3){transition-delay:180ms}
figure{margin:clamp(24px,4vh,44px) 0 0}
figure img{width:100%;height:auto;display:block;filter:brightness(.93) contrast(1.03)}
figcaption{font-family:var(--mono);font-size:12.5px;color:var(--ink3);letter-spacing:.04em;margin-top:12px}
.vwrap video, .vgrid video{width:100%;height:auto;display:block;border:1px solid var(--line);background:#0A0A0C}
.vgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:26px}
.vgrid figure{margin:0}
.vgrid figcaption{margin-top:9px;font-size:11.5px}
.pager{display:flex;justify-content:space-between;align-items:baseline;gap:24px;flex-wrap:wrap;
  margin-top:clamp(40px,7vh,80px);padding-top:clamp(16px,2.6vh,24px);border-top:1px solid var(--line-2)}
.pager a{text-decoration:none;color:var(--ink);font-size:clamp(15px,1.1vw,17px);letter-spacing:.01em;transition:color .25s var(--ease)}
.pager a:hover{color:var(--acc)}

footer{position:relative;border-top:1px solid var(--line-1);padding:clamp(56px,9vh,100px) 0 clamp(60px,9vh,100px);min-height:100svh;display:flex;align-items:center;overflow:hidden}
 
footer::before{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(70% 80% at 6% 96%,rgba(143,180,255,.13),transparent 62%),
             radial-gradient(60% 60% at 92% 0%,rgba(0,0,0,.5),transparent 70%)}
footer .wrap{position:relative;z-index:1}
.contact{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:clamp(8px,1vw,14px);margin:clamp(24px,4vh,44px) 0 0}
.contact div{padding:24px clamp(16px,1.6vw,24px) 26px;border-radius:14px;border:1px solid rgba(255,255,255,.09);background:linear-gradient(180deg,rgba(255,255,255,.055),rgba(255,255,255,.018));box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 20px 50px rgba(0,0,0,.35);backdrop-filter:blur(14px) saturate(150%);-webkit-backdrop-filter:blur(14px) saturate(150%)}
dt{font-size:12px;font-weight:500;letter-spacing:.08em;color:var(--ink3);margin:0 0 12px}
dd{margin:0;font-size:var(--t-lede);letter-spacing:-.01em}
.copy{margin-top:60px;color:var(--ink3);font-size:12.5px;font-family:var(--mono);letter-spacing:.05em}

 
.js [data-rv]{opacity:0;transform:translateY(16px);transition:opacity .7s var(--ease),transform .7s var(--ease);transition-delay:var(--d,0ms)}
.js [data-rv].in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.js [data-rv]{opacity:1;transform:none;transition:none}}

@media (max-width:900px){
  .stop{grid-template-columns:1fr;gap:10px}
  .band .d{display:none}
  .vgrid{grid-template-columns:1fr}
}
 
.cat{margin:clamp(28px,4.6vh,50px) 0 0}
.cat-h{display:flex;align-items:baseline;gap:12px;padding-top:22px;margin:0 0 10px;border-top:1px solid var(--line-2)}
.cat-h i{font-style:normal;font-family:var(--mono);font-size:11.5px;letter-spacing:.16em;color:var(--ink3)}
.cat-h h3{margin:0;font-size:var(--t-h3);letter-spacing:-.02em}
.cat p{margin:0 0 16px;color:var(--ink2);max-width:34em}
.slots{display:grid;gap:12px}
.slots.g2{grid-template-columns:repeat(2,1fr)}
.slots.g3{grid-template-columns:repeat(3,1fr)}
.slot{display:flex;align-items:center;justify-content:center;aspect-ratio:3/2;padding:14px 10px;
  border:1px solid rgba(255,255,255,.1);border-radius:var(--r-sm);background:rgba(255,255,255,.025);
  font-size:11.5px;letter-spacing:.04em;color:var(--ink2);text-align:center}
.links{border-top:1px solid var(--line-2);margin-top:4px}
.links .off{display:flex;justify-content:space-between;align-items:baseline;gap:20px;
  padding:15px 2px;border-bottom:1px solid var(--line-2);color:var(--ink2)}
.links .off b{font-weight:500;color:var(--ink)}
.links .off span{font-family:var(--mono);font-size:11.5px;letter-spacing:.1em;color:var(--ink3)}
 
@media (max-width:700px){
  html.snap{scroll-snap-type:none}
  nav ul{gap:13px}
  nav .me{font-size:13.5px}
  nav a.lk{font-size:12px}
  nav ul li:first-child{display:none}
  .hero{min-height:100svh}
  .panel,.works{min-height:auto}
  .panel{padding:calc(var(--nav) + 36px) 0 52px}
  .works{padding:calc(var(--nav) + 36px) 0 22px}
  .works + .works{padding-top:44px}
  .headrow{padding-bottom:14px}
  .headrow h2{font-size:var(--t-h2)}
  h2.big{font-size:var(--t-h1)}
  .band{grid-template-columns:30px 1fr 96px;gap:11px;padding:16px 0;flex:none}
  .band h3{font-size:var(--t-h3);line-height:1.28}
  pre.tree,.ftree{font-size:11.5px;line-height:1.95}
  .pager a{font-size:14px}
  .slots.g3{grid-template-columns:repeat(2,1fr)}
  .slots.g2{grid-template-columns:1fr}
  footer{min-height:auto;padding:56px 0 64px}
  .contact{grid-template-columns:1fr}
  .contact div{padding:20px 0 20px 0}
}
@media (prefers-reduced-motion:reduce){
  .deck img{transition:none}
  html{scroll-behavior:auto}
}


/* 封面扫光：跟着滚动横穿一次。不滚动时它完全静止，不占用合成帧。 */
.hero .sweep{position:absolute;inset:-10%;z-index:2;pointer-events:none;opacity:.34;
  background:linear-gradient(112deg,transparent 34%,rgba(180,208,255,.10) 46%,rgba(220,235,255,.16) 50%,rgba(180,208,255,.09) 54%,transparent 66%);
  transform:translate3d(var(--sx,-34%),0,0);will-change:transform}

/* ================= v210 光场 ================= */

/* --- v217 联系页：一间落日下的房间 --- */
html[data-sec="foot"] footer::before{opacity:0}
.amb .l-sun{
  background:
    radial-gradient(66% 52% at 50% 112%,rgba(255,186,124,.80),rgba(255,142,84,.34) 40%,transparent 66%),
    radial-gradient(120% 46% at 50% 104%,rgba(255,158,96,.26),transparent 58%),
    radial-gradient(52% 40% at 14% 6%,rgba(255,226,196,.20),transparent 62%),
    radial-gradient(76% 64% at 86% 96%,rgba(232,120,78,.32),transparent 68%)}
/* 地平线：一条极细的暖光，卡在日落的上缘 */
html[data-sec="foot"] footer::after{content:"";position:absolute;left:0;right:0;top:64%;height:1px;z-index:1;
  pointer-events:none;background:linear-gradient(90deg,transparent,rgba(255,196,148,.35) 26%,rgba(255,214,170,.5) 50%,rgba(255,196,148,.35) 74%,transparent)}
html[data-sec="foot"] #contact::after{background:
  linear-gradient(180deg,rgba(5,5,6,.72),rgba(5,5,6,.16) 42%,rgba(5,5,6,0) 70%,rgba(5,5,6,.25))}


/* --- v216 光场分区：三组作品一套光，联系页另起一间 --- */
html[data-sec="a"] .amb .l-warm,
html[data-sec="b"] .amb .l-warm,
html[data-sec="c"] .amb .l-warm{opacity:.34}
html[data-sec="a"] .amb .l-rose,
html[data-sec="b"] .amb .l-rose,
html[data-sec="c"] .amb .l-rose{opacity:.30}

/* 夕阳层：平时不出现，只有联系页亮 */
.amb .l-sun{inset:-18%;opacity:0;mix-blend-mode:screen;will-change:transform,opacity;
  transition:opacity 1.4s var(--ease);
  background:
    radial-gradient(72% 62% at 50% 108%,rgba(255,196,140,.55),rgba(255,150,90,.18) 42%,transparent 68%),
    radial-gradient(58% 46% at 18% 8%,rgba(255,232,206,.28),transparent 66%),
    radial-gradient(80% 70% at 82% 92%,rgba(226,126,86,.30),transparent 70%)}
html[data-sec="foot"] .amb .l-cool{opacity:.30}
html[data-sec="foot"] .amb .l-beams{opacity:.22}
html[data-sec="foot"] .amb .l-rose{opacity:.16}
html[data-sec="foot"] .amb .l-warm{opacity:.16}
html[data-sec="foot"] .amb .l-sun{opacity:1;animation:sunBreathe 20s ease-in-out infinite}
@keyframes sunBreathe{
  0%{transform:translate3d(0,1.2%,0) scale(1)}
  50%{transform:translate3d(0,-1.6%,0) scale(1.05)}
  100%{transform:translate3d(0,1.2%,0) scale(1)}
}
@media (prefers-reduced-motion: reduce){
  html[data-sec="foot"] .amb .l-sun{animation:none}
}
/* 联系页自己的一层压暗，让暖光只在下缘聚起来 */
#contact::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:0;
  background:linear-gradient(180deg,rgba(5,5,6,.55),rgba(5,5,6,0) 38%,rgba(5,5,6,0) 68%,rgba(5,5,6,.45))}

section{position:relative;z-index:1}
.detail{position:relative;z-index:1}
.amb{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.amb i{position:absolute;display:block;background-repeat:no-repeat;background-position:center;background-size:cover}
.amb .l-cool{inset:-12%;opacity:.62;mix-blend-mode:screen;background-image:url(assets/bg-cool.webp);
  transform:translate3d(0,var(--ay1,0),0) scale(1.16);will-change:transform}
.amb .l-warm{inset:-16%;opacity:.30;mix-blend-mode:screen;background-image:url(assets/bg-warm.webp);
  transform:translate3d(0,var(--ay2,0),0) scale(1.24);transition:opacity 1.2s var(--ease);will-change:transform}
.amb .l-beams{inset:-10%;opacity:.42;mix-blend-mode:screen;background-image:url(assets/bg-beams.webp);
  transform:translate3d(var(--bx,0),var(--ay3,0),0) scale(1.1);will-change:transform}
.amb .l-rose{inset:-10%;opacity:.34;mix-blend-mode:screen;background-image:url(assets/bg-rose.webp);
  transform:translate3d(var(--ay3,0),0,0) scale(1.15);will-change:transform}
html[data-sec="c"] .amb .l-rose{opacity:.52}
html[data-sec="b"] .amb .l-rose{opacity:.26}
.amb .l-cursor{left:0;top:0;width:1100px;height:1100px;margin:-550px 0 0 -550px;border-radius:50%;opacity:.9;
  background:radial-gradient(circle,rgba(160,195,255,.17),rgba(143,180,255,.06) 46%,transparent 68%);
  mix-blend-mode:screen;transform:translate3d(var(--gx,-1400px),var(--gy,-1400px),0);will-change:transform}
html[data-sec="a"] .amb .l-warm{opacity:.22}
html[data-sec="b"] .amb .l-warm{opacity:.48}
html[data-sec="c"] .amb .l-warm{opacity:.38}
html[data-sec="a"] .amb .l-cool{opacity:.60}
html[data-sec="b"] .amb .l-cool{opacity:.46}
html[data-sec="c"] .amb .l-cool{opacity:.55}

/* 全站细颗粒：给暗场一点胶片感 */
body::after{content:"";position:fixed;inset:0;z-index:2;pointer-events:none;opacity:.055;
  background-image:url(assets/noise.png);background-size:180px 180px;mix-blend-mode:overlay}
html.onlight body::after{opacity:.035;mix-blend-mode:multiply}

/* 画带：一块薄玻璃，而不是一块黑板 */
.band{background:linear-gradient(180deg,rgba(255,255,255,.052),rgba(255,255,255,.016));
  border-color:rgba(255,255,255,.10);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 26px 70px rgba(0,0,0,.45)}
/* 画带自己带 [data-rv] 揭示动画，这里把 reveal 的过渡一起列进去，别把它顶掉 */
.works .band{transition:border-color var(--hx-leave) var(--ease),box-shadow var(--hx-leave) var(--ease),
    opacity .7s var(--ease),transform .7s var(--ease);
  transition-delay:0s,0s,var(--d,0ms),var(--d,0ms)}
.works .band:hover{transition-duration:var(--hx-enter),var(--hx-enter),.7s,.7s;transition-delay:0s}
.band:hover{border-color:rgba(143,180,255,.34);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.10),0 30px 90px rgba(0,0,0,.55),0 0 60px rgba(143,180,255,.10)}
.band::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:screen;
  background:linear-gradient(103deg,transparent 39%,rgba(255,255,255,.11) 50%,transparent 61%);
  transform:translateX(-130%);opacity:0}
.band.lit::after{animation:hxSweep var(--hx-sweep) var(--hx-sweep-ease) both}
#skills-a .band::after{background:linear-gradient(103deg,transparent 39%,rgba(255,234,178,.19) 50%,transparent 61%)}
#skills-a .band{filter:brightness(.9);
  transition:filter .45s cubic-bezier(.33,0,.2,1)}
#skills-a .band:hover{filter:brightness(1)}
@media (hover:none){#skills-a .band{filter:none}}

@keyframes hxSweep{
  0%{transform:translateX(-130%);opacity:0}
  10%{opacity:1}
  100%{transform:translateX(130%);opacity:1}
}
.band .shot img{transition:transform var(--hx-leave) var(--ease),filter var(--hx-leave) var(--ease)}
.band:hover .shot img{transition-duration:var(--hx-enter)}

/* 区块之间的接缝：一条被光打断的细线 */
.works::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;z-index:2;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.13) 16%,rgba(143,180,255,.40) 50%,rgba(255,255,255,.13) 84%,transparent)}
.works::after{content:"";position:absolute;left:50%;top:-1px;width:min(46vw,620px);height:120px;z-index:1;
  transform:translateX(-50%);pointer-events:none;
  background:radial-gradient(50% 100% at 50% 0%,rgba(143,180,255,.10),transparent 72%)}

/* 浏览器自己的表面也归这套配色 */
::selection{background:rgba(143,180,255,.32);color:#fff}
*{scrollbar-color:rgba(255,255,255,.16) transparent;scrollbar-width:thin}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:rgba(255,255,255,.14);border-radius:99px;border:2px solid transparent;background-clip:content-box}
::-webkit-scrollbar-thumb:hover{background:rgba(255,255,255,.26);border:2px solid transparent;background-clip:content-box}

p,li,dd{word-break:keep-all;text-wrap:pretty}

@media (prefers-reduced-motion: reduce){
  .amb i{transform:none!important}
  .band::after{display:none}
}

/* ================= v400 第 3 页 · 午后工作室 ================= */
#skills-a{position:relative;overflow:hidden;color:#191712;
  background:#F8EBDB}
#skills-a::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;
  background:linear-gradient(104deg,rgba(255,247,226,0) 34%,rgba(255,244,214,.72) 46%,rgba(255,238,200,.42) 58%,rgba(255,240,208,0) 72%);
  mix-blend-mode:screen}
#skills-a>.wrap{position:relative;z-index:2}
#skills-a .headrow h2{color:#191712}
#skills-a .headrow span{color:#8B8478}
#skills-a .band{background:linear-gradient(180deg,#FCF8EE,#F7F1E5);
  border-color:rgba(25,23,18,.10);
  box-shadow:0 18px 40px rgba(63,49,28,.10),inset 0 1px 0 rgba(255,255,255,.6)}
#skills-a .band:hover{border-color:rgba(178,58,34,.42)}
#skills-a .band h3{color:#191712}
#skills-a .band .no{color:#B23A22}
#skills-a .band .d{color:#6B6459}
#skills-a .band .go{color:#191712}
#skills-a .band::before{background:linear-gradient(90deg,rgba(252,248,238,.99) 0%,rgba(252,248,238,.95) 22%,rgba(252,248,238,.62) 38%,rgba(252,248,238,.16) 52%,rgba(252,248,238,0) 64%)}
#skills-a .band .cap::before{display:none}
#skills-a .band .shot{width:66%;-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,#000 20%);mask-image:linear-gradient(90deg,rgba(0,0,0,0) 0%,#000 20%)}
#skills-a .band .shot img{filter:brightness(.97) saturate(.94) contrast(1.04);opacity:.97}
#skills-a .band:hover .shot img{filter:brightness(1) saturate(1) contrast(1.04)}
html[data-sec="a"] nav{background:rgba(246,241,231,.70);border-bottom-color:rgba(25,23,18,.08)}
html[data-sec="a"] nav a.lk,html[data-sec="a"] nav .me{color:#2B2822}
html[data-sec="a"] nav a.lk:hover{color:#191712}
html[data-sec="a"] nav a.lk::after{background:#B23A22}

/* ================= v400 第 4 页 · 霓虹日落 ================= */
#skills-b{position:relative;overflow:hidden;color:#FBF4F8;
  background:#12061F}
#skills-b::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;
  background:
    radial-gradient(clamp(220px,20vw,360px) clamp(220px,20vw,360px) at 66% 96%,rgba(255,230,170,.42),rgba(255,146,86,.24) 40%,transparent 74%),
    linear-gradient(180deg,rgba(255,120,90,0) 60%,rgba(255,150,80,.34) 68%,rgba(255,96,60,.52) 73%,rgba(255,60,120,.16) 77%,rgba(26,7,24,0) 83%)}
#skills-b::after{display:none}
#skills-b>.wrap{position:relative;z-index:2}
#skills-b .headrow h2{color:#FBF4F8}
#skills-b .headrow span{color:rgba(251,244,248,.62)}
#skills-c .shot{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 26%);
  mask-image:linear-gradient(90deg,transparent 0,#000 26%)}
#skills-b .band{background-color:rgba(10,3,16,0);
  background-image:linear-gradient(180deg,rgba(255,255,255,.055),rgba(255,255,255,.018));
  border-color:rgba(255,61,158,.26);
  transition:background-color 1.5s cubic-bezier(.33,0,.2,1),border-color 1.5s ease}
#skills-b.settled .band{background-color:rgba(10,3,16,.93);
  border-color:rgba(255,61,158,.32);
  box-shadow:0 24px 60px rgba(10,2,14,.5),inset 0 1px 0 rgba(255,140,190,.14)}
#skills-b .band:hover{border-color:rgba(59,232,255,.55)}
#skills-b .band .no{color:#FF3D9E}
#skills-b .band .d{color:rgba(251,244,248,.76)}
#skills-b .band .shot img{filter:brightness(.92) saturate(1.02) contrast(1.02)}

/* ================= v681 第 5 页 · 蓝调森林（手电筒照开露代码雨） ================= */
#skills-c{position:relative;overflow:hidden;background:#050f18}
#skills-c::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;
  background:radial-gradient(110% 78% at 50% 0%,rgba(30,104,132,.26),rgba(6,18,28,0) 62%)}
#skills-c>.wrap{position:relative;z-index:3}
#skills-c .headrow h2{color:#EAF6FF}
#skills-c .headrow span{color:rgba(200,228,244,.55)}
#skills-c .band{background:linear-gradient(160deg,rgba(8,21,32,.34),rgba(5,15,24,.42));border-color:rgba(150,220,255,.16);
  -webkit-backdrop-filter:blur(9px) saturate(1.05);backdrop-filter:blur(9px) saturate(1.05)}
#skills-c .band:hover{border-color:rgba(150,225,255,.5)}
#skills-c .band .no{color:#8FE8FF}
#skills-c .band .d{color:rgba(226,242,252,.72)}
#skills-c .band .shot img{filter:brightness(.86) saturate(.92) contrast(1.04)}
#skills-c .band::before{background:linear-gradient(90deg,rgba(5,15,24,.94) 0%,rgba(5,15,24,.66) 30%,rgba(5,15,24,.14) 46%,rgba(5,15,24,0) 58%)}
#skills-c .band .cap::before{background:radial-gradient(62% 88% at 6% 100%,rgba(5,15,24,.96),rgba(5,15,24,.55) 46%,rgba(5,15,24,0) 78%)}

.scene5{position:absolute;inset:0;z-index:0;overflow:hidden;pointer-events:none}
video.rain5{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2;display:block;
  pointer-events:none;mix-blend-mode:screen;opacity:1;filter:brightness(1.3) saturate(1.08);
  -webkit-mask-image:radial-gradient(circle var(--spot-r,120px) at var(--gx,50%) var(--gy,50%),#000 0 82%,rgba(0,0,0,.35) 92%,transparent 100%);
  mask-image:radial-gradient(circle var(--spot-r,120px) at var(--gx,50%) var(--gy,50%),#000 0 82%,rgba(0,0,0,.35) 92%,transparent 100%)}
.hole5{position:absolute;left:0;top:0;width:var(--hole-s,300px);height:var(--hole-s,300px);
  z-index:1;pointer-events:none;border-radius:50%;
  background:
    repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 1px,transparent 1px 44px),
    repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 1px,transparent 1px 44px),
    radial-gradient(circle closest-side,#0a0f11 0 calc(100% - 30px),rgba(10,15,17,0) 100%);
  transform:translate3d(0,0,0);will-change:transform}
.space5{position:absolute;inset:0;display:block;
  background:
    repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 1px,transparent 1px 44px),
    repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 1px,transparent 1px 44px),
    radial-gradient(120% 110% at 50% 48%,#161b1d 0%,#0b0f11 60%,#05080a 100%)}
.forest5{position:absolute;inset:-2px;display:block;z-index:0;
  background:url("assets/forest-blue.webp") center 62%/cover no-repeat;
  filter:brightness(.86) saturate(1.04)}



@media (max-width:900px){
  #skills-c .rain5{display:none}
  #skills-a{background:#F6EFE0}
  #skills-a::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;opacity:.30;
    background:url("assets/foliage.jpg") center bottom/cover no-repeat}
  #skills-a .band .shot{left:0;width:100%;-webkit-mask-image:none;mask-image:none}
  #skills-a .band::before{z-index:1;
    background:linear-gradient(0deg,rgba(252,248,238,.98),rgba(252,248,238,.88) 32%,rgba(252,248,238,.34) 60%,rgba(252,248,238,0) 78%)}
  #skills-a .band .cap{left:16px;right:16px;width:auto;top:auto;bottom:clamp(12px,2.4vh,20px);transform:none}
  #skills-a .band .d{color:#4A463F}
  #skills-b .band .shot{left:0;width:100%;-webkit-mask-image:none;mask-image:none}
}



/* --- v639 第 3 页叶丛：四角各自从自己的方向小幅旋入 --- */
#skills-a .leaf-frame{position:absolute;inset:0;z-index:0;overflow:hidden;pointer-events:none}
#skills-a .leaf-inner{position:absolute;inset:-5%;
  transform:translate3d(var(--lfx,0px),var(--lfy,0px),0) scale(1.02);
  transition:transform .5s cubic-bezier(.22,.61,.36,1);will-change:transform}
#skills-a .lf{position:absolute;inset:0;opacity:0;background-repeat:no-repeat;
  background-position:center bottom;background-size:cover;
  will-change:transform,opacity}
#skills-a .lf-tl{background-image:url("assets/leaf-tl.webp");transform-origin:0 0}
#skills-a .lf-tr{background-image:url("assets/leaf-tr.webp");transform-origin:100% 0}
#skills-a .lf-bl{background-image:url("assets/leaf-bl.webp");transform-origin:0 100%}
#skills-a .lf-br{background-image:url("assets/leaf-br.webp");transform-origin:100% 100%}
#skills-a.leaf-in .lf{animation-duration:1.2s;
  animation-timing-function:cubic-bezier(.25,.7,.3,1);animation-fill-mode:both}
#skills-a.leaf-in .lf-tl{animation-name:leafInTL;animation-delay:0s}
#skills-a.leaf-in .lf-tr{animation-name:leafInTR;animation-delay:.1s}
#skills-a.leaf-in .lf-bl{animation-name:leafInBL;animation-delay:.06s}
#skills-a.leaf-in .lf-br{animation-name:leafInBR;animation-delay:.16s}
@keyframes leafInTL{0%{opacity:0;transform:translate3d(-7%,-7%,0) rotate(-5deg) scale(.94)}
  55%{opacity:1}100%{opacity:1;transform:none}}
@keyframes leafInTR{0%{opacity:0;transform:translate3d(7%,-7%,0) rotate(5deg) scale(.94)}
  55%{opacity:1}100%{opacity:1;transform:none}}
@keyframes leafInBL{0%{opacity:0;transform:translate3d(-7%,7%,0) rotate(-4deg) scale(.94)}
  55%{opacity:1}100%{opacity:1;transform:none}}
@keyframes leafInBR{0%{opacity:0;transform:translate3d(7%,7%,0) rotate(4deg) scale(.94)}
  55%{opacity:1}100%{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
  #skills-a .lf{opacity:1;animation:none!important}
  #skills-a .leaf-inner{transform:none;transition:none}
}



/* --- v781 第 4 页：合成波场景，两层（无网格背景图 / 跟随鼠标的网格） --- */
#skills-b{--hz4:73%;background:#0a0310}
#skills-b>.wrap{position:relative;z-index:3}
#skills-b .scene4{position:absolute;inset:0;z-index:0;pointer-events:none;overflow:hidden}
/* 第 1 层：背景图，顶部对齐，按地平线裁断（图本身没有网格） */
#skills-b .sky4{position:absolute;left:0;top:0;width:100%;height:var(--hz4);display:block;
  object-fit:cover;object-position:center bottom}
/* 地面底色跟着地平线走，不再盖住任何画面 */
#skills-b .flr4{position:absolute;left:0;right:0;top:var(--hz4);bottom:0;
  background:linear-gradient(180deg,rgb(57,12,50) 0%,rgb(32,7,38) 16%,rgb(9,2,13) 55%,rgb(7,2,11) 100%)}
#skills-b .flr4::before{content:"";position:absolute;left:0;right:0;top:0;height:44%;
  background:radial-gradient(48% 100% at 50% 0,rgba(255,118,126,.28),rgba(255,88,160,.09) 48%,rgba(255,60,160,0) 78%)}
#skills-b .flr4::after{content:"";position:absolute;left:0;right:0;top:0;height:1px;
  background:linear-gradient(90deg,rgba(255,190,150,0),rgba(255,190,150,.5) 28%,rgba(255,190,150,.5) 72%,rgba(255,190,150,0))}
/* 第 2 层：网格线，单独一块 canvas，可单独调 */
#skills-b .grid4{position:absolute;left:0;right:0;top:var(--hz4);height:calc(100% - var(--hz4));width:100%;z-index:1;
  display:block;opacity:0;transition:opacity 1.1s ease .1s}
#skills-b.scene-in .grid4{opacity:1}
/* 手机：地平线落在图片自然高度（1920:892），不留空带 */
@media (max-width:900px){#skills-b{--hz4:46.5vw}}
@media (prefers-reduced-motion:reduce){#skills-b .grid4{transition:none}}
'''

NAV = '<nav><div class="wrap">\n  <a class="me" href="#top">张志浩</a>\n  <ul>\n    <li><a class="lk" href="#top">主页</a></li>\n    <li><a class="lk" href="#intro">简介</a></li>\n    <li><a class="lk sec" href="#skills-a">交付与工具</a></li>\n    <li><a class="lk sec" href="#skills-b">视频生产</a></li>\n    <li><a class="lk sec" href="#skills-c">影像与设计</a></li>\n    <li><a class="lk" href="#contact">联系</a></li>\n  </ul>\n</div></nav>'

HERO = '<header class="hero" id="top">\n  <video autoplay muted loop playsinline preload="metadata" poster="assets/hero.jpg">\n    <source src="assets/hero.mp4?v=623" type="video/mp4">\n  </video>\n  <div class="inner">\n    <p class="kicker">Portfolio · 2026</p>\n    <h1 class="name">张志浩</h1>\n    <p class="sub">用代码生成视频，把模型装进自己的机器，把一堆材料压成能直接用的文件。</p>\n    <div class="hcontact">\n      <span><i>Phone</i>131 9344 5601</span>\n      <span><i>Email</i>2530226075@qq.com</span>\n      <span><i>WeChat</i>zhang_zhi_hao2</span>\n    </div>\n  </div>\n  <div class="grain" aria-hidden="true"></div>\n  <div class="sweep" aria-hidden="true"></div>\n  <div class="scroll">Scroll</div>\n</header>'

INTRO = '<section class="panel light" id="intro"><div class="sheet">\n  <div class="tab">简介</div>\n  <div class="fade"></div>\n  <div class="sun" aria-hidden="true"><i class="core"></i></div>\n  <img class="lightimg" src="assets/light.png?v=1795800740" alt="" aria-hidden="true">\n  <div class="wrap">\n  <div>\n    <p class="kicker">Profile</p>\n    <h2 class="big">三段路，<br>AI 从萌芽长到枝繁叶茂</h2>\n    <p class="lede">学校、乡镇、科技园。三段路走下来，我一直在做同一件事：把别人嘴里的想法，变成能交出去的东西。</p>\n    <div class="stops">\n      <div class="stop" data-rv><span class="yr">2020 — 2024</span><div><h3>学校期间</h3><p>学生会主席、班级团支书，带头举办大型活动，获奖无数。<em>AI 使用在这里萌芽。</em></p></div></div>\n      <div class="stop" data-rv style="--d:80ms"><span class="yr">2024.08 — 2026.07</span><div><h3>西部计划</h3><p>青春献给祖国。分配至乡镇后表现优秀，借调至团市委，多次参与筹办省级赛事、市级大会，组织多项市级活动，撰写无数汇报与发言稿，后获评优秀。<em>AI 使用在这里成长。</em></p></div></div>\n      <div class="stop" data-rv style="--d:160ms"><span class="yr">2022.12 — 至今</span><div><h3>许昌大学科技园</h3><p>总经理助理、企业服务部职员。协助做好园区规划和制度编订，做园区公众号运维和小程序开发，做园区和领导保障。<em>AI 使用在这里枝繁叶茂。</em></p></div></div>\n    </div>\n  </div>\n  </div>\n</div></section>'

FOOT = '<footer id="contact"><div class="wrap">\n  <div>\n    <p class="kicker">Contact</p>\n    <h2 class="big">想看看它跑起来的样子？</h2>\n    <dl class="contact">\n      <div><dt>Phone</dt><dd>131 9344 5601</dd></div>\n      <div><dt>Email</dt><dd>2530226075@qq.com</dd></div>\n      <div><dt>WeChat</dt><dd>zhang_zhi_hao2</dd></div>\n    </dl>\n    <p class="copy">张志浩 · 2026</p>\n  </div>\n</div></footer>'

SKILLS = [
    {'id': 1, 'no': '01', 'grp': 'A', 'title': '机构内容交付与统筹', 'sub': '你我的想法，共同落地实现', 'h1': '机构内容交付与统筹', 'body': '<p class="lede">把一堆材料压成一份能直接用的东西；把零碎的资料整合分析成报告。</p>\n  <figure>\n    <div class="deck" data-open="false">\n      <img src="assets/layer-1.webp" alt="" loading="lazy" decoding="async"><img src="assets/layer-2.webp" alt="" loading="lazy" decoding="async"><img src="assets/layer-3.webp" alt="" loading="lazy" decoding="async"><img src="assets/layer-4.webp" alt="" loading="lazy" decoding="async"><img src="assets/layer-5.webp" alt="" loading="lazy" decoding="async">\n    </div>\n    <figcaption>材料线 · 42 页分析报告（封面与内页）</figcaption>\n  </figure>\n  <div class="divider"></div>\n  <p class="lede">以模型辅助完成材料分析、SOP 编制与配套文档的批量产出。</p>\n  <figure>\n    <div class="stage">\n      <img class="l-wall" src="assets/ev-wall.webp" alt="" loading="lazy" decoding="async">\n      <img class="c-sop card3d" src="assets/ev-table.webp" alt="" loading="lazy" decoding="async">\n      <img class="c-flow card3d" src="assets/ev-flow.webp" alt="" loading="lazy" decoding="async">\n      <img class="c-route card3d" src="assets/ev-route.webp" alt="" loading="lazy" decoding="async">\n    </div>\n    <figcaption>现场线 · 7 阶段 18 环节 6 个门禁 14 份表单</figcaption>\n  </figure>'},
    {'id': 2, 'no': '02', 'grp': 'A', 'title': '专属的个人适配库', 'sub': '让 AI 越来越熟悉自己，手动版 RAG', 'h1': '专属的个人适配库', 'lede': '用 Obsidian 建了一套个人知识库，把偏好、雷区、工具清单、对话记录分门别类写成文件，让 AI 每次开工先读一遍，不用重复交代背景。整套是手写的检索规则，不依赖向量库。换一家公司，把内容换成他们的资料，就是一套给企业用的上下文系统。', 'meta': '读取顺序写死：入口 → 偏好 → 雷区 → 错题本', 'ev': '<div class="ftree" style="--tcols:26ch"><div class="tr"><span class="tk">日志和AI适配/</span><span class="td"></span></div><div class="tr"><span class="tk">├ <b>从这里开始.md</b></span><span class="td">入口，一屏读完</span></div><div class="tr"><span class="tk">├ 画像/</span><span class="td">AI 眼中的我</span></div><div class="tr"><span class="tk">│  ├ 偏好.md</span><span class="td">每条带出处</span></div><div class="tr"><span class="tk">│  ├ 雷区.md</span><span class="td">明说不许的硬规矩</span></div><div class="tr"><span class="tk">│  ├ 关系.md</span><span class="td">真实原话与互动模式</span></div><div class="tr"><span class="tk">│  └ AI错题本.md</span><span class="td">症状 → 诱因 → 以后怎么做</span></div><div class="tr"><span class="tk">├ AI看的指引/</span><span class="td">按需展开，不占每次对话</span></div><div class="tr"><span class="tk">│  ├ 清单.md · 方案池.md · 术语表.md</span><span class="td"></span></div><div class="tr"><span class="tk">│  └ 大文件与数据库.md</span><span class="td">只放指针</span></div><div class="tr"><span class="tk">├ 对话记录/</span><span class="td">一天一个</span></div><div class="tr"><span class="tk">├ 我的工具/</span><span class="td">清单、技能、脚本</span></div><div class="tr"><span class="tk">└ 换电脑/</span><span class="td">怎么搬、到场检测</span></div></div>'},
    {'id': 3, 'no': '03', 'grp': 'A', 'title': '微信小程序开发', 'sub': '把日常使用做成能上线的东西', 'h1': '微信小程序开发', 'body': '<p class="lede">两套都在微信云开发上跑：一套已经上线在用，一套在做。共同点是把线下那张纸搬到手机上，还得让不熟电脑的人也会用。</p>\n  <div class="apps">\n\n    <section class="app">\n      <div class="atext">\n        <p class="ano">01</p>\n        <h3>大学科技园车辆管理</h3>\n        <p class="aline">园区 98 台车、12 家公司的日常台账，做成了一个能查、能统计、能导出的系统。</p>\n        <div class="tags"><span>机动车 / 电动车 分账</span><span>Excel 批量导入</span><span>违规登记</span><span>按公司 · 按人查</span><span>报表导出</span></div>\n        <p class="ameta">已上线 · 园区管理员 / 企业管理员 / 员工 三级角色，注册走审批链，每人每类车限 2 台，规则写在云函数里强制校验</p>\n      </div>\n      <div class="amedia"><img class="phone" src="assets/mp1-ui.webp" alt="车辆管理首页" loading="lazy" decoding="async"></div>\n    </section>\n\n    <section class="app">\n      <div class="atext">\n        <p class="ano">02</p>\n        <h3>大型仪器共享平台</h3>\n        <p class="aline">14 台大型仪器的预约、审核和验收，全过程留痕，谁在用什么一目了然。</p>\n        <div class="tags"><span>仪器名录与占用</span><span>使用申请</span><span>三级审核</span><span>实验验收</span><span>留痕可追溯</span></div>\n        <p class="ameta">开发中 · 科技园与环境监测中心共同管理</p>\n      </div>\n      <div class="amedia"><img class="phone" src="assets/mp2-ui.webp" alt="仪器共享首页" loading="lazy" decoding="async"></div>\n    </section>\n\n  </div>\n\n  <div class="devstrip">\n    <figure><img src="assets/mp1-dev.webp" alt="车辆管理开发界面" loading="lazy" decoding="async"><figcaption>车辆管理 · 云函数 + 页面结构</figcaption></figure>\n    <figure><img src="assets/mp2-dev.webp" alt="仪器共享开发界面" loading="lazy" decoding="async"><figcaption>仪器共享 · 申请与审核链路</figcaption></figure>\n  </div>'},
    {'id': 4, 'no': '04', 'grp': 'B', 'title': 'Remotion 视频生产工作流', 'sub': '以代码与组件构建视频生产线', 'h1': 'Remotion 视频生产工作流', 'lede': '用 React + TypeScript 把视频写成组件，画面全部由代码生成。文案改一句，配音重跑后场景长度、帧数和动效自动重排，组件一行不用碰。同一帧两次渲染像素与哈希完全一致，交付前过五条不变量，不通过就不出片。', 'meta': '《四个历》4 分 01 秒 · 7,252 帧 全代码生成', 'ev': '<pre class="tree">文案 → 事实核查\n  └ 配音（双引擎）→ voice.timing.json\n      └ <b>时间轴</b> voice-timeline.ts\n          └ 渲染  25 个合成 · 133 个组件\n              └ 验收  5 条不变量 / ffprobe / 黑场扫描</pre>\n    <figure class="vwrap" style="margin-top:26px">\n      <video src="assets/v-04-calendars.mp4?v=2" poster="assets/v-04-calendars.jpg?v=2" width="1280" height="720" autoplay muted loop playsinline preload="metadata"></video>\n      <figcaption>《四个历》画面节选 · 7.7 秒循环（全片 4 分 01 秒，全代码生成）</figcaption>\n    </figure>'},
    {'id': 5, 'no': '05', 'grp': 'B', 'title': 'MiniMax H3 生成与本地部署', 'sub': '把视频模型装进自己机器', 'h1': 'MiniMax H3 生成<br>与本地部署', 'lede': '在本机把 MiniMax H3 完整部署并投入使用。下载、校验、配环境、跑通出片全部自己来，近 50 GB 的权重在这台机器上跑起来。云端和本机两条路径都已打通，单段最长 15 秒，画面与音轨同时生成。', 'meta': '本机 3 支 · 云端 2 支', 'ev': '<pre class="tree">云端   调 connector → 出片\n本机   ComfyUI → 5 个权重 49.81 GB（INT8）\n         ├ 5 秒   → 2 分 33 秒\n         └ 15 秒  → 16 分 55 秒   显存 23.1 GB 打满</pre>\n    <div class="vgrid">\n      <figure><video src="assets/v-05-a.mp4?v=2" poster="assets/v-05-a.jpg?v=2" width="1280" height="732" autoplay muted loop playsinline preload="metadata"></video><figcaption>8 步 · turbo 开</figcaption></figure>\n      <figure><video src="assets/v-05-b.mp4?v=2" poster="assets/v-05-b.jpg?v=2" width="1280" height="732" autoplay muted loop playsinline preload="metadata"></video><figcaption>20 步 · turbo 关</figcaption></figure>\n      <figure><video src="assets/v-05-c.mp4?v=2" poster="assets/v-05-c.jpg?v=2" width="1280" height="732" autoplay muted loop playsinline preload="metadata"></video><figcaption>15 秒单段 · 362 帧</figcaption></figure>\n    </div>'},
    {'id': 6, 'no': '06', 'grp': 'B', 'title': '热点采集与选题拆解', 'sub': '把别人的爆款拆成能套用的模板', 'h1': '热点采集与选题拆解', 'lede': '抓抖音热榜，算出谁新上榜、谁掉榜，把榜单打成可执行的选题清单。再把一条爆款拆成参数表：镜头、运镜、配色、人物站位，输出提示词模板和色卡，换个主题就能套。', 'meta': '热榜 → 选题清单 ｜ 单条 → 参数表 → 模板', 'ev': '<pre class="tree">热榜 ──→ 新上 / 掉榜 ──→ 选题清单\n                             │\n单条作品 ──→ 参数表 ──────────┘\n             ├ 镜头 / 运镜 / 节奏\n             ├ 配色 → 色卡\n             └ 人物站位\n                   ↓\n            提示词模板（换主题即用）</pre>'},
    {'id': 8, 'no': '07', 'grp': 'C', 'title': '室内设计', 'sub': '从平面布局到效果呈现', 'h1': '室内设计', 'body': '<p class="lede">一套方案按三种图看：平面图看动线，效果图看材质和光，俯瞰图看整体关系。</p>\n  <p class="meta">平面图 · 动线\u3000｜\u3000效果图 · 材质与光\u3000｜\u3000俯瞰图 · 整体关系</p>\n\n  <div class="cat">\n    <div class="cat-h"><i>01</i><h3>平面图</h3></div>\n    <p>墙体、开门方向、家具落位和动线。先把功能分区摆对，再谈效果。</p>\n    <div class="slots g2"><div class="slot">案例 01 · 平面图</div><div class="slot">案例 02 · 平面图</div></div>\n  </div>\n\n  <div class="cat">\n    <div class="cat-h"><i>02</i><h3>效果图</h3></div>\n    <p>材质、灯光、氛围。按真实材料和现场光做，再交给客户看。</p>\n    <div class="slots g2"><div class="slot">案例 01 · 效果图</div><div class="slot">案例 02 · 效果图</div></div>\n  </div>\n\n  <div class="cat">\n    <div class="cat-h"><i>03</i><h3>俯瞰图</h3></div>\n    <p>去掉一面墙看整体：层高、柜体关系、动线怎么绕。</p>\n    <div class="slots g2"><div class="slot">案例 01 · 俯瞰图</div><div class="slot">案例 02 · 俯瞰图</div></div>\n  </div>'},
    {'id': 7, 'no': '08', 'grp': 'C', 'title': '摄影', 'sub': '工作纪实与人像，两种拍法', 'h1': '摄影', 'body': '<p class="lede">拍两类。工作纪实要快、要准——领导调研、会议、赛事活动，现场没有第二次机会；人像与日常不赶时间，看光、看情绪。</p>\n  <p class="meta">工作纪实 · 领导调研 / 会议 / 赛事活动\u3000｜\u3000人像与日常 · 人像 / 生活记录</p>\n\n  <div class="cat">\n    <div class="cat-h"><i>01</i><h3>工作纪实</h3></div>\n    <p>领导调研、会议、赛事与活动现场。要求是当天能出图：不摆拍、不打断流程，抓关键动作和关键人，回来直接进推文和汇报材料。</p>\n    <div class="slots g3"><div class="slot">领导调研</div><div class="slot">会议 · 现场</div><div class="slot">赛事 · 活动</div></div>\n  </div>\n\n  <div class="cat">\n    <div class="cat-h"><i>02</i><h3>人像与日常</h3></div>\n    <p>人像写真和生活记录。挑光、挑环境，把人放在对的光线里，再按情绪决定修到什么程度。</p>\n    <div class="slots g3"><div class="slot">人像</div><div class="slot">生活记录</div><div class="slot">环境 · 氛围</div></div>\n  </div>'},
    {'id': 9, 'no': '09', 'grp': 'C', 'title': '图文编辑', 'sub': '拍、写、编一条线走完', 'h1': '图文编辑', 'body': '<p class="lede">用 PS 做图，自己拍、自己写、自己发。园区官网和公众号的宣传物料、活动推文，从选题、拍摄、成图到排版一条线走完。</p>\n  <p class="meta">工具 Photoshop\u3000｜\u3000出口 园区官网 · 公众号推文</p>\n\n  <div class="cat">\n    <div class="cat-h"><i>01</i><h3>做的图</h3></div>\n    <p>推文头图、海报、长图和活动物料。版式、字体、配色自己定，出图直接能发。</p>\n    <div class="slots g3"><div class="slot">推文头图</div><div class="slot">海报</div><div class="slot">长图 / 物料</div></div>\n  </div>\n\n  <div class="cat">\n    <div class="cat-h"><i>02</i><h3>写与发</h3></div>\n    <p>现场自己拍，稿子自己写，排版自己发。选题到成稿一个人走完。</p>\n    <div class="links">\n      <div class="off"><b>许昌大学科技园 · 官网</b><span>链接待补</span></div>\n      <div class="off"><b>青春许昌 · 公众号推文</b><span>链接待补</span></div>\n    </div>\n  </div>'},
]

WINDOWS = {
    1: '<div class="shot"><img src="assets/现场线-体系组合.webp" alt="" style="object-position:center 30%" loading="lazy" decoding="async"></div>',
    2: '<div class="shot"><img src="assets/logowall.webp" alt="" style="object-position:center 50%" loading="lazy" decoding="async"></div>',
    3: '<div class="shot"><img src="assets/mp-window.jpg?v=5" alt="" style="object-position:center 6%" loading="lazy" decoding="async"></div>',
    4: '<div class="shot"><img src="assets/thumb-04.webp" alt="" style="object-position:center 30%" loading="lazy" decoding="async"></div>',
    5: '<div class="shot"><img src="assets/thumb-05.jpg" alt="" style="object-position:center 34%" loading="lazy" decoding="async"></div>',
    6: '<div class="shot"><img src="assets/p4-douyin.webp" alt="" style="object-position:center 50%" loading="lazy" decoding="async"></div>',
    7: '<div class="shot"><img src="assets/p5-photo.webp?v=660" alt="" style="object-position:center 50%" loading="lazy" decoding="async"></div>',
    8: '<div class="shot"><img src="assets/p5-interior.webp?v=659" alt="" style="object-position:center 50%" loading="lazy" decoding="async"></div>',
    9: '<div class="shot"><img src="assets/p5-tools.webp?v=661" alt="" style="object-position:center 50%" loading="lazy" decoding="async"></div>',
}

FIELDS = {
    1: ('交付与文档', '报告 · SOP · 物料'),     2: ('上下文工程', '知识库 · 检索规则'),     3: ('小程序', '云开发 · 权限 · 审批'),
    4: ('视频工程', '代码生成 · 确定性渲染'),     5: ('模型部署', '本地推理 · 长镜头'),     6: ('选题', '采集 · 拆解 · 模板'),
    7: ('影像', '工作纪实 · 人像与日常'),     8: ('空间', '平面 · 效果 · 俯瞰'),     9: ('内容', 'PS · 推文 · 宣传'),
}

def works_section(grp, sid, title, count):
    items = [s for s in SKILLS if s["grp"] == grp]
    bands = ""
    for i, s in enumerate(items):
        fld, dr = FIELDS[s["id"]]
        bands += f"""<a class="band" href="s{s['id']}.html" data-rv style="--d:{i*90}ms">
      {WINDOWS[s['id']]}
      <div class="cap"><span class="no">{s['no']}</span><div><h3>{s['title']}</h3><p class="d">{s['sub']}</p><span class="go">查看 →</span></div></div>
    </a>
  """
    leaves = ''
    if sid == "skills-a":
        leaves = ('<div class="leaf-frame" aria-hidden="true"><div class="leaf-inner">'
                  '<i class="lf lf-tl"></i><i class="lf lf-tr"></i>'
                  '<i class="lf lf-bl"></i><i class="lf lf-br"></i></div></div>')
    elif sid == "skills-b":
        leaves = ('<div class="scene4" aria-hidden="true">'
                  '<img class="sky4" src="assets/synthwave.jpg?v=' + VER + '" alt="">'
                  '<i class="flr4"></i>'
                  '<canvas class="grid4"></canvas></div>')
    elif sid == "skills-c":
        leaves = ('<div class="scene5" aria-hidden="true">'
                  '<i class="space5"></i><i class="forest5"></i><i class="hole5"></i></div>'
                  '<video class="rain5" aria-hidden="true" muted loop autoplay playsinline preload="auto" poster="assets/code-layer-poster.webp"><source src="assets/code-layer.mp4" type="video/mp4"></video>')
    return f"""<section class="works" id="{sid}">{leaves}<div class="wrap">
  <div class="headrow" data-rv><h2>{title}</h2><span>{count}</span></div>
  {bands}
</div></section>"""


def detail_page(s):
    prev = [x for x in SKILLS if x["id"] == s["id"] - 1]
    nxt = [x for x in SKILLS if x["id"] == s["id"] + 1]
    first = min(x["id"] for x in SKILLS)
    corner = f'<a href="s{prev[0]["id"]}.html">{prev[0]["title"]} →</a>' if prev else ''
    n = f'<a href="s{nxt[0]["id"]}.html">{nxt[0]["title"]} →</a>' if nxt else '<a href="index.html#contact">联系 →</a>'
    body_html = s.get("body") or f'<p class="lede">{s["lede"]}</p><p class="meta">{s["meta"]}</p><div class="ev" data-rv>{s["ev"]}</div>'
    cls = " custom" if s.get("body") else ""
    grp_anchor = {"A": "skills-a", "B": "skills-b", "C": "skills-c"}[s["grp"]]
    return f"""<main class="detail"><div class="wrap narrow{cls}">
  <div class="pager pager-top">{corner}</div>
  <p class="kicker">{s['no']}</p>
  <h1>{s.get("h1") or s["title"]}</h1>
  {body_html}
  <div class="pager"><a class="back" href="index.html#{grp_anchor}">← 返回</a>{n}</div>
</div></main>"""


JS = r'''
 
(function () {
  var deck = document.querySelector('.deck');
  var stage = document.querySelector('.stage');
  function set(el, on) {
    if (!el) return;
    if (el.classList.contains('deck')) el.dataset.open = on ? 'true' : 'false';
    else el.classList.toggle('in', on);
  }
  function inView(el) {
    if (!el) return false;
    var r = el.getBoundingClientRect();
    return r.top < window.innerHeight * 0.92 && r.bottom > 0;
  }
  requestAnimationFrame(function () {
    set(deck, inView(deck));
    set(stage, inView(stage));
  });
  if (!('IntersectionObserver' in window)) {
    set(deck, true); set(stage, true);
    document.querySelectorAll('[data-rv]').forEach(function (e) { e.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { set(e.target, e.isIntersecting); });
  }, { threshold: 0.28 });
  if (deck) io.observe(deck);
  if (stage) io.observe(stage);

  var rv = document.querySelectorAll('[data-rv]');
  if (rv.length) {
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); }
        else { e.target.classList.remove('in'); }
      });
    }, { threshold: 0 });
    rv.forEach(function (e) { io2.observe(e); });
  }

   
  var SNAP_T = 0.40;         
  var SNAP_T_BACK = 0.20;    
  var pages = [];
  function buildPages() {
    pages = [];
    document.querySelectorAll('.hero, #intro, .works, footer').forEach(function (el) {
      pages.push(Math.round(el.getBoundingClientRect().top + window.scrollY));
    });
  }
  var settleTimer = null, snapping = false;
  function animateTo(target) {
    var start = window.scrollY;
    var dist = target - start;
    var dur = 300 + Math.min(1, Math.abs(dist) / window.innerHeight) * 1100;  
     
    var amp = Math.min(8, Math.abs(dist) * 0.02) * (dist > 0 ? 1 : -1);
    var root = document.documentElement, prev = root.style.scrollBehavior;
    root.style.scrollBehavior = 'auto';
    snapping = true;
    var t0 = null;
    function step(now) {
      if (t0 === null) t0 = now;
      var k = Math.min(1, (now - t0) / dur);
      var e = 1 - Math.pow(1 - k, 3);             
      var wob = k > 0.84 ? Math.sin(Math.PI * (k - 0.84) / 0.16) * amp : 0;
      window.scrollTo(0, start + dist * e + wob);
      if (k < 1) { requestAnimationFrame(step); }
      else {
        window.scrollTo(0, target);             
        snapping = false;
        root.style.scrollBehavior = prev;
      }
    }
    requestAnimationFrame(step);
  }
  function softSnap() {
    if (snapping) return;
    if (window.innerWidth < 901) return;    
    buildPages();                                  
    var y = window.scrollY, best = null, bd = Infinity;
    for (var i = 0; i < pages.length; i++) {
      var d = Math.abs(y - pages[i]);
      if (d < bd) { bd = d; best = pages[i]; }
    }
    if (best === null || bd < 2) return;
    var limit = (best < y ? SNAP_T_BACK : SNAP_T) * window.innerHeight;
    if (bd > limit) return;
    animateTo(best);
  }
  if (document.querySelector('.hero')) {
    buildPages();
    window.addEventListener('resize', function () { buildPages(); });
    window.addEventListener('load', function () { buildPages(); });
    window.addEventListener('scroll', function () {
      if (snapping) return;
      if (settleTimer) clearTimeout(settleTimer);
      settleTimer = setTimeout(softSnap, 170);
    }, { passive: true });
  }

   
  (function () {
    var b4 = document.getElementById('skills-b');
    if (!b4) return;
    var idle = null;
    function settle() {
      var r = b4.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.55 && r.bottom > window.innerHeight * 0.45) {
        b4.classList.add('settled');
      }
    }
    window.addEventListener('scroll', function () {
      b4.classList.remove('settled');
      if (idle) clearTimeout(idle);
      idle = setTimeout(settle, 500);
    }, { passive: true });
    setTimeout(settle, 500);
  })();

  var intro = document.getElementById('intro');
  var sheet = intro && intro.querySelector('.sheet');
  if (sheet) {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var TABW = 220, TABH = 66;
    var sw = 0, sh = 0, lastE = -1, ticking = false;
    function measure() { sw = sheet.offsetWidth; sh = sheet.offsetHeight; if (sunVal !== null) applySun(sunVal); }
     
    var sunVal = null, sunFrom = 0, sunTo = 0, sunT0 = 0, sunRaf = null, SUN_DUR = 700;
    var S0x = 0, S0y = 0, Px = 0, Py = 0, A0 = 0;
    function easeInOut(k) { return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; }
    function applySun(v) {
      if (!sh) return;
      S0x = sw * 0.955; S0y = sh * 0.085;
      Px = sw * 0.809; Py = sh * 0.191;
      A0 = Math.atan2(Py - S0y, Px - S0x);
      var sy = S0y + (1 - v) * (-0.42 * sh);
      var a = Math.atan2(Py - sy, Px - S0x);
      sheet.style.setProperty('--sxp', (S0x - 150).toFixed(1) + 'px');
      sheet.style.setProperty('--syp', (sy - 150).toFixed(1) + 'px');
      sheet.style.setProperty('--bdy', (sy - S0y).toFixed(1) + 'px');
      sheet.style.setProperty('--tilt', ((a - A0) * 180 / Math.PI).toFixed(2) + 'deg');
      sheet.style.setProperty('--s', v.toFixed(3));
    }
    function sunStep(now) {
      var k = Math.min(1, (now - sunT0) / SUN_DUR);
      sunVal = sunFrom + (sunTo - sunFrom) * easeInOut(k);
      applySun(sunVal);
      sunRaf = k < 1 ? requestAnimationFrame(sunStep) : null;
    }
    function setSunTarget(t) {
      if (sunVal !== null && Math.abs(t - sunTo) < 0.0005) return;
      sunFrom = sunVal === null ? t : sunVal;
      sunTo = t;
      sunT0 = performance.now();
      if (sunFrom === sunTo) { sunVal = sunTo; applySun(sunVal); return; }
      if (sunRaf === null) sunRaf = requestAnimationFrame(sunStep);
    }

    function paint() {
      ticking = false;
      var r = intro.getBoundingClientRect();
      var vh = window.innerHeight || 1;
      var u = (vh - r.top) / vh;                  
      var t = (u - 0.20) / 0.58;
      t = t < 0 ? 0 : t > 1 ? 1 : t;                  
      var e = reduce ? 1 : t * t * (3 - 2 * t);   
      document.documentElement.classList.toggle('onlight', r.top <= 26 && r.bottom >= 70);
      if (Math.abs(e - lastE) < 0.004) return;    
      lastE = e;
      if (!sw) measure();
       
      var ew = 1 - Math.pow(1 - e, 2.5);
      var cx = Math.max(0, (sw - TABW) / 2) * (1 - ew);
      var cy = Math.max(0, sh - TABH) * (1 - e);
      sheet.style.setProperty('--cx', cx.toFixed(1) + 'px');
      sheet.style.setProperty('--cy', cy.toFixed(1) + 'px');
      sheet.style.setProperty('--r', (38 * Math.pow(1 - e, 1.5)).toFixed(1) + 'px');
       
      sheet.style.setProperty('--pap', (0.45 + 0.55 * e).toFixed(3));
       
      sheet.style.setProperty('--tm', ((1 - e) * 26).toFixed(1) + 'px');
      sheet.style.setProperty('--fh', Math.min(cy, 170).toFixed(1) + 'px');
      sheet.style.setProperty('--fbo', Math.max(0, 1 - e * 1.15).toFixed(3));
       
      sheet.style.setProperty('--c', Math.max(0, (e - 0.78) / 0.22).toFixed(3));
      sheet.style.setProperty('--t', Math.max(0, 1 - e * 2.2).toFixed(3));
       
      setSunTarget(Math.max(0, Math.min(1, (e - 0.30) / 0.70)));
    }
    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(paint);
    }
    measure();
    paint();
    window.addEventListener('load', function () { measure(); paint(); });
    window.addEventListener('resize', function () { measure(); onScroll(); });
    window.addEventListener('scroll', onScroll, { passive: true });
  }
})();

/* 画带悬停：进入时打一次扫光，动画跑完就摘掉类；鼠标离开不会回扫。 */
(function () {
  var bands = document.querySelectorAll('.band');
  for (var i = 0; i < bands.length; i++) {
    (function (el) {
      el.addEventListener('pointerenter', function () {
        if (el.classList.contains('lit')) return;
        el.classList.add('lit');
      });
      el.addEventListener('animationend', function (e) {
        if (e.animationName === 'hxSweep') el.classList.remove('lit');
      });
    })(bands[i]);
  }
})();

/* 光场：滚动视差、指针光晕、分区调温。只写 CSS 变量，不碰布局。 */
(function () {
  var amb = document.querySelector('.amb');
  if (!amb) return;
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function parallax() {
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    amb.style.setProperty('--ay1', (-y * 0.045).toFixed(1) + 'px');
    amb.style.setProperty('--ay2', (y * 0.032).toFixed(1) + 'px');
    amb.style.setProperty('--ay3', (-y * 0.078).toFixed(1) + 'px');
    amb.style.setProperty('--bx', (y * 0.022).toFixed(1) + 'px');

    var secs = document.querySelectorAll('section[id], footer[id]');
    var mid = window.innerHeight * 0.45, tag = '';
    for (var i = 0; i < secs.length; i++) {
      var r = secs[i].getBoundingClientRect();
      if (r.top <= mid && r.bottom >= mid) {
        var id = secs[i].id;
        tag = id.indexOf('skills-a') === 0 ? 'a' : id.indexOf('skills-b') === 0 ? 'b' : id.indexOf('skills-c') === 0 ? 'c' :
              (id.indexOf('contact') === 0 ? 'foot' : '');
        break;
      }
    }
    if (root.getAttribute('data-sec') !== tag) root.setAttribute('data-sec', tag);
  }
  window.addEventListener('scroll', parallax, { passive: true });
  var hero = document.getElementById('top');
  var sweepHost = document.querySelector('.hero .sweep');
  function sweep() {
    if (!sweepHost) return;
    var vh = window.innerHeight || 1;
    var p = Math.min(1, Math.max(0, (window.pageYOffset || 0) / vh));
    sweepHost.style.setProperty('--sx', (-34 + p * 66).toFixed(1) + '%');
  }
  window.addEventListener('scroll', sweep, { passive: true });
  sweep();
  window.addEventListener('resize', parallax, { passive: true });
  parallax();

  if (reduce) return;
  var mx = window.innerWidth * 0.5, my = window.innerHeight * 0.35;
  var ix = mx, iy = my, live = false;
  window.addEventListener('pointermove', function (e) {
    mx = e.clientX; my = e.clientY;
    if (!live) { live = true; requestAnimationFrame(step); }
  }, { passive: true });
  function step() {
    ix += (mx - ix) * 0.09;
    iy += (my - iy) * 0.09;
    amb.style.setProperty('--gx', ix.toFixed(1) + 'px');
    amb.style.setProperty('--gy', iy.toFixed(1) + 'px');
    if (Math.abs(mx - ix) > 0.4 || Math.abs(my - iy) > 0.4) requestAnimationFrame(step);
    else live = false;
  }
})();




/* v500 第 3 页叶丛入场 */
(function () {
  var page = document.getElementById('skills-a');
  if (!page) return;
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    page.classList.add('leaf-in'); return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.intersectionRatio >= 0.5) { page.classList.add('leaf-in'); }
      else if (e.intersectionRatio <= 0.04) { page.classList.remove('leaf-in'); }
    });
  }, { threshold: [0, 0.04, 0.5, 0.75] });
  io.observe(page);
})();


/* v635 第 3 页叶丛：鼠标反向视差 */
(function () {
  var page = document.getElementById('skills-a');
  if (!page) return;
  var frame = page.querySelector('.leaf-inner');
  if (!frame) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (window.matchMedia && window.matchMedia('(hover:none)').matches) return;
  var R = Math.min(14, window.innerWidth * 0.012), tx = 0, ty = 0, idle = null, steady = false, inView = false;
  function view() {
    var r = page.getBoundingClientRect();
    inView = r.top < window.innerHeight * 0.75 && r.bottom > window.innerHeight * 0.25;
  }
  function arm() { steady = false; if (idle) clearTimeout(idle); idle = setTimeout(function () { steady = true; }, 700); }
  window.addEventListener('scroll', function () { view(); arm(); }, { passive: true });
  window.addEventListener('resize', view);
  window.addEventListener('mousemove', function (e) {
    if (!steady || !inView) return;
    var nx = (e.clientX / window.innerWidth - 0.5) * 2;
    var ny = (e.clientY / window.innerHeight - 0.5) * 2;
    tx = -nx * R; ty = -ny * R * 0.6;
    frame.style.setProperty('--lfx', tx.toFixed(1) + 'px');
    frame.style.setProperty('--lfy', ty.toFixed(1) + 'px');
  }, { passive: true });
  view(); arm();
})();


/* v781 第 4 页：合成波网格（干净透视 + 鼠标涟漪；数值跟 preview/p4-tuner-shot.png 对齐） */
(function () {
  var sec = document.getElementById('skills-b');
  if (!sec) return;
  var cv = sec.querySelector('.grid4');
  if (!cv) return;
  var ctx = cv.getContext('2d');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W = 0, H = 0, DPR = 1, t = 0, raf = 0, visible = false, lastT = 0;
  var ptr = { x: -9e4, y: -9e4, on: false };
  var ROWS = 13, COLS = 16, FADE = 2.7, NEAR = 0.96;
  var FAR = [128, 244, 255], HOT = [255, 82, 182];

  function fit() {
    DPR = Math.min(2, window.devicePixelRatio || 1);
    var r = cv.getBoundingClientRect();
    W = Math.max(1, Math.round(r.width));
    H = Math.max(1, Math.round(r.height));
    cv.width = Math.round(W * DPR);
    cv.height = Math.round(H * DPR);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  }

  function mix(f) {
    if (f < 0) f = 0; else if (f > 1) f = 1;
    return 'rgba(' + Math.round(FAR[0] + (HOT[0] - FAR[0]) * f) + ','
      + Math.round(FAR[1] + (HOT[1] - FAR[1]) * f) + ','
      + Math.round(FAR[2] + (HOT[2] - FAR[2]) * f) + ',';
  }

  /* 鼠标处的局部涟漪：高斯包络，半径外为 0，所以线条平时保持干净 */
  var RIP = 300, AMP = 13;
  function wave(x, y, near) {
    if (!ptr.on) return 0;
    var dx = x - ptr.x, dy = y - ptr.y;
    var d = Math.sqrt(dx * dx + dy * dy);
    if (d > RIP * 1.8) return 0;
    return Math.sin(d * 0.045 - t * 4.4) * AMP * near * Math.exp(-(d * d) / (RIP * RIP));
  }

  function stroke(pts, w, a, c) {
    ctx.beginPath();
    for (var i = 0; i < pts.length; i++) {
      if (i) ctx.lineTo(pts[i][0], pts[i][1]);
      else ctx.moveTo(pts[i][0], pts[i][1]);
    }
    ctx.strokeStyle = c + (a * 0.2).toFixed(3) + ')';   // 外发光
    ctx.lineWidth = w * 3.2;
    ctx.stroke();
    ctx.strokeStyle = c + a.toFixed(3) + ')';
    ctx.lineWidth = w;
    ctx.stroke();
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    // 横线：f^FADE 分配行距，远密近疏
    var step = Math.max(16, W / 150);
    for (var k = 0; k <= ROWS; k++) {
      var f = k / ROWS;
      var y = Math.pow(f, FADE) * H;
      var pts = [];
      for (var x = 0; x <= W + step; x += step) pts.push([x, y + wave(x, y, 0.25 + 0.75 * f)]);
      stroke(pts, 0.8 + 2.1 * f, 0.045 + NEAR * Math.pow(f, 1.5), mix(Math.pow(f, .9)));
    }

    // 竖线：消失点在正中，直线放射
    var cx = W / 2;
    for (var c = -COLS; c <= COLS; c++) {
      var xh = cx + c * W * 0.007;
      var xb = cx + c * W * 0.055;
      var steps = 14, pts2 = [];
      for (var j = 0; j <= steps; j++) {
        var q = j / steps;
        var yy = Math.pow(q, FADE) * H;
        var xx = xh + (xb - xh) * q;
        pts2.push([xx + wave(xx, yy, 0.25 + 0.75 * q), yy]);
      }
      stroke(pts2, 1.7, 0.05 + NEAR * 0.62, mix(0.6));
    }
  }

  function loop(now) {
    raf = requestAnimationFrame(loop);
    if (now - lastT < 32) return;          // 约 30fps
    lastT = now;
    t += 1 / 30;
    draw();
  }
  function start() { if (!raf && visible && !reduce) { lastT = 0; raf = requestAnimationFrame(loop); } }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; } }

  function onPointer(e) {
    var r = cv.getBoundingClientRect();
    ptr.x = e.clientX - r.left;
    ptr.y = e.clientY - r.top;
    ptr.on = ptr.y > -40 && ptr.x > -40 && ptr.x < W + 40;
    if (ptr.on) start();
  }

  fit();
  draw();
  window.addEventListener('resize', function () { fit(); draw(); });
  sec.addEventListener('pointermove', onPointer, { passive: true });
  sec.addEventListener('pointerleave', function () { ptr.on = false; draw(); });

  /* 用滚动位置判断是否在视口里，比 IntersectionObserver 稳 */
  function inView() {
    var r = sec.getBoundingClientRect();
    return r.bottom > -80 && r.top < window.innerHeight + 80;
  }
  function syncVisible() {
    var v = inView();
    if (v === visible) return;
    visible = v;
    sec.classList.toggle('scene-in', v);
    if (v) { fit(); draw(); start(); } else { stop(); }
  }
  window.addEventListener('scroll', syncVisible, { passive: true });
  window.addEventListener('resize', syncVisible, { passive: true });
  visible = false;
  syncVisible();
})();


/* v681 第 5 页：蓝调森林，手电筒照开一块露出底下的代码雨 */
(function () {
  var sec = document.getElementById('skills-c');
  if (!sec) return;
  var forest = sec.querySelector('.forest5');
  var holeEl = sec.querySelector('.hole5');
  var cv = sec.querySelector('.rain5');
  if (!forest || !cv) return;
  var ISVIDEO = cv.tagName === 'VIDEO';

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ctx = ISVIDEO ? null : cv.getContext('2d');
  var W = 0, H = 0, SW = 0, SH = 0, S = 0, DPR = 1, FS = 10, chars = [], n = 0, visible = false, raf = 0, sraf = 0, lastT = 0, T = 0;
  var GLYPH = 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789';

  /* 光斑：把手电筒的位置与半径写进 CSS 变量，遮罩跟着走 */
  var R = 300, gx = 0, gy = 0, cx = 0, cy = 0, cr = 0, tr = 0, ready = false, pr = 0;

  function paint() {
    var rr = Math.max(1, cr);
    sec.style.setProperty('--gx', cx.toFixed(1) + 'px');
    sec.style.setProperty('--gy', cy.toFixed(1) + 'px');
    sec.style.setProperty('--spot-r', rr.toFixed(1) + 'px');
    sec.style.setProperty('--spot-a', Math.min(1, cr / Math.max(1, R) * 1.6).toFixed(3));
    var sc = Math.max(0, cr / Math.max(1, R)).toFixed(3);
    if (!ISVIDEO) cv.style.transform = 'translate3d(' + Math.round(cx - W / 2) + 'px,' + Math.round(cy - H / 2) + 'px,0) scale(' + sc + ')';
    if (holeEl) {
      var hs = holeEl.offsetWidth || 300;
      holeEl.style.transform = 'translate3d(' + Math.round(cx - hs / 2) + 'px,' + Math.round(cy - hs / 2) + 'px,0) scale(' + sc + ')';
    }
  }

  function tick() {
    cx += (gx - cx) * 0.12;
    cy += (gy - cy) * 0.12;
    cr += (tr - cr) * 0.11;
    paint();
    if (Math.abs(tr - cr) > 0.4 || Math.abs(gx - cx) > 0.4 || Math.abs(gy - cy) > 0.4) {
      sraf = requestAnimationFrame(tick);
    } else { sraf = 0; paint(); }
  }
  function kick() { if (!sraf) sraf = requestAnimationFrame(tick); }

  function fitSpot() {
    var r = sec.getBoundingClientRect();
    R = Math.max(60, Math.min(130, Math.min(r.width, r.height) * 0.102));
    if (pr) tr = R;
    pr = R;
  }

  /* 像素级分区：assets/regions.png 的 R 通道，0 天空 / 128 森林 / 255 前景树 */
  var IW = 1200, IH = 675, tierData = null, tsc = 1, tox = 0, toy = 0;
  (function () {
    var im = new Image();
    im.onload = function () {
      var c2 = document.createElement('canvas');
      c2.width = IW; c2.height = IH;
      var x2 = c2.getContext('2d');
      x2.drawImage(im, 0, 0, IW, IH);
      try { tierData = x2.getImageData(0, 0, IW, IH).data; } catch (e) { tierData = null; }
      buildColumns();
    };
    im.src = 'assets/regions.png?v=755';   /* 图也要带版本，不然吃缓存 */
  })();

  function fitTier() {
    tsc = Math.max(SW / IW, SH / IH);
    tox = (SW - IW * tsc) / 2;
    toy = (SH - IH * tsc) * 0.62;
  }
  function tierAt(x, y) {
    if (!tierData) return 1;
    var ix = ((x - tox) / tsc) | 0, iy = ((y - toy) / tsc) | 0;
    if (ix < 0 || iy < 0 || ix >= IW || iy >= IH) return 0;
    var v = tierData[(iy * IW + ix) * 4];
    return v > 200 ? 2 : (v > 60 ? 1 : 0);
  }

  /* 画布尺寸 + 每列一股流 */
  var fitTries = 0;
  function fit() {
    var r = cv.getBoundingClientRect();
    if ((r.width < 10 || r.height < 10) && fitTries < 60) {   /* 还没布局出来，下一帧再试 */
      fitTries++;
      requestAnimationFrame(fit);
      return;
    }
    fitTries = 0;
    SW = Math.max(1, Math.round(r.width));
    SH = Math.max(1, Math.round(r.height));
    fitSpot();                                    /* 先定 R，再算洞的直径 */
    S = Math.round(R * 2 + 44);                    /* 画布只做手电筒那么大一块，合成便宜 */
    cv.style.setProperty('--rain-s', S + 'px');
    if (holeEl) holeEl.style.setProperty('--hole-s', S + 'px');
    if (ISVIDEO) return;                        /* 视频模式不用画布 */
    W = S; H = S;
    DPR = Math.min(2, window.devicePixelRatio || 1);
    if (W * H * DPR * DPR > 900000) DPR = Math.sqrt(900000 / (W * H));
    cv.width = Math.round(W * DPR);
    cv.height = Math.round(H * DPR);
    ctx.font = FS + 'px ui-monospace,Menlo,Consolas,monospace';
    ctx.textBaseline = 'top';
    n = Math.ceil(SW / FS) + 1;
    fitTier();
    buildColumns();
    chars = [];
    for (var i = 0; i < n; i++) {
      var ch = {
        y: Math.random() * (SH / FS + 30) - 15,
        v: 0.55 + Math.random() * 0.95,
        len: 24,
        dir: (i % 3 === 0) ? -1 : 1,
        glyphs: null, strip: null
      };
      newGlyphs(ch);
      chars.push(ch);
    }
  }

  /* 每列一条离屏条带：一次画好，每帧只贴图。之前每帧几千次 fillText，这是卡的主因 */
  var SEAM = 2;
  var colTier = null, seamRows = null, rows = 0;
  var GLYPH_SEL = 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789';

  function buildColumns() {
    if (!tierData || !n) { colTier = null; seamRows = null; return; }
    rows = Math.ceil(SH / FS) + 2;
    colTier = new Array(n); seamRows = new Array(n);
    for (var i = 0; i < n; i++) {
      var t = new Uint8Array(rows), sr = [];
      for (var r = 0; r < rows; r++) t[r] = tierAt(i * FS, r * FS);
      for (var r2 = 1; r2 < rows; r2++) if (t[r2] !== t[r2 - 1]) sr.push(r2);
      colTier[i] = t; seamRows[i] = sr;
    }
  }

  function makeStrip(c) {
    var pad = 4, w = FS + pad * 2, h = (c.len + 1) * FS + pad * 2;
    var cv2 = document.createElement('canvas');
    cv2.width = w; cv2.height = h;
    var g = cv2.getContext('2d');
    g.font = FS + 'px ui-monospace,Menlo,Consolas,monospace';
    g.textBaseline = 'top';
    for (var k = 0; k <= c.len; k++) {
      var y = c.dir > 0 ? (c.len - k) * FS + pad : k * FS + pad;   /* k=0 是头 */
      if (k === 0) {
        g.save();
        g.shadowColor = 'rgba(120,255,170,.95)';
        g.shadowBlur = 12;
        g.fillStyle = 'rgba(240,255,246,.97)';
        g.fillText(c.glyphs[0], pad, y);
        g.restore();
      } else {
        var a = (1 - k / (c.len + 1)) * 0.85;
        g.globalAlpha = a < 0.06 ? 0.06 : a;
        g.fillStyle = '#40f484';
        g.fillText(c.glyphs[k], pad, y);
      }
    }
    c.strip = cv2;
  }

  function newGlyphs(c) {
    c.len = 24 + ((Math.random() * 32) | 0);
    var g = [];
    for (var k = 0; k <= c.len; k++) g.push(GLYPH_SEL.charAt((Math.random() * GLYPH_SEL.length) | 0));
    c.glyphs = g;
    c.strip = null;
    makeStrip(c);
  }

  function draw() {
    var offX = Math.round(cx - W / 2), offY = Math.round(cy - H / 2);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    ctx.globalCompositeOperation = 'source-over';
    ctx.clearRect(0, 0, W, H);
    if (!colTier) return;
    ctx.setTransform(DPR, 0, 0, DPR, -offX * DPR, -offY * DPR);
    var i0 = Math.max(0, Math.floor((offX - FS) / FS));
    var i1 = Math.min(n - 1, Math.ceil((offX + W + FS) / FS));
    for (var i = i0; i <= i1; i++) {
      var c = chars[i];
      if (!c.strip) makeStrip(c);
      var dir = c.dir, y = c.y * FS;
      ctx.drawImage(c.strip, i * FS - 4, dir > 0 ? y - c.len * FS - 4 : y - 4);
      c.y += c.v * 0.55 * dir;
      if ((dir > 0 && y > SH + FS * 8) || (dir < 0 && y < -FS * 8)) {
        c.y = dir > 0 ? -FS * 8 : SH / FS + 8;
        newGlyphs(c);
      }
    }
    /* 色块交界擦出 2.5px 窄缝，露出底下的深色网格 */
    ctx.save();
    ctx.globalCompositeOperation = 'destination-out';
    ctx.fillStyle = '#000';
    for (var ci = i0; ci <= i1; ci++) {
      var sr2 = seamRows[ci];
      for (var s = 0; s < sr2.length; s++) ctx.fillRect(ci * FS, sr2[s] * FS - 1.2, FS, 2.5);
    }
    ctx.restore();
  }


  function move(e) {
    var r = sec.getBoundingClientRect();
    gx = e.clientX - r.left;
    gy = e.clientY - r.top;
    if (!ready) { cx = gx; cy = gy; ready = true; }
    var t = e.target;
    tr = (t && t.closest && t.closest('.band')) ? 0 : R;
    kick();
  }

  fit();
  fitSpot();
  if (reduce) { if (cv.pause) cv.pause(); return; }
  /* 初始给一个居中的洞，避免变量为 0 时遮罩塌掉 */
  if (ISVIDEO) { cx = gx = SW / 2; cy = gy = SH / 2; cr = tr = R; paint(); }

  /* 视频模式：代码层不再用 canvas 画，只跑手电筒定位 */
  if (ISVIDEO) {
    sec.addEventListener('pointermove', move, { passive: true });
    sec.addEventListener('pointerdown', move, { passive: true });
    sec.addEventListener('pointerleave', function () { tr = 0; kick(); });
    window.addEventListener('resize', function () { fitSpot(); });
    var pl = cv.play && cv.play();
    if (pl && pl.catch) pl.catch(function () {});
    kick();
    return;
  }

  sec.addEventListener('pointermove', move, { passive: true });
  sec.addEventListener('pointerdown', move, { passive: true });
  sec.addEventListener('pointerleave', function () { tr = 0; kick(); });
  window.addEventListener('resize', function () { fit(); fitSpot(); });

  var rainRaf = 0, lastRain = 0;
  function rainLoop(now) {
    rainRaf = requestAnimationFrame(rainLoop);
    if (!visible) return;
    if (now - lastRain < 32) return;      /* 约 30fps */
    lastRain = now;
    draw();
  }
  function inView() {
    var r = sec.getBoundingClientRect();
    return r.bottom > -40 && r.top < window.innerHeight + 40;
  }
  function syncVisible() {
    var v = inView();
    if (v === visible) return;
    visible = v;
    if (v) { fit(); fitSpot(); } else { tr = 0; kick(); }
  }
  window.addEventListener('scroll', syncVisible, { passive: true });
  window.addEventListener('resize', syncVisible, { passive: true });
  syncVisible();
  rainRaf = requestAnimationFrame(rainLoop);
})();
'''

index_body = HERO + INTRO + works_section("A", "skills-a", "交付与工具", "01 — 03") \
           + works_section("B", "skills-b", "视频生产", "04 — 06") \
           + works_section("C", "skills-c", "影像与设计", "07 — 09") + FOOT

HTML_HEAD = """<!doctype html>
<html lang="zh-CN"{snap}><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<script>document.documentElement.className+=" js"</script><link rel="stylesheet" href="style.css?v={cssv}"><script src="script.js?v={jsv}" defer></script></head>
<body><div class="amb" aria-hidden="true"><i class="l-cool"></i><i class="l-warm"></i><i class="l-beams"></i><i class="l-rose"></i><i class="l-sun"></i><i class="l-cursor"></i></div>{body}</body></html>"""

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "style.css"), "w", encoding="utf-8") as f:
    f.write(CSS)
with open(os.path.join(OUT, "script.js"), "w", encoding="utf-8") as f:
    f.write(JS.replace("regions.png?v=755", "regions.png?v=" + VER))
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(HTML_HEAD.format(snap=' class="snap"', title="张志浩 · 作品集", body=NAV + index_body, cssv=VER, jsv=VER))
print("wrote index.html")

for s in SKILLS:
    with open(os.path.join(OUT, f"s{s['id']}.html"), "w", encoding="utf-8") as f:
        f.write(HTML_HEAD.format(snap="", title=f"{s['title']} · 张志浩", body=detail_page(s), cssv=VER, jsv=VER))
    print("wrote", f"s{s['id']}.html")

