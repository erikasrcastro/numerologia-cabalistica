// Local editorial Story cards. Adaptations of the matching library profile's phrase and balanced strengths.
const qrBits="AAAAAAAAAAAAAAAAAAAAAAAAAAAA/lz3P4BBC5QQQC6lJ6ugF1laVdALqVfS6AQXzgEEA/qqqv4AAVZcAAC+f0O+ADyoH5vAGvJZGsAFiULx0AqglL3YAE597TwBiDEhvAGRHSncAPb6StiANq1em0AVk+gewBI+sZ/wDmI+vdgEYSvpJALObqF8AWk+DawAjkvb+IAAU25FQD+UU2qAEFdi8fALqMIv2AXVfeJ8AuvYE9gBBFlcnAD+nFv1AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==";
const labels={motivacao:"Motivação",impressao:"Impressão",expressao:"Expressão",destino:"Destino",missao:"Missão"};
const cards={
 "motivacao": {
  "1": [
   "Coragem de abrir caminhos",
   "O que me move é a liberdade de construir meu próprio caminho.",
   "Autonomia · Coragem · Iniciativa"
  ],
  "2": [
   "A força da gentileza",
   "O que me move é construir paz e fazer da compreensão uma forma de união.",
   "Harmonia · Escuta · Cooperação"
  ],
  "3": [
   "Alegria que inspira",
   "O que me move é dar vida às minhas ideias e levar mais alegria ao mundo.",
   "Criatividade · Alegria · Expressão"
  ],
  "4": [
   "Raízes que sustentam",
   "O que me move é construir algo sólido em que as pessoas possam confiar.",
   "Constância · Segurança · Confiança"
  ],
  "5": [
   "Liberdade para descobrir",
   "O que me move é a liberdade de explorar, aprender e reinventar caminhos.",
   "Curiosidade · Versatilidade · Liberdade"
  ],
  "6": [
   "Amor que acolhe",
   "O que me move é oferecer às pessoas que amo um lugar seguro para voltar.",
   "Cuidado · Afeto · Pertencimento"
  ],
  "7": [
   "Além das aparências",
   "O que me move é a vontade de compreender o que existe por trás das aparências.",
   "Profundidade · Conhecimento · Discernimento"
  ],
  "8": [
   "A força de realizar",
   "O que me move é transformar grandes objetivos em conquistas e prosperar com justiça.",
   "Determinação · Realização · Liderança"
  ],
  "9": [
   "Um coração que contribui",
   "O que me move é saber que minha existência pode tornar a vida de alguém melhor.",
   "Compaixão · Generosidade · Contribuição"
  ],
  "11": [
   "Uma visão que inspira",
   "O que me move é compreender algo maior e inspirar pessoas a enxergar novas possibilidades.",
   "Inspiração · Visão · Sensibilidade"
  ],
  "22": [
   "Construir para além de mim",
   "O que me move é transformar grandes ideias em um legado que continue beneficiando pessoas.",
   "Visão · Propósito · Construção"
  ]
 },
 "impressao": {
  "1": [
   "Presença que transmite segurança",
   "Quero transmitir coragem e confiança para assumir a direção quando for preciso.",
   "Segurança · Determinação · Iniciativa"
  ],
  "2": [
   "Presença que aproxima",
   "Quero ser uma presença que transmite tranquilidade e aproxima pessoas.",
   "Gentileza · Sensibilidade · Cooperação"
  ],
  "3": [
   "Presença que ilumina",
   "Quero levar criatividade, leveza e vida aos ambientes por onde passo.",
   "Expressividade · Charme · Criatividade"
  ],
  "4": [
   "Presença em que se confia",
   "Quero ser alguém com quem se pode contar, especialmente quando o caminho é difícil.",
   "Honestidade · Disciplina · Estabilidade"
  ],
  "5": [
   "Presença que abre possibilidades",
   "Quero transmitir a liberdade de encontrar novos caminhos quando tudo parece igual.",
   "Originalidade · Movimento · Versatilidade"
  ],
  "6": [
   "Presença que acolhe",
   "Quero que minha presença transmita conforto, compreensão e confiança.",
   "Acolhimento · Cuidado · Orientação"
  ],
  "7": [
   "Presença que revela profundidade",
   "Quero transmitir a serenidade de quem reflete antes de falar e contribui com conhecimento.",
   "Reflexão · Profundidade · Competência"
  ],
  "8": [
   "Presença que inspira respeito",
   "Quero transmitir autoridade tranquila, competência e responsabilidade.",
   "Autoridade · Confiança · Competência"
  ],
  "9": [
   "Presença que faz bem",
   "Quero ser uma presença que acolhe diferenças e inspira confiança.",
   "Compaixão · Compreensão · Acolhimento"
  ]
 },
 "expressao": {
  "1": [
   "Talento para abrir caminhos",
   "Meu potencial está em transformar iniciativa em ação e abrir caminhos com coragem.",
   "Originalidade · Liderança · Iniciativa"
  ],
  "2": [
   "Talento para unir",
   "Meu potencial está em aproximar pessoas e transformar diferenças em acordos.",
   "Diplomacia · Escuta · Mediação"
  ],
  "3": [
   "Talento para dar vida às ideias",
   "Meu potencial está em dar forma às ideias e inspirar pessoas com minha criatividade.",
   "Comunicação · Criatividade · Expressão"
  ],
  "4": [
   "Talento para construir",
   "Meu potencial está em transformar planos em realidade com constância e qualidade.",
   "Método · Responsabilidade · Constância"
  ],
  "5": [
   "Talento para reinventar",
   "Meu potencial está em encontrar alternativas e transformar mudanças em progresso.",
   "Inovação · Adaptação · Exploração"
  ],
  "6": [
   "Talento para fortalecer pessoas",
   "Meu potencial está em ensinar, cuidar e fortalecer o que construímos juntos.",
   "Ensino · Cuidado · Cooperação"
  ],
  "7": [
   "Talento para compreender",
   "Meu potencial está em investigar com profundidade e tornar o conhecimento mais acessível.",
   "Investigação · Discernimento · Conhecimento"
  ],
  "8": [
   "Talento para realizar",
   "Meu potencial está em organizar recursos, tomar decisões e construir resultados com justiça.",
   "Gestão · Realização · Responsabilidade"
  ],
  "9": [
   "Talento para fazer a diferença",
   "Meu potencial está em transformar compreensão e solidariedade em ações que ajudam pessoas.",
   "Solidariedade · Visão · Serviço"
  ],
  "11": [
   "Talento para inspirar",
   "Meu potencial está em dar forma à inspiração e criar ideias que beneficiem outras pessoas.",
   "Visão · Inspiração · Liderança"
  ],
  "22": [
   "Talento para deixar um legado",
   "Meu potencial está em transformar grandes ideias em estruturas úteis e duradouras.",
   "Execução · Visão · Legado"
  ]
 },
 "destino": {
  "1": [
   "Meu caminho é a coragem",
   "Aprendo a construir meu próprio caminho e a reconhecer o valor de quem caminha comigo.",
   "Autonomia · Pioneirismo · Superação"
  ],
  "2": [
   "Meu caminho é a união",
   "Aprendo a construir união sem abrir mão da minha própria voz.",
   "Cooperação · Paciência · Escuta"
  ],
  "3": [
   "Meu caminho é criar",
   "Aprendo a transformar minha criatividade em uma contribuição que permanece.",
   "Criatividade · Comunicação · Conexão"
  ],
  "4": [
   "Meu caminho é construir",
   "Aprendo a construir bases duradouras com disciplina e humanidade.",
   "Constância · Estabilidade · Responsabilidade"
  ],
  "5": [
   "Meu caminho é a transformação",
   "Aprendo a usar minha liberdade para crescer e transformar mudanças em possibilidades.",
   "Liberdade · Experiência · Crescimento"
  ],
  "6": [
   "Meu caminho é o cuidado",
   "Aprendo a cuidar de outras pessoas sem deixar de cuidar de mim.",
   "Harmonia · Vínculos · Cuidado"
  ],
  "7": [
   "Meu caminho é a sabedoria",
   "Aprendo a transformar conhecimento profundo em sabedoria compartilhada.",
   "Sabedoria · Autoconhecimento · Investigação"
  ],
  "8": [
   "Meu caminho é realizar com justiça",
   "Aprendo a exercer poder com equilíbrio e a construir conquistas sem perder a humanidade.",
   "Realização · Justiça · Responsabilidade"
  ],
  "9": [
   "Meu caminho é contribuir",
   "Aprendo a transformar compaixão em contribuição sem esquecer minhas próprias necessidades.",
   "Compaixão · Solidariedade · Serviço"
  ],
  "11": [
   "Meu caminho é inspirar",
   "Aprendo a transformar inspiração em exemplo e ação.",
   "Sensibilidade · Inspiração · Exemplo"
  ],
  "22": [
   "Meu caminho é deixar um legado",
   "Aprendo a transformar grandes ideias em obras úteis, éticas e duradouras.",
   "Construção · Visão · Legado"
  ]
 },
 "missao": {
  "1": [
   "Abrir caminhos com coragem",
   "Quero abrir caminhos e liderar respeitando a liberdade de quem caminha comigo.",
   "Coragem · Inovação · Liderança"
  ],
  "2": [
   "Construir pontes entre pessoas",
   "Quero promover a paz e transformar diferenças em oportunidades de união.",
   "Paz · Conciliação · Cooperação"
  ],
  "3": [
   "Inspirar através da criatividade",
   "Quero usar minha criatividade e minha voz para aproximar e inspirar pessoas.",
   "Criatividade · Expressão · Comunicação"
  ],
  "4": [
   "Construir o que permanece",
   "Quero construir com constância, honestidade e respeito pelo bem coletivo.",
   "Disciplina · Honestidade · Construção"
  ],
  "5": [
   "Transformar liberdade em crescimento",
   "Quero explorar novas possibilidades e transformar liberdade em crescimento responsável.",
   "Liberdade · Exploração · Crescimento"
  ],
  "6": [
   "Cuidar com amor e respeito",
   "Quero acolher e cuidar com amor, respeitando diferenças e sem esquecer de mim.",
   "Amor · Harmonia · Cuidado"
  ],
  "7": [
   "Compartilhar sabedoria",
   "Quero buscar a sabedoria e compartilhar conhecimento com humildade.",
   "Sabedoria · Compreensão · Ensino"
  ],
  "8": [
   "Prosperar e criar oportunidades",
   "Quero transformar prosperidade e influência em oportunidades justas para outras pessoas.",
   "Justiça · Generosidade · Prosperidade"
  ],
  "9": [
   "Transformar vivências em compaixão",
   "Quero transformar o que vivo em sabedoria capaz de beneficiar outras pessoas.",
   "Compaixão · Sabedoria · Contribuição"
  ],
  "11": [
   "Inspirar pela palavra e pelo exemplo",
   "Quero confiar em meus propósitos e inspirar pela justiça, pela palavra e pelo exemplo.",
   "Fé · Inspiração · Justiça"
  ],
  "22": [
   "Construir um legado coletivo",
   "Quero transformar grandes ideais em construções que continuem fazendo bem às pessoas.",
   "Propósito · Ética · Legado"
  ]
 }
};
export function storyContent(key,number){const c=cards[key]?.[number];if(!c||!Number.isInteger(number))throw new Error("Resultado não disponível.");return {label:labels[key],number,title:c[0],phrase:c[1],strengths:c[2]};}
export async function createStory(numbers,selected){
 const key=selected||Object.keys(labels).find(k=>Number.isInteger(numbers[k])&&cards[k]?.[numbers[k]]);
 const content=storyContent(key,numbers[key]);
 const canvas=document.createElement("canvas");canvas.width=1080;canvas.height=1920;const ctx=canvas.getContext("2d");if(!ctx)throw new Error("Canvas indisponível.");
 const gold="#c7a56c",cream="#f0e9da",deep="#101916",green="#24463b";
 const gradient=ctx.createRadialGradient(540,730,10,540,880,1160);gradient.addColorStop(0,green);gradient.addColorStop(1,deep);ctx.fillStyle=gradient;ctx.fillRect(0,0,1080,1920);
 const font=(size,family="Georgia",weight="400")=>ctx.font=weight+" "+size+"px "+family;
 const txt=(text,x,y,size,color=cream,family="Georgia",weight="400")=>{ctx.fillStyle=color;ctx.textAlign="center";ctx.textBaseline="middle";font(size,family,weight);ctx.fillText(text,x,y);};
 const wrap=(text,width,size,family="Georgia",weight="400")=>{font(size,family,weight);const rows=[];let row="";for(const w of text.split(" ")){const test=row?row+" "+w:w;if(row&&ctx.measureText(test).width>width){rows.push(row);row=w;}else row=test;}if(row)rows.push(row);return rows;};
 const block=(text,top,width,size,min,maxLines,color=cream,family="Georgia",weight="400",leading=1.27,maxHeight=Infinity)=>{let rows=wrap(text,width,size,family,weight);while((rows.length>maxLines||rows.length*size*leading>maxHeight)&&size>min){size-=2;rows=wrap(text,width,size,family,weight);}rows.forEach((r,i)=>txt(r,540,top+(i+.5)*size*leading,size,color,family,weight));return top+rows.length*size*leading;};
 const line=(x1,y1,x2,y2)=>{ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();};
 ctx.strokeStyle=gold;ctx.lineWidth=2;ctx.strokeRect(55,180,970,1560);ctx.strokeRect(68,193,944,1534);
 txt("NUMEROLOGIA CABALÍSTICA",540,258,28,gold,"sans-serif","600");
 txt("Meu mapa · Uma leitura simbólica",540,311,30,cream,"sans-serif");
 const cx=540,cy=457;ctx.globalAlpha=.75;for(const r of [100,85,62]){ctx.beginPath();ctx.arc(cx,cy,r,0,2*Math.PI);ctx.stroke();}for(const a of [0,Math.PI]){ctx.beginPath();for(let i=0;i<3;i++){const t=-Math.PI/2+a+i*2*Math.PI/3;const x=cx+94*Math.cos(t),y=cy+94*Math.sin(t);if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);}ctx.closePath();ctx.stroke();}ctx.globalAlpha=1;ctx.fillStyle=deep;ctx.beginPath();ctx.arc(cx,cy,44,0,2*Math.PI);ctx.fill();ctx.stroke();txt(String(content.number),cx,cy+2,61);
 txt(content.label.toUpperCase()+" "+content.number,540,595,29,gold,"sans-serif","600");
 const titleEnd=block(content.title,632,800,66,48,2,cream);
 ctx.strokeStyle=gold;line(420,titleEnd+28,660,titleEnd+28);
 txt("“",540,titleEnd+70,76,gold);
 const phraseTop=titleEnd+102; const phraseEnd=block(content.phrase,phraseTop,800,48,28,5,cream,"Georgia","400",1.25,1125-phraseTop);
 block(content.strengths,Math.max(phraseEnd+22,1160),820,29,23,2,gold,"sans-serif","600",1.25,77);
 ctx.strokeStyle=gold;line(175,1265,905,1265);
 txt("O que o seu mapa revela?",540,1312,40);
 txt("Descubra gratuitamente · Sem cadastro",540,1361,26,cream,"sans-serif");
 const n=41,s=5,qrX=437,qrY=1408,raw=atob(qrBits);ctx.fillStyle="#fff";ctx.fillRect(qrX,qrY,n*s,n*s);ctx.fillStyle="#000";for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x;if(raw.charCodeAt(i>>3)&(128>>(i%8)))ctx.fillRect(qrX+x*s,qrY+y*s,s,s);}
 txt("erikasrcastro.github.io",540,1653,26,gold,"sans-serif");txt("/numerologia-cabalistica/",540,1687,26,gold,"sans-serif");
 return await new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(new Error("Não foi possível criar PNG.")),"image/png"));
}
