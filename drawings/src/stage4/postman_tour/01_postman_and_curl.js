// size: 2000x1150
// out: images/stage4/postman_tour/01_postman_and_curl.png
// Reader gets: one window holds every part of the request on top, and every part of the answer below.
const y0=frame(80,50,1840,990,'editor','Postman');
rect(120,y0+30,190,84);text('POST  v',215,y0+88,42);
rect(330,y0+30,1290,84);text('http://127.0.0.1:8400/bookings',360,y0+88,44,'start');
rect(1645,y0+30,235,84,{strokeWidth:4});text('Send',1762,y0+90,50);
highlight(110,y0+140,900,74);
[['Params',200],['Authorization',440],['Headers',700],['Body',910]].forEach(([s,x])=>text(s,x,y0+192,44));
line(855,y0+208,965,y0+206,{strokeWidth:5});
text('raw    JSON',1700,y0+192,40,'middle',GREY);
rect(120,y0+235,1760,265,{strokeWidth:2});
lines(['{"listing_id": 4, "guest": "Thu",',' "check_in": "2027-08-10",',' "nights": 3}'],160,y0+305,46,74);
line(80,y0+535,1920,y0+532,{strokeWidth:3});
text('Body',190,y0+600,44);text('Headers',390,y0+600,44,'middle',GREY);line(140,y0+616,240,y0+614,{strokeWidth:5});
text('201 Created',1860,y0+600,48,'end');
rect(120,y0+640,1760,225,{strokeWidth:2});
lines(['{"id": 58, "listing_id": 4, "guest": "Thu",',' "check_in": "2027-08-10", "nights": 3}'],160,y0+725,46,78);
text('the request',1840,y0+470,40,'end',GREY);text('the answer',1840,y0+840,40,'end',GREY);
signature();
