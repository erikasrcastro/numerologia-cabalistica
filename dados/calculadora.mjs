// Funções matemáticas extraídas da aplicação V9. Nenhum fetch ou armazenamento.
const tabela={"A": 1, "I": 1, "Q": 1, "J": 1, "Y": 1, "B": 2, "K": 2, "R": 2, "C": 3, "G": 3, "L": 3, "S": 3, "D": 4, "M": 4, "T": 4, "E": 5, "H": 5, "N": 5, "U": 6, "V": 6, "W": 6, "X": 6, "Ç": 6, "O": 7, "Z": 7, "F": 8, "P": 8}, sinais={"'": 2, "’": 2, "´": 2, "~": 3, "^": 7, "°": 7};
function reduzir(n,m=true){while(n>9&&(!m||![11,22].includes(n)))n=Array.from(String(n),Number).reduce((a,b)=>a+b,0);return n}
function categoria(c){if(Object.hasOwn(sinais,c))return ['sinal',sinais[c]];if(c==='Ç')return ['consoante',6];let [b,...acentos]=Array.from(c.normalize('NFD'));if(!Object.hasOwn(tabela,b))return ['outro',null];let v=tabela[b];for(let a of acentos){if(a==='\u0301')v+=2;else if(a==='\u0302')v+=7;else if(a==='\u0303')v+=3;else if(['\u0308','\u0300'].includes(a))v*=2;else return ['outro',null]}return ['AEIOU'.includes(b)?'vogal':'consoante',v]}
const soma=a=>a.reduce((x,y)=>x+y,0);function analisar(nome){let palavras=nome.trim().toUpperCase().normalize('NFC').split(/\s+/u).filter(Boolean), letras=[], vogais=[], consoantes=[],parciais=[];for(let p of palavras){let pv=[];for(let c of p){let [t,v]=categoria(c);letras.push({c,t,v});if(t==='vogal'){vogais.push(v);pv.push(v)}else if(t==='consoante')consoantes.push(v)}parciais.push([p,soma(pv),reduzir(soma(pv))])}let sv=soma(vogais),sc=soma(consoantes),ini=reduzir(sv),especial=[2,4].includes(ini);return {palavras,letras,vogais,consoantes,sv,sc,ini,especial,parciais,motivacao:vogais.length?(especial?reduzir(soma(parciais.map(p=>p[2]))):ini):null,impressao:consoantes.length?reduzir(sc,false):null}}

function calcExpressao(d){
 if(!d.vogais.length&&!d.consoantes.length)return null;
 const subs=d.palavras.map(p=>{const total=soma(Array.from(p).map(categoria).filter(([t])=>['vogal','consoante'].includes(t)).map(([,v])=>v));return [p,total,reduzir(total)]});
 function regra(total){const inicial=reduzir(total),parciais=[2,4].includes(inicial)?subs:[];return {soma:total,inicial,parciais,resultado:parciais.length?reduzir(soma(parciais.map(p=>p[2]))):inicial}}
 return {...regra(d.sv+d.sc),metodo2:d.motivacao!==null&&d.impressao!==null?regra(d.motivacao+d.impressao):null,metodo3:regra(d.sv+d.sc)};
}
function calcDestino(b){if(!b)return null;const partes=[['Dia',String(b.d).padStart(2,'0')],['Mês',String(b.m).padStart(2,'0')],['Ano',String(b.y).padStart(4,'0')]];const digitos=partes.flatMap(([,s])=>Array.from(s,Number)),total=soma(digitos),inicial=reduzir(total);const parciais=[2,4].includes(inicial)?partes.map(([l,s])=>{const t=soma(Array.from(s,Number));return [l,t,reduzir(t)]}):[];return {digitos,soma:total,inicial,parciais,resultado:parciais.length?reduzir(soma(parciais.map(p=>p[2]))):inicial}}
function calcMissao(d,e){return d===null||e===null?null:{soma:d+e,resultado:reduzir(d+e)}}

