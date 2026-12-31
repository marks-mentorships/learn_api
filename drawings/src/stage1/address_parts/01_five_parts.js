// size: 2000x820
// out: images/stage1/address_parts/01_five_parts.png
// Reader gets: an address is five answers in a row: how, which computer, which door, what, and which of them.
highlight(912,185,300,130);
const parts=[['http',130,150,'protocol','how they talk'],['127.0.0.1',370,290,'host','which computer'],['8400',710,170,'port','which door'],
  ['/listings',920,285,'path','what you want'],['city=Hanoi&min_guests=6',1260,680,'query','which of them']];
parts.forEach(([s,x,w,name,says],i)=>{const c=x+w/2,low=i%2?0:150;rect(x,190,w,120);text(s,c,268,54);
  arrow([[c,440+low],[c+12,(440+low+330)/2],[c,328]],{strokeWidth:2.6});
  text(name,c,500+low,58);text(says,c,552+low,40,'middle',GREY);});
text('://',325,268,54);text(':',685,268,54);text('?',1233,268,54);
signature();
