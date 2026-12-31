// size: 2000x950
// out: images/stage0/welcome/01_guess_try_compare.png
// Reader gets: guess first, then ask the server, then find out why the two differ.
person(230,860,{pose:'think',mood:'unsure',look:1,s:0.82});
rect(330,190,310,150);line(345,338,318,378);line(318,378,392,340);
text('50 listings?',485,280,48);
text('1  guess',300,90,64);
arrow([[560,430],[640,398],[722,418]]);
text('2  try',1040,90,64);
const y=frame(740,170,620,470,'terminal','your tab');
lines(['$ curl 127.0.0.1:8400/listings','{"data": [',' ...'],770,y+62,36,58);
highlight(765,y+215,275,62);
text('"total": 12, ...',770,y+260,44,'start');
arrow([[1372,430],[1410,402],[1450,418]],{stroke:BLUE});
text('3  compare',1690,90,64);
person(1540,860,{pose:'wave',mood:'happy',look:1,s:0.82});
rect(1670,190,300,170);line(1690,358,1640,395);line(1640,395,1745,360);
text('only 12!',1820,252,48);text('why did I',1820,300,36,'middle',GREY);text('think 50?',1820,340,36,'middle',GREY);
signature();
