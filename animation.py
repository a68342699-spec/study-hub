"""Full-screen launch animation, made with CSS only. It fades out by itself."""
import random


def launch_animation():
    rng = random.Random(7)
    colors = ["#ff4b4b", "#ffd166", "#06d6a0", "#4da3ff", "#c77dff"]
    confetti_css = "".join(
        f".lx-c:nth-child({i}){{left:{rng.uniform(0, 100):.1f}%;background:{rng.choice(colors)};"
        f"animation-delay:{3 + rng.uniform(0, 0.9):.2f}s;animation-duration:{rng.uniform(1.4, 2.4):.2f}s}}"
        for i in range(1, 61)
    )
    lines_css = "".join(
        f".lx-l:nth-child({i}){{top:{rng.uniform(3, 97):.1f}%;width:{rng.uniform(15, 45):.0f}vw;"
        f"animation-delay:{rng.uniform(0, 0.6):.2f}s;animation-duration:{rng.uniform(0.35, 0.8):.2f}s}}"
        for i in range(1, 25)
    )
    return f"""
<style>
.lx {{ position:fixed; inset:0; z-index:9999999; overflow:hidden; pointer-events:none;
  background:radial-gradient(circle at center,#3b1470 0%,#12082b 55%,#05030d 100%);
  animation:lx-out .7s ease-in 5.3s forwards; }}
.lx-l {{ position:absolute; left:0; height:3px; border-radius:3px; opacity:.6;
  background:linear-gradient(90deg,#4da3ff,transparent); transform:translateX(110vw);
  animation:lx-line .6s linear infinite; }}
.lx-n {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center;
  font:900 italic min(38vh,38vw)/1 Arial Black,Arial,sans-serif; color:#fff; opacity:0;
  text-shadow:0 0 30px #ff4b4b,0 0 90px #c77dff; animation:lx-pop 1s ease-out both; }}
.lx-n2 {{ animation-delay:1s; }} .lx-n3 {{ animation-delay:2s; }}
.lx-go {{ font-size:min(26vh,20vw); color:#ffd166; animation:lx-go 2.4s ease-out 3s both; }}
.lx-car {{ position:absolute; bottom:12vh; left:0; font-size:min(26vh,26vw); line-height:1; white-space:nowrap;
  transform:translateX(-120%); animation:lx-drive 1.9s cubic-bezier(.5,0,.7,1) 3s both; }}
.lx-car span {{ display:inline-block; }}
.lx-body {{ transform:scaleX(-1); }}
.lx-fire {{ transform:rotate(-90deg); font-size:.6em; }}
.lx-c {{ position:absolute; top:-5vh; width:10px; height:18px; opacity:0;
  animation:lx-fall 2s linear both; }}
{confetti_css}{lines_css}
@keyframes lx-line {{ from {{transform:translateX(110vw)}} to {{transform:translateX(-60vw)}} }}
@keyframes lx-pop {{ 0% {{opacity:0;transform:scale(3)}} 25% {{opacity:1;transform:scale(1)}}
  75% {{opacity:1;transform:scale(.95)}} 100% {{opacity:0;transform:scale(.3)}} }}
@keyframes lx-go {{ 0% {{opacity:0;transform:scale(.2) rotate(-12deg)}} 20% {{opacity:1;transform:scale(1.15) rotate(3deg)}}
  30%,100% {{opacity:1;transform:scale(1)}} }}
@keyframes lx-drive {{ from {{transform:translateX(-120%)}} to {{transform:translateX(120vw)}} }}
@keyframes lx-fall {{ 0% {{opacity:1;transform:translateY(0) rotate(0)}} 100% {{opacity:1;transform:translateY(115vh) rotate(900deg)}} }}
@keyframes lx-out {{ to {{opacity:0;visibility:hidden}} }}
@media (prefers-reduced-motion:reduce) {{ .lx {{display:none}} }}
</style>
<div class="lx" aria-hidden="true">
  <div>{'<div class="lx-l"></div>' * 24}</div>
  <div>{'<div class="lx-c"></div>' * 60}</div>
  <div class="lx-n">3</div><div class="lx-n lx-n2">2</div><div class="lx-n lx-n3">1</div>
  <div class="lx-n lx-go">GO!</div>
  <div class="lx-car"><span class="lx-fire">🔥</span><span class="lx-body">🏎️</span></div>
</div>
"""
