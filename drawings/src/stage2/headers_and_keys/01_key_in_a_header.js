// size: 2000x1000
// out: images/stage2/headers_and_keys/01_key_in_a_header.png
// Reader gets: the same request opens the door only when a header carries the key.
rect(80,110,760,230);text('GET /payouts',115,190,54,'start');text('Host: 127.0.0.1:8400',115,265,40,'start',GREY);
highlight(100,722,720,72);
rect(80,540,760,290);text('GET /payouts',115,620,54,'start');text('Host: 127.0.0.1:8400',115,695,40,'start',GREY);
text('Authorization: Bearer ••••••••',115,773,42,'start');
rect(1130,90,300,760);text('homestay API',1280,160,42);
line(1130,470,1430,470,{strokeWidth:1.8});
arrow([[860,225],[990,200],[1115,225]]);
arrow([[860,685],[990,660],[1115,685]],{stroke:BLUE});
text('closed',1280,300,48);text('open',1280,560,48);cyl(1195,610,170,170);text('payouts',1280,725,36);
arrow([[1450,225],[1520,205],[1585,225]],{strokeWidth:2.6});arrow([[1450,685],[1520,665],[1585,685]],{strokeWidth:2.6});
text('401',1755,210,84);text('who are you?',1755,275,44,'middle',GREY);
text('200',1755,660,84);text('here are',1755,725,44,'middle',GREY);text('the 12 payouts',1755,778,44,'middle',GREY);
signature();