function dateParts(s){if(!/^\d{4}-\d{2}-\d{2}$/.test(s))return null;const [y,m,d]=s.split('-').map(Number);if(y<1||m<1||m>12||d<1||d>daysIn(y,m))return null;return {y,m,d};}
function daysIn(y,m){return [31,((y%4===0&&y%100!==0)||y%400===0)?29:28,31,30,31,30,31,31,30,31,30,31][m-1]}
const iso=(y,m,d)=>`${String(y).padStart(4,'0')}-${String(m).padStart(2,'0')}-${String(d).padStart(2,'0')}`;
const formatDate=s=>s.split('-').reverse().join('/');
function anniversary(b,y){return b.m===2&&b.d===29&&daysIn(y,2)===28?iso(y,3,1):iso(y,b.m,b.d)}
function nameData(name){const result=[];let previous=null;for(const c of name.toUpperCase().normalize('NFC')){let [t,v]=categoria(c);if(t==='vogal'||t==='consoante'){previous={c,t,v};result.push(previous)}else if(c==='°'&&previous){previous.c+='°';previous.v+=7;previous=null}else{previous=null}}return result}
function pyramid(name){const letters=nameData(name);if(!letters.length||letters.length>120)return null;const rows=[letters.map(l=>l.v)];while(rows.at(-1).length>1){let p=rows.at(-1);rows.push(p.slice(0,-1).map((v,i)=>reduzir(v+p[i+1],false)))}const runs=[];rows.forEach((row,r)=>{for(let i=0;i<row.length;){let j=i+1;while(j<row.length&&row[j]===row[i])j++;if(j-i>=3&&row[i]>=1&&row[i]<=9)runs.push({r,i,n:row[i],len:j-i});i=j}});return {letters,rows,runs,tip:rows.at(-1)[0],total:soma(rows[0])};}

const digitSum=n=>Array.from(String(n),Number).reduce((a,b)=>a+b,0);
function rhythms(b,r){const ref=iso(r.y,r.m,r.d),born=iso(b.y,b.m,b.d);if(ref<born)return null;const y=ref<anniversary(b,r.y)?r.y-1:r.y; const start=anniversary(b,y), actual=dateParts(start); const a0=digitSum(actual.d)+digitSum(actual.m)+digitSum(y);return {y,a0,a:reduzir(a0,false),from:start,until:anniversary(b,y+1),actual};}

export { analisar, calcExpressao, calcDestino, calcMissao, dateParts, rhythms, pyramid, reduzir };
/** Execute localmente. Data de referência explícita para reprodutibilidade. */
export function calcular({nome="", nascimento=null, referencia=null}={}) {
 if(typeof nome!=="string"||nome.length>180) throw new TypeError("Nome deve ter até 180 caracteres.");
 const b=nascimento===null?null:dateParts(nascimento), r=referencia===null?null:dateParts(referencia);
 if((nascimento!==null&&!b)||(referencia!==null&&!r))throw new TypeError("Datas devem ser válidas no formato AAAA-MM-DD.");
 const d=analisar(nome);
 if(d.letras.some(l=>l.t==="outro"&&/\p{L}/u.test(l.c))) throw new TypeError("Nome contém letras sem valor confirmado.");
 const e=calcExpressao(d),de=calcDestino(b),mi=calcMissao(de?.resultado??null,e?.resultado??null),tri=pyramid(nome),ano=b&&r?rhythms(b,r):null;
 return {motivacao:d.motivacao,impressao:d.impressao,expressao:e?.resultado??null,destino:de?.resultado??null,missao:mi?.resultado??null,ano_pessoal:ano?.a??null,triangulo_da_vida:tri,sequencias_numericas:tri?.runs??null,memoria:{nome:d,expressao:e,destino:de,missao:mi,ano_pessoal:ano}};
}
