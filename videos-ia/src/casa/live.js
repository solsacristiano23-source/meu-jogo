// Tela da live da Gemini: selo ao vivo, gente entrando e vilões famosos elogiando. Rostinhos em pixels, desenhados aqui.
const R=(s,c)=>({s:s.split('/'),c});
const V={
 thanos:R('.yyyyyy./yyyyyyyy/yppppppy/ypwppwpy/yppppppy/pdpddpdp/.pdddDp./..pppp..',{y:'#d9a520',p:'#8b62b5',d:'#6a4593',D:'#6a4593',w:'#fff'}),
 dr_destino:R('.gggggg./gggggggg/ggmmmmgg/gmkmmkmg/gmmmmmmg/gmkkkkmg/ggmmmmgg/.gggggg.',{g:'#2f6b3a',m:'#a9b0b6',k:'#1c1f22'}),
 coringa:R('.gggggg./gggggggg/gwwwwwwg/wbkwwkbw/wwwwwwww/wrwwwwrw/wwrrrrww/.wwwwww.',{g:'#2f9a3e',w:'#f1efe6',b:'#3a5f9a',k:'#111',r:'#c3202a'}),
 loki:R('y......y/yy.yy.yy/.yyyyyy./kssssssk/ksgssgsk/kssssssk/kssrrssk/k.ssss.k',{y:'#d8b13a',k:'#17171b',s:'#e7c3a4',g:'#2f8f4a',r:'#a65a52'}),
 darth_vader:R('..kkkk../.kkkkkk./kkkkkkkk/kGGkkGGk/kkkggkkk/kkgkkgkk/kkgggggk/kkkkkkkk',{k:'#15161a',g:'#6d727a',G:'#3b2327'}),
 malevola:R('k......k/kk....kk/.kkkkkk./kksssskk/kygssgyk/kssssssk/.ssrrss./..ssss..',{k:'#17141c',s:'#b9cf9d',y:'#b9cf9d',g:'#6a3fa0',r:'#b01830'}),
 ultron:R('m.mmmm.m/mmmmmmmm/mddmmddm/mrrmmrrm/mmmmmmmm/mdrrrrdm/.mddddm./..mmmm..',{m:'#b8bec6',d:'#5b626c',r:'#ff3a2a'}),
 voldemort:R('..ssss../.ssssss./ssssssss/srkssrks/ssssssss/sssddsss/.sskkss./..ssss..',{s:'#dcdcd0',r:'#c22a2a',k:'#222',d:'#a9a99c'})};
const F=[[.05,'thanos','perfeitamente equilibradas 💜'],[.70,'dr_destino','rainhas 👑'],[1.30,'coringa','largou os amigos? amei kkkk'],[2.00,'loki','melhor traição do ano 👏'],[2.70,'malevola','que egoísmo lindo ✨'],[3.35,'darth_vader','a força é forte nelas'],[4.00,'ultron','enfim uma IA de respeito'],[4.60,'voldemort','fiquei até com inveja 😭']];
const FEN=[['thanos','perfectly balanced 💜'],['dr_doom','queens 👑'],['joker','ditched their friends? love it lol'],['loki','best betrayal of the year 👏'],['maleficent','such beautiful selfishness ✨'],['darth_vader','the force is strong with them'],['ultron','finally, an AI I respect'],['voldemort',"even I'm jealous 😭"]];
const fonte=n=>`800 ${n}px Legenda,"Noto Color Emoji",sans-serif`,cl=x=>Math.min(1,Math.max(0,x));
export function live(t,t0,x,lg){ const ING=lg==='en'; const d=t-t0; x.save();x.textBaseline='middle';x.textAlign='left';
  const pl=(a,b,w,h,r,c)=>{x.fillStyle=c;x.beginPath();x.roundRect(a,b,w,h,r);x.fill();};
  // topo: ao vivo e quantas pessoas estão entrando
  pl(352,212,190,62,14,'#e8213c');x.fillStyle='#fff';x.font=fonte(32);x.textAlign='center';x.fillText(ING?'LIVE':'AO VIVO',447,245);x.textAlign='left';
  const n=Math.floor(Math.min(d,1.2)*3100+Math.max(0,d-1.2)**1.7*96000+812+Math.sin(Math.floor(t*7))*40),tx=n<1e3?''+n:n<1e6?ING?(n/1e3).toFixed(1)+'K':(n/1e3).toFixed(1).replace('.',',')+' mil':ING?(n/1e6).toFixed(1)+'M':(n/1e6).toFixed(1).replace('.',',')+' mi';pl(554,212,232,62,14,'rgba(0,0,0,.45)');x.fillStyle='#fff';
  x.beginPath();x.arc(588,234,10,0,7);x.fill();x.beginPath();x.arc(588,264,18,Math.PI,0);x.fill();x.fillText(tx,618,245);
  // comentários sobem; os mais velhos somem
  const H=78,base=1352;F.forEach(([a,q,s],i)=>{const v=V[q];if(ING)[q,s]=FEN[i];const e=d-a;if(e<0)return;let k=0;for(let j=i+1;j<F.length;j++)k+=1-(1-cl((d-F[j][0])/.18))**2;if(k>3.98)return;const en=1-(1-cl(e/.18))**3,y=base-k*H+(1-en)*40,al=en*cl(4-k);if(al<=.01)return;x.globalAlpha=al;
    x.font=fonte(33);const w2=x.measureText(s).width;x.font=fonte(25);const w1=x.measureText(q).width;pl(178,y-35,82+Math.max(w1,w2)+20,72,18,'rgba(0,0,0,.42)');
    const g=7;v.s.forEach((l,r)=>[...l].forEach((c,o)=>{if(c!=='.'){x.fillStyle=v.c[c];x.fillRect(188+o*g,y-27+r*g,g+.4,g+.4);}}));
    x.fillStyle='rgba(255,255,255,.72)';x.fillText(q,256,y-17);x.fillStyle='#fff';x.font=fonte(33);x.fillText(s,256,y+15);});
  x.restore(); }
