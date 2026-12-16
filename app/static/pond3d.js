function P3(c){
var x=c.getContext('2d'),W,H,t=Math.random()*10;
function sz(){
W=c.clientWidth;H=c.clientHeight;
c.width=W*2;c.height=H*2;
x.setTransform(2,0,0,2,0,0);
}
sz();addEventListener('resize',sz);
function ry(p,a){
var ca=Math.cos(a),sa=Math.sin(a);
return [p[0]*ca+p[2]*sa,p[1],-p[0]*sa+p[2]*ca];
}
function rx(p,a){
var ca=Math.cos(a),sa=Math.sin(a);
return [p[0],p[1]*ca-p[2]*sa,p[1]*sa+p[2]*ca];
}
function pr(p){
var s=Math.min(W,H)*0.34,z=3.4+p[2];
return [W/2+p[0]/z*s,H/2+p[1]/z*s];
}
function ball(q,r,green){
var g=x.createRadialGradient(q[0]-r*0.35,q[1]-r*0.4,r*0.1,q[0],q[1],r*1.25);
if(green){
g.addColorStop(0,'#D8FFE8');g.addColorStop(0.35,'#00FF88');
g.addColorStop(1,'#003311');
}else{
g.addColorStop(0,'#FFFFFF');g.addColorStop(0.45,'#D8D8D8');
g.addColorStop(0.85,'#6A6A6A');g.addColorStop(1,'#222222');
}
x.fillStyle=g;x.beginPath();x.arc(q[0],q[1],r,0,6.283);x.fill();
x.fillStyle='rgba(255,255,255,0.9)';
x.beginPath();x.arc(q[0]-r*0.35,q[1]-r*0.4,r*0.18,0,6.283);x.fill();
}
function shadow(cx,cy,r){
var g=x.createRadialGradient(cx,cy,4,cx,cy,r*1.6);
g.addColorStop(0,'rgba(0,0,0,0.65)');g.addColorStop(1,'rgba(0,0,0,0)');
x.fillStyle=g;x.beginPath();x.ellipse(cx,cy,r*1.6,r*0.28,0,0,6.283);x.fill();
}
function orbit(tilt,spd){
x.strokeStyle='#00FF88';x.lineWidth=3;
x.shadowColor='#00FF88';x.shadowBlur=14;
x.beginPath();
for(var a=0;a<6.283;a+=0.07){
var q=rx([Math.cos(a)*2.05,0,Math.sin(a)*2.05],tilt);
q=pr(ry(q,t*spd));
if(a==0)x.moveTo(q[0],q[1]);else x.lineTo(q[0],q[1]);
}
x.closePath();x.stroke();x.shadowBlur=0;
var an=t*spd;
var dp=pr(ry(rx([Math.cos(an)*2.05,0,Math.sin(an)*2.05],tilt),t*spd));
ball(dp,7,true);
}
function fr(){
t+=0.016;var shape=c.dataset.shape||'core';
var cx=W/2,cy=H/2,R=Math.min(W,H)*0.32;
x.fillStyle='#000';x.fillRect(0,0,W,H);
if(shape=='core'||shape=='saturn'){
shadow(cx,cy+R*0.95,R);
ball([cx,cy],R,false);
orbit(0.9,0.9);
}
if(shape=='nature'){
shadow(cx,cy+R*0.9,R);
for(var i=0;i<28;i++){
var px=cx-R+(i/27)*R*2;
var py=cy+Math.sin(i*0.55+t)*R*0.25+Math.sin(i*0.2)*R*0.15;
x.fillStyle='rgba(255,255,255,'+(0.25+0.5*(1-Math.abs(py-cy)/R))+')';
x.beginPath();x.arc(px,py,2.5,0,6.283);x.fill();
}
x.strokeStyle='#00FF88';x.lineWidth=3;x.shadowColor='#00FF88';x.shadowBlur=12;
x.beginPath();
for(var i=0;i<28;i++){
var px=cx-R+(i/27)*R*2;
var py=cy+Math.sin(i*0.55+t)*R*0.25;
if(i==0)x.moveTo(px,py);else x.lineTo(px,py);
}
x.stroke();x.shadowBlur=0;
}
if(shape=='civil'){
shadow(cx-R*0.55,cy+R*0.7,R*0.7);
shadow(cx+R*0.6,cy+R*0.7,R*0.5);
var g=x.createLinearGradient(cx-R,cy-R,cx,cy+R);
g.addColorStop(0,'#FFFFFF');g.addColorStop(0.5,'#AAAAAA');g.addColorStop(1,'#333333');
x.fillStyle=g;x.fillRect(cx-R*0.9,cy-R*0.4,R*0.8,R*0.8);
x.fillStyle='#00FF88';x.shadowColor='#00FF88';x.shadowBlur=12;
x.fillRect(cx-R*0.9,cy+R*0.35,R*0.8,4);x.shadowBlur=0;
x.fillStyle='#EDEDED';x.fillRect(cx+R*0.25,cy-R*1.1,R*0.35,R*1.5);
x.strokeStyle='#00FF88';x.lineWidth=2;x.shadowBlur=10;
x.beginPath();x.moveTo(cx-R,cy);x.lineTo(cx+R,cy);x.stroke();x.shadowBlur=0;
}
if(shape=='mind'){
ball([cx,cy],R*0.55,false);
orbit(0.6,1.1);orbit(-0.6,0.8);
}
if(shape=='control'){
x.strokeStyle='#EDEDED';x.lineWidth=2;
for(var k=0;k<3;k++){
x.beginPath();x.ellipse(cx-R*0.3,cy,R*(0.7+k*0.22),R*(0.28+k*0.09),0.5,0,6.283);x.stroke();
}
ball([cx+R*0.45,cy-R*0.6],R*0.22,false);
x.strokeStyle='#00FF88';x.lineWidth=3;x.shadowColor='#00FF88';x.shadowBlur=14;
x.beginPath();x.moveTo(cx+R*0.45,cy-R*0.6);x.lineTo(cx+R*0.45,cy-R*1.6);x.stroke();x.shadowBlur=0;
ball([cx+R*0.45,cy-R*1.6],5,true);
}
if(shape=='spiral'){
for(var i=0;i<220;i++){
var a=i*0.22+t*0.6,r=4+i*0.32;
var px=cx+Math.cos(a)*r,py=cy+Math.sin(a)*r*0.55;
var s=1+i*0.012;
x.fillStyle='rgba(255,255,255,'+(1-i/260)+')';
x.beginPath();x.arc(px,py,s,0,6.283);x.fill();
}
ball([cx,cy],10,true);
}
requestAnimationFrame(fr);
}
fr();
}
document.querySelectorAll('canvas[data-shape]').forEach(P3);
document.querySelectorAll('canvas#pond3d').forEach(function(c){
c.dataset.shape='core';P3(c);
});
