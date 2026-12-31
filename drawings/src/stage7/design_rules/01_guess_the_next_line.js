// size: 2000x1080
// out: images/stage7/design_rules/01_guess_the_next_line.png
// Reader gets: in a good design, a stranger guesses the next line right.
text('design A',430,100,64);text('design B',1570,100,64);
rect(70,140,720,250);rect(1210,140,720,250);
lines(['GET  /getAllGuests','GET  /guestDetails?id=7'],110,225,48,95);
lines(['GET  /guests','GET  /guests/{id}'],1250,225,48,95);
person(1000,960,{pose:'think',mood:'unsure',look:0,s:0.72});
text('how do I',1000,230,46);text('delete guest 7?',1000,285,46);line(985,310,1000,380);
text('my guess',430,480,46,'middle',GREY);text('my guess',1570,480,46,'middle',GREY);
rect(70,510,720,120,{strokeWidth:2});text('DELETE  /guests/7 ?',430,588,48);
highlight(1218,518,704,104);
rect(1210,510,720,120,{strokeWidth:2});text('DELETE  /guests/{id}',1570,588,48);
text('the real line',430,752,46,'middle',GREY);text('the real line',1570,752,46,'middle',GREY);
rect(70,785,720,120);text('GET  /removeGuest/7',430,863,48);
rect(1210,785,720,120);text('DELETE  /guests/{id}',1570,863,48);
line(385,645,465,695,{strokeWidth:5});line(465,645,385,695,{strokeWidth:5});
curve([[1530,665],[1560,692],[1625,640]],{strokeWidth:5,stroke:BLUE});
signature();
