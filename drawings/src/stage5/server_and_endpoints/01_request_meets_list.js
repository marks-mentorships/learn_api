// size: 2000x1000
// out: images/stage5/server_and_endpoints/01_request_meets_list.png
// Reader gets: the server looks for one line in its list, does the work behind it, and answers.
text('request',290,190,48,'middle',GREY);
rect(70,220,440,120);text('GET /bookings/8',290,298,52);
rect(660,70,1270,800);text('the server, at port 8400',1295,130,46,'middle',GREY);
text('its list',970,205,48,'middle',GREY);
highlight(705,452,530,72);
rect(690,230,560,400);
[['GET','/listings'],['GET','/listings/{id}'],['GET','/bookings'],['GET','/bookings/{id}'],['POST','/bookings']].forEach(([m,p],i)=>{text(m,725,290+i*74-(i>2?0:0),42,'start');text(p,865,290+i*74,42,'start');});
arrow([[525,295],[610,420],[685,488]],{stroke:BLUE});
text('its data',1620,205,48,'middle',GREY);
cyl(1390,230,460,400);text('bookings',1620,390,46);
text('8   Khoa   listing 6',1620,460,40);text('2027-06-17',1620,512,40);text('2 nights',1620,564,40);
arrow([[1262,486],[1320,462],[1380,480]],{strokeWidth:2.8});
arrow([[1600,645],[1000,830],[300,722]],{strokeWidth:2.8});
text('answer',290,560,48,'middle',GREY);rect(70,590,440,120);text('200, booking 8',290,668,48);
signature();
