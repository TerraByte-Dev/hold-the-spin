'use strict';
// The line ramp and orbit have separate clocks. A manual hold changes only the first one.
const secondsPerTurn = 8, quiet = 5.75, build = 22.5;
const $ = q => document.querySelector(q);
const canvas = $('canvas'), ctx = canvas.getContext('2d'), bar = $('#line');
const clamp = n => Math.min(1, Math.max(0,n));
const unpack = txt => new Int16Array(Uint8Array.from(atob(txt), x => x.charCodeAt(0)).buffer);
const wires = Float32Array.from(unpack(model.wires), (v,i) => v/(i%11<6 ? 8 : 10000));
const edges = unpack(model.frames), offsets = [];
for(let j=0;j<edges.length;){
  offsets.push(j);
  for(let count=edges[j++]; count>0; count--) j+=2+2*edges[j];
}
let hint=0;
let phase=0, elapsed=0, value=0, speed=1, state='run', dragging=null;
let running=!matchMedia('(prefers-reduced-motion: reduce)').matches;
let last=performance.now(), lastFrame=-1, lastValue=-1;
const ct=Math.cos(model.tilt),st=Math.sin(model.tilt);
function render(){
  const frame=Math.round(phase*480)%480;
  if(lastFrame===frame && lastValue===value) return;
  lastFrame=frame;lastValue=value;
  const a=model.angle+Math.PI*2*frame/480, c=Math.cos(a), s=Math.sin(a);
  const w=canvas.width,h=canvas.height,scale=Math.min(w,h)/1045;
  ctx.setTransform(1,0,0,1,0,0);
  ctx.clearRect(0,0,w,h);
  ctx.setTransform(scale,0,0,scale,w/2,h/2);
  ctx.lineCap='round';ctx.lineJoin='round';
  // Accumulate adjacent segments with similar stroke weights. Neither face is depth culled.
  let key=-1, ex=0,ey=0;
  function trace(x,y,u,v,r,alpha,ink){
    if(alpha<.013) return;
    const thick=Math.max(1,Math.round(4*r)), op=Math.round(32*alpha);
    const style=thick*128+op*2+ink;
    if(style!==key){
      if(key!==-1)ctx.stroke();
      ctx.beginPath();ctx.lineWidth=thick*.5;ctx.strokeStyle=ink?model.accent:model.white;
      ctx.globalAlpha=Math.min(1,op/32);key=style;ctx.moveTo(x,y);
    }else if(x!==ex||y!==ey)ctx.moveTo(x,y);
    ctx.lineTo(u,v);ex=u;ey=v;
  }
  for(let i=0;i<wires.length;i+=11){
    if(wires[i+9]>=value)continue;
    const q=clamp((value-wires[i+9])/wires[i+10]);
    const x=wires[i],y=wires[i+1],z=wires[i+2],u=wires[i+3],v=wires[i+4],b=wires[i+5];
    // Orthographic depth has no effect on the path. The hint varies only luminance.
    const depth=((z*c-x*s)*ct+y*st);
    const bright=hint ? .11+.89*clamp(.46+hint*depth/118) : 1;
    trace(x*c+z*s,y*ct-(z*c-x*s)*st,u*c+b*s,v*ct-(b*c-u*s)*st,
          wires[i+6],bright*wires[i+8]*q*q*(3-2*q),wires[i+7]);
  }
  let j=offsets[frame];
  for(let count=edges[j++];count>0;count--){
    const n=edges[j++],r=edges[j++];
    let x=edges[j+2*n-2]/4, y=edges[j+2*n-1]/4;
    for(let i=0;i<n;i++){
      const u=edges[j++]/4,v=edges[j++]/4;
      const mask=r===185?.88*clamp((y-145)/52):r<0?clamp((y+121)/27):1;
      trace(x,y,u,v,Math.abs(r)*.01,mask*(hint?.52:1),0);x=u;y=v;
    }
  }
  if(key!==-1)ctx.stroke();
  if(value!==Number(bar.dataset.fraction)){
    $('#progress').setAttribute('stroke-dasharray',Math.round(1000*value)+' 1000');
    $('#orb').setAttribute('transform','rotate('+(360*value)+' 300 300)');
    bar.dataset.fraction=String(value);
  }
  const label=Math.round(value*100)+'%';
  if($('#percent').textContent!==label)$('#percent').textContent=label;
  bar.value=Math.round(value*1000);
  bar.style.setProperty('--fill',value*100+'%');
  const stage=state==='hold'?'Held':state==='manual'?'Manual':elapsed<quiet?'Find the spin':value===1?'Full detail':'Building';
  if($('#mode').textContent!==stage)$('#mode').textContent=stage;
}
function resize(){
  const dpr=Math.min(3,Math.max(devicePixelRatio,2.5));
  canvas.width=Math.round(canvas.clientWidth*dpr);canvas.height=Math.round(canvas.clientHeight*dpr);
  lastFrame=-1;render();
}
new ResizeObserver(resize).observe($('#stage'));
function tick(t){
  const dt=Math.max(0,Math.min(.12,(t-last)/1000))*speed;last=t;
  if(running&&!dragging&&!document.hidden){
    phase=(phase+dt/secondsPerTurn)%1;
    if(state==='run'){
      elapsed+=dt;value=clamp((elapsed-quiet)/build);
      if(value===1){$('#note').textContent='Full detail. Can you switch it back?';$('#hold').textContent='Try again';state='done'}
    }
    render();
  }
  requestAnimationFrame(tick);
}
function play(on){
  running=on;
  $('#play').setAttribute('aria-label',on?'Pause rotation':'Play rotation');
  $('#play path').setAttribute('d',on?'M5 4h3v12H5z M12 4h3v12h-3z':'M5 3l12 7-12 7z');
}
function reset(){
  depthHint(0);phase=elapsed=value=0;state='run';lastFrame=-1;
  $('#hold').textContent='I lost it';$('#note').textContent='Tap “I lost it” when the spin flips back.';
  play(true);render();
}
$('#reset').onclick=reset;$('#play').onclick=()=>play(!running);
$('#speed').onclick=()=>{
  speed=speed===1 ? .5 : speed===.5 ? .25 : 1;
  $('#speed').textContent=speed+'×';
};
$('#hold').onclick=()=>{
  if(state!=='run')return reset();
  state='hold';lastFrame=-1;
  $('#hold').textContent='Try again';
  $('#note').textContent='Held to '+Math.round(value*100)+'% detail. Drag the slider to practice.';
  render();
};
bar.oninput=()=>{
  state='manual';value=bar.valueAsNumber/1000;lastFrame=-1;
  $('#hold').textContent='Try again';$('#note').textContent='Detail locked. Drag the drawing to turn it by hand.';
  render();
};
canvas.onpointerdown=e=>{
  if(!e.isPrimary)return;
  canvas.setPointerCapture(e.pointerId);dragging={x:e.clientX,p:phase};
};
canvas.onpointermove=e=>{
  if(!dragging||!e.isPrimary)return;
  phase=((dragging.p+(e.clientX-dragging.x)/canvas.clientWidth)%1+1)%1;render();
};
canvas.onlostpointercapture=()=>dragging=null;
$('#copy').onclick=async()=>{
  const field=$('#prompt');
  try{await navigator.clipboard.writeText(field.value);$('#feedback').textContent='Prompt copied.'}
  catch{field.focus();field.select();$('#feedback').textContent='Selected. Use Copy on your device.'}
};


