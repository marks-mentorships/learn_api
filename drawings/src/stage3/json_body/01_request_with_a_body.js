// size: 2000x1050
// out: images/stage3/json_body/01_request_with_a_body.png
// Reader gets: the body is the last part of the request, and it holds the facts you bring.
rect(560,70,1000,850);
text('POST /bookings',600,150,54,'start');
line(580,190,1540,188,{strokeWidth:1.8});
text('Host: 127.0.0.1:8400',600,258,42,'start');text('Content-Type: application/json',600,318,42,'start');text('Content-Length: 72',600,378,42,'start');
line(580,415,1540,413,{strokeWidth:1.8});
line(580,495,1540,493,{strokeWidth:1.8});
highlight(590,520,900,370);
lines(['{"listing_id": 4,','  "guest": "Thu",','  "check_in": "2027-08-10",','  "nights": 3}'],620,590,48,82);
[['method and path',148],['headers',325],['an empty line',468],['body',720]].forEach(([s,y])=>text(s,520,y,50,'end'));
[['what you want',148],['about the message',325],['the facts',700],['you bring',752]].forEach(([s,y])=>text(s,1600,y,42,'start',GREY));
signature();
