// Local canvas export; fixed QR, no name or birth date, no network calls.
const base="https://erikasrcastro.github.io/numerologia-cabalistica/";
const qrBits="AAAAAAAAAAAAAAAAAAAAAAAAAAAA/lz3P4BBC5QQQC6lJ6ugF1laVdALqVfS6AQXzgEEA/qqqv4AAVZcAAC+f0O+ADyoH5vAGvJZGsAFiULx0AqglL3YAE597TwBiDEhvAGRHSncAPb6StiANq1em0AVk+gewBI+sZ/wDmI+vdgEYSvpJALObqF8AWk+DawAjkvb+IAAU25FQD+UU2qAEFdi8fALqMIv2AXVfeJ8AuvYE9gBBFlcnAD+nFv1AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==";
const labels={motivacao:"Motivação",impressao:"Impressão",expressao:"Expressão",destino:"Destino",missao:"Missão"};
export async function createStory(numbers){
 const entries=Object.entries(labels).filter(([k])=>Number.isInteger(numbers[k])&&numbers[k]>0).map(([k,label])=>[label,numbers[k]]);
 if(!entries.length)throw new Error("Nenhum resultado para o cartão.");
 const canvas=document.createElement("canvas");canvas.width=1080;canvas.height=1920;const ctx=canvas.getContext("2d");if(!ctx)throw new Error("Canvas indisponível.");
 const gold="#c7a56c",cream="#f0e9da",deep="#101916",green="#24463b";
 const gradient=ctx.createRadialGradient(540,650,10,540,870,1200);gradient.addColorStop(0,green);gradient.addColorStop(1,deep);ctx.fillStyle=gradient;ctx.fillRect(0,0,1080,1920);
 const txt=(text,x,y,size,color=cream,font="Georgia",weight="400")=>{ctx.fillStyle=color;ctx.textAlign="center";ctx.textBaseline="middle";ctx.font=weight+" "+size+"px "+font;ctx.fillText(text,x,y);};
 const line=(x1,y1,x2,y2)=>{ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();};
 ctx.strokeStyle=gold;ctx.lineWidth=2;ctx.strokeRect(45,180,990,1560);ctx.strokeRect(58,193,964,1534);
 const cx=540,cy=495;ctx.globalAlpha=.65;for(const r of [150,130,101]){ctx.beginPath();ctx.arc(cx,cy,r,0,Math.PI*2);ctx.stroke();}for(const angle of [0,Math.PI]){ctx.beginPath();for(let i=0;i<3;i++){const t=-Math.PI/2+angle+i*2*Math.PI/3;const x=cx+141*Math.cos(t),y=cy+141*Math.sin(t);if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);}ctx.closePath();ctx.stroke();}ctx.globalAlpha=1;
 txt("NUMEROLOGIA CABALÍSTICA",540,260,28,gold,"sans-serif","600");txt("Meu mapa numerológico",540,320,51);
 ctx.fillStyle=deep;ctx.beginPath();ctx.arc(cx,cy,76,0,2*Math.PI);ctx.fill();ctx.stroke();
 const [main,...rest]=entries;txt(String(main[1]),540,500,110,cream);txt(main[0],540,687,42,gold);
 const cols=2;for(let i=0;i<rest.length;i++){const r=Math.floor(i/cols),x=(rest.length===1||i===rest.length-1&&rest.length%2===1)?540:(i%cols===0?315:765),y=850+r*206;ctx.strokeStyle="#8b754e";ctx.strokeRect(x-195,y-75,390,174);txt(rest[i][0],x,y-32,31,gold,"sans-serif");txt(String(rest[i][1]),x,y+43,76);}
 ctx.strokeStyle=gold;line(180,1250,900,1250);txt("Descubra o seu gratuitamente",540,1303,41);txt("Sem cadastro · Sem e-mail · PDF gratuito",540,1355,27,cream,"sans-serif");
 const n=41,s=5,qrX=437,qrY=1401,raw=atob(qrBits);ctx.fillStyle="#fff";ctx.fillRect(qrX,qrY,n*s,n*s);ctx.fillStyle="#000";for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x;if(raw.charCodeAt(i>>3)&(128>>(i%8)))ctx.fillRect(qrX+x*s,qrY+y*s,s,s);}
 txt("erikasrcastro.github.io",540,1651,28,gold,"sans-serif");txt("/numerologia-cabalistica/",540,1687,28,gold,"sans-serif");txt("Leitura simbólica para reflexão",540,1778,24,cream,"sans-serif");
 return await new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(new Error("Não foi possível criar PNG.")),"image/png"));
}