function depthHint(v){
  hint=v;
  for(const b of document.querySelectorAll('[data-depth]'))b.setAttribute('aria-pressed',Number(b.dataset.depth)===v?'true':'false');
  lastFrame=-1;render();
}
for(const b of document.querySelectorAll('[data-depth]'))b.onclick=()=>depthHint(Number(b.dataset.depth));
canvas.onkeydown=e=>{
  if(e.key!=='ArrowLeft' && e.key!=='ArrowRight')return;
  e.preventDefault();play(false);phase=(phase+(e.key==='ArrowLeft'?-4:4)/480+1)%1;render();
};
const route=document.documentElement.dataset.animal==='car'?'/spin/car/':'/spin/';
const rates=[1,.5,.25];
const received=/^#d=(\d{1,4})&a=(\d{1,3})&s=([012])$/.exec(location.hash);
if(received && +received[1]<=1000 && +received[2]<480){
  value=(+received[1])/1000;phase=(+received[2])/480;speed=rates[+received[3]];
  state='manual';$('#speed').textContent=speed+'×';$('#hold').textContent='Start over';
  $('#note').textContent='Shared challenge · '+Math.round(100*value)+'% detail. Can you flip it?';
}
const receipt=$('#receipt'), manual=$('#receipt input');
let hideTimer=0;
$('#receipt button').onclick=()=>receipt.hidden=true;
$('#share').onclick=async()=>{
  const url='https://t8.dev'+route+'#d='+Math.round(value*1000)+'&a='+Math.round(phase*480)%480+'&s='+rates.indexOf(speed);
  clearTimeout(hideTimer);manual.hidden=true;manual.value=url;
  receipt.hidden=false;
  try{
    await navigator.clipboard.writeText(url);
    $('#receipt span').textContent='Challenge link copied';
    hideTimer=setTimeout(()=>receipt.hidden=true,3400);
  }catch{
    $('#receipt span').textContent='Copy link';
    manual.hidden=false;manual.focus();manual.select();
  }
};
resize();play(running);requestAnimationFrame(tick);
