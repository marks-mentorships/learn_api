// size: 2000x1100
// out: images/stage0/status_codes/01_whose_turn.png
// Reader gets: the first digit says who has to do something now.
highlight(870,62,440,80);
text('the answer',330,120,52);text('whose turn is it?',1090,122,56);
[[200,'OK'],[404,'Not Found'],[500,'Internal Server Error']].forEach(([c,s],i)=>{const y=190+i*280;
  rect(90,y,480,200);text(String(c),330,y+100,92);text(s,330,y+158,38,'middle',GREY);
  arrow([[590,y+100],[700,y+80],[810,y+100]],{strokeWidth:2.8});});
text("nobody's",1090,280,56);text('you have your answer',1090,335,40,'middle',GREY);
text('yours',1090,560,56);text('change the request',1090,615,40,'middle',GREY);
text("the server's owner",1090,840,56);text('wait, or tell them',1090,895,40,'middle',GREY);
[['An','wave','happy'],['An','think','unsure'],['Tuan','think','unsure']].forEach(([n,pose,mood],i)=>{person(1560,400+i*280,{pose,mood,look:-1,s:0.3});text(n,1640,330+i*280,46,'start');});
signature();
