// size: 2000x1150
// out: images/stage6/four_calls/01_four_calls.png
// Reader gets: the method decides what happens to the booking.
highlight(70,170,258,830);
text('the call',330,110,50,'middle',GREY);text('the bookings on the server',1120,110,50,'middle',GREY);text('the answer',1810,110,50,'middle',GREY);
const row=(i,m,p,code)=>{const y=270+i*225;text(m,95,y,60,'start');text(p,350,y,48,'start');
  arrow([[690,y-15],[740,y-32],[790,y-15]],{strokeWidth:2.6});arrow([[1590,y-15],[1635,y-32],[1680,y-15]],{strokeWidth:2.6});text(code,1810,y+8,76);
  if(i<3)line(70,y+105,1930,y+103,{strokeWidth:1.4});return y;};
const cell=(x,y,s,o)=>{rect(x,y-62,330,92,o);text(s,x+165,y,42);};
let y=row(0,'POST','/bookings','201');cell(995,y,'58  Thu');text('new',1370,y,46,'start',GREY);
y=row(1,'GET','/bookings/20','200');cell(995,y,'20  Long  1');text('as before',1350,y,46,'start',GREY);
y=row(2,'PUT','/bookings/20','200');cell(830,y,'20  Long  1',{strokeWidth:1.6});arrow([[1166,y-15],[1184,y-22],[1204,y-15]],{strokeWidth:2.4,stroke:BLUE});cell(1212,y,'20  Long  2');
y=row(3,'DELETE','/bookings/20','204');cell(995,y,'20  Long  2',{strokeWidth:1.6});line(980,y+38,1340,y-70,{strokeWidth:4});line(980,y-70,1340,y+38,{strokeWidth:4});text('gone',1370,y,46,'start',GREY);
signature();
