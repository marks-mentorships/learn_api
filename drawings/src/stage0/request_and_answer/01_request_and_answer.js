// size: 2000x1050
// out: images/stage0/request_and_answer/01_request_and_answer.png
// Reader gets: the client asks with one line, the server answers with three parts.
text('client',250,110,64);text('asks',250,165,40,'middle',GREY);
rect(70,200,360,560);text('curl',250,310,64);text('or a browser,',250,400,38,'middle',GREY);text('a phone app,',250,450,38,'middle',GREY);text('a script',250,500,38,'middle',GREY);
text('server',1750,110,64);text('answers',1750,165,40,'middle',GREY);
rect(1570,200,360,560);text('homestay API',1750,310,50);text('127.0.0.1:8400',1750,365,38,'middle',GREY);
cyl(1650,450,200,220);text('listings',1750,585,40);
highlight(690,185,610,80);
text('GET /listings/3',995,243,60);
text('request',995,150,48,'middle',GREY);
arrow([[450,300],[1000,268],[1550,300]]);
text('answer',995,455,48,'middle',GREY);
arrow([[1550,420],[1000,388],[450,420]],{stroke:BLUE});
rect(560,480,880,440);
text('HTTP/1.1 200 OK',600,550,44,'start');
line(580,580,1420,578,{strokeWidth:1.8});
text('Content-Type: application/json',600,635,40,'start');text('Content-Length: 101',600,690,40,'start');
line(580,722,1420,720,{strokeWidth:1.8});
lines(['{"id": 3, "city": "Da Nang",','  "price": 650000, ... }'],600,785,42,58);
[['status code',550],['headers',662],['body',815]].forEach(([s,y])=>text(s,1415,y,40,'end',GREY));
signature();
