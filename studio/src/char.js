import * as T from 'three';
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),L=(a,b,t)=>a+(b-a)*t,sm=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t)};
const V=(x,y,z)=>new T.Vector3(x,y,z);
export const mat=(c,r=.7,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:0,...o});
// ---- head surface (same formula builds the mesh and sticks the face on it)
const A=1,B=1.02,C=.93;
const tx=Y=>(Y<0?1-.2*Y*Y*Y*Y-.1*Y*Y:1-.05*Y*Y)+.055*Math.exp(-(((Y+.36)/.24)**2));
const tz=Y=>1-.05*(Y<0?Y*Y:0)+.02*Math.exp(-(((Y+.4)/.2)**2));
export const proj=(x,y,off=0)=>{const Y=cl(y/B,-.99,.99),r=1-(x/(A*tx(Y)))**2-Y*Y;return V(x,y,C*tz(Y)*Math.sqrt(Math.max(r,.0004))+off)};
function headGeo(s=1){const g=new T.SphereGeometry(1,56,42),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);p.setXYZ(i,x*A*tx(y)*s,y*B*s,z*C*tz(y)*s)}g.computeVertexNormals();return g}
// tube with changing thickness through points
export function tube(pts,rad,seg=16,rs=10,geo){
  const c=new T.CatmullRomCurve3(pts),n=(seg+1)*(rs+1);
  if(!geo){geo=new T.BufferGeometry();geo.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));geo.setAttribute('normal',new T.BufferAttribute(new Float32Array(n*3),3));const ix=[];for(let i=0;i<seg;i++)for(let j=0;j<rs;j++){const a=i*(rs+1)+j,b=a+rs+1;ix.push(a,b,a+1,b,b+1,a+1)}geo.setIndex(ix)}
  const P=geo.attributes.position,N=geo.attributes.normal;let nm=null;
  for(let i=0;i<=seg;i++){const u=i/seg,p=c.getPoint(u),tg=c.getTangent(u);if(!nm){nm=Math.abs(tg.y)<.9?V(0,1,0):V(1,0,0)}nm=nm.clone().sub(tg.clone().multiplyScalar(nm.dot(tg))).normalize();const bn=tg.clone().cross(nm),r=rad(u);
    for(let j=0;j<=rs;j++){const a=j/rs*Math.PI*2,nx=nm.clone().multiplyScalar(Math.cos(a)).add(bn.clone().multiplyScalar(-Math.sin(a))),k=i*(rs+1)+j;P.setXYZ(k,p.x+nx.x*r,p.y+nx.y*r,p.z+nx.z*r);N.setXYZ(k,nx.x,nx.y,nx.z)}}
  P.needsUpdate=N.needsUpdate=true;geo.computeBoundingSphere();return geo}
const capR=(r0,r1)=>u=>L(r0,r1,u)*Math.sqrt(Math.max(.0001,1-(u<.12?((.12-u)/.12)**2:u>.88?((u-.88)/.12)**2:0)));
const mesh=(g,m,p,s)=>{const o=new T.Mesh(g,m);if(p)o.position.set(...p);if(s)o.scale.set(...(Array.isArray(s)?s:[s,s,s]));o.castShadow=o.receiveShadow=true;return o};
const sph=new T.SphereGeometry(1,28,20);
function canvasTex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
export{canvasTex,mesh,sph};
const blushTex=()=>canvasTex(64,64,(g)=>{const r=g.createRadialGradient(32,32,2,32,32,32);r.addColorStop(0,'rgba(235,80,70,.55)');r.addColorStop(1,'rgba(235,80,70,0)');g.fillStyle=r;g.fillRect(0,0,64,64)});
const tieTex=(a,b)=>canvasTex(64,128,(g)=>{g.fillStyle=a;g.fillRect(0,0,64,128);g.strokeStyle=b;g.lineWidth=9;for(let i=-2;i<8;i++){g.beginPath();g.moveTo(-10,i*26);g.lineTo(74,i*26+40);g.stroke()}});

const knit=(c,d)=>{const t=canvasTex(512,512,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);g.strokeStyle=d;g.lineWidth=15;for(const y of[190,300]){g.beginPath();for(let i=0;i<=32;i++)g.lineTo(i*16,y+(i%2?24:-24));g.stroke()}g.fillStyle=d;g.fillRect(0,140,w,10);g.fillRect(0,340,w,10);g.globalAlpha=.10;g.fillStyle='#000';for(let x=0;x<w;x+=8)g.fillRect(x,0,3,h)});return t};
export class Char{
  constructor(o){this.o=o={skin:'#C98A5E',hair:'#17110F',style:'quiff',iris:'#3a2012',fat:1,shirt:'#F4F6FB',pants:'#1E2C5E',tie:['#B3123F','#F2C14E'],girl:false,...o};
    const g=this.g=new T.Group(),skin=this.skin=mat(o.skin,.62),hair=this.hairM=mat(o.hair,.48);
    const body=this.body=new T.Group();g.add(body);
    // torso
    const pr=[[0,.98],[.5,1],[.585,1.12],[.57,1.3],[.6,1.6],[.64,1.9],[.6,2.1],[.44,2.24],[.25,2.33],[0,2.36]].map(([x,y])=>new T.Vector2(x*(1+(o.fat-1)*Math.exp(-(((y-1.5)/.45)**2))),y));
    const lg=new T.LatheGeometry(new T.SplineCurve(pr).getPoints(40).map(p=>(p.x=Math.max(0,p.x),p)),40);lg.scale(1,1,.74);lg.computeVertexNormals();body.add(mesh(lg,o.sweater?new T.MeshStandardMaterial({map:knit(o.shirt,o.sweater),roughness:.95}):mat(o.shirt,.82)));
    const f=o.fat;
    const pz=(y)=>.74*(y>2.1?.5:.62)*(1+(f-1)*Math.exp(-(((y-1.5)/.45)**2)));
    if(o.tie){const tg=new T.PlaneGeometry(.2,.92,4,16),p=tg.attributes.position;for(let i=0;i<p.count;i++){const v=(p.getY(i)+.46)/.92,y=1.32+v*.9;p.setXYZ(i,p.getX(i)*(v<.12?v/.12:L(1.05,.55,v)),y,(pz(y)+.05+(y<1.5?.03:0)+(y>2.12?-(y-2.12)*.5:0)))}tg.computeVertexNormals();body.add(mesh(tg,new T.MeshStandardMaterial({map:tieTex(...o.tie),roughness:.6,side:2})));body.add(mesh(sph,mat(o.tie[0],.6),[0,2.2,pz(2.09)+.03],[.1,.09,.07]))}
    if(!o.sweater)for(const s of[-1,1]){const cg=new T.BoxGeometry(.3,.17,.05,3,3,1);const c=mesh(cg,mat(o.shirt,.8),[s*.17,2.27,.3],1);c.rotation.set(-.55,s*.5,-s*.5);body.add(c)}
    if(o.sweater){const hm=mesh(new T.TorusGeometry(.56*(1+(f-1)*.55),.1,12,40),mat(o.shirt,.95),[0,1.08,0]);hm.rotation.x=Math.PI/2;hm.scale.set(1,.76,1.2);const nk=mesh(new T.TorusGeometry(.27,.085,12,30),mat(o.shirt,.95),[0,2.31,0]);nk.rotation.x=Math.PI/2;nk.scale.set(1,.85,1.2);body.add(hm,nk)}const belt=mesh(new T.TorusGeometry(.575*(1+(f-1)*.55),.055,10,40),mat('#2a1a14',.5),[0,1.14,0],[1,.74,1]);belt.rotation.x=Math.PI/2;belt.scale.set(1,.74,1.4);if(!o.sweater)body.add(belt);
    if(!o.sweater)body.add(mesh(new T.BoxGeometry(.17,.12,.05),mat('#d8b04a',.3,{metalness:.6}),[0,1.14,.45*(1+(f-1)*.6)]));
    body.add(mesh(new T.CylinderGeometry(.2,.24,.4,20),skin,[0,2.42,0]));
    // skirt or hips
    if(o.girl){const sk=new T.CylinderGeometry(.5,.82,.75,28,4,true),p=sk.attributes.position;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),k=1+.045*Math.sin(a*14);p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k*.85)}sk.computeVertexNormals();body.add(mesh(sk,mat(o.pants,.8,{side:2}),[0,.82,0]))}
    else body.add(mesh(sph,mat(o.pants,.8),[0,1.02,0],[.57*(1+(f-1)*.6),.26,.44*(1+(f-1)*.6)]));
    // limbs (rebuilt every frame)
    this.limbs={};for(const s of['L','R']){this.limbs['sl'+s]=mesh(tube([V(0,0,0),V(0,.5,0),V(0,1,0)],u=>.1,10,12),mat(o.shirt,.82));this.limbs['ar'+s]=mesh(tube([V(0,0,0),V(0,.5,0),V(0,1,0)],u=>.1,16,12),o.sweater?mat(o.shirt,.95):skin);this.limbs['lg'+s]=mesh(tube([V(0,0,0),V(0,.5,0),V(0,1,0)],u=>.1,14,14),o.girl?skin:mat(o.pants,.8));this.limbs['sh'+s]=mesh(sph,mat('#15141b',.35),[0,0,0],[.2,.14,.32]);for(const k of['sl','ar'])body.add(this.limbs[k+s]);g.add(this.limbs['lg'+s],this.limbs['sh'+s]);this['h'+s]=this.hand(s==='L'?1:-1);body.add(this['h'+s])}
    // head
    const nk=this.neck=new T.Group();nk.position.set(0,2.42,0);body.add(nk);const h=this.head=new T.Group();h.position.set(0,.95,.04);nk.add(h);
    h.add(mesh(headGeo(),skin));
    for(const s of[-1,1]){const e=mesh(sph,skin,[s*.99,-.06,-.04],[.12,.22,.17]);e.rotation.z=-s*.18;h.add(e);h.add(mesh(sph,mat(new T.Color(o.skin).multiplyScalar(.72),.7),[s*1.055,-.06,.03],[.05,.13,.09]))}
    h.add(mesh(sph,skin,[0,-.13,.93],[.105,.085,.1]));
    const bt=blushTex();for(const s of[-1,1]){const pg=new T.PlaneGeometry(.42,.32,8,8),p=pg.attributes.position;for(let i=0;i<p.count;i++){const v=proj(p.getX(i)+s*.55,p.getY(i)-.3,.008);p.setXYZ(i,v.x,v.y,v.z)}const b=new T.Mesh(pg,new T.MeshBasicMaterial({map:bt,transparent:true,depthWrite:false,toneMapped:false}));h.add(b);(this.blush=this.blush||[]).push(b)}
    // eyes
    this.eyes=[];for(const s of[-1,1]){const e=new T.Group(),b=proj(s*.37,.1,-.055);e.position.copy(b);e.rotation.y=s*.3;e.rotation.x=-.04;h.add(e);
      e.add(mesh(sph,mat('#ffffff',.22,{emissive:'#ffffff',emissiveIntensity:.12}),null,[.25,.3,.15]));
      const ir=new T.Group();e.add(ir);const irm=mesh(sph,mat(o.iris,.25),null,[.145,.165,.05]);ir.add(irm);ir.add(mesh(sph,mat('#050305',.12),[0,0,.028],[.085,.1,.034]));
      const hl=new T.MeshBasicMaterial({color:'#fff',toneMapped:false});ir.add(new T.Mesh(sph,hl));ir.children[2].position.set(.05,.07,.058);ir.children[2].scale.set(.036,.042,.012);ir.add(new T.Mesh(sph,hl));ir.children[3].position.set(-.045,-.06,.055);ir.children[3].scale.set(.017,.018,.01);
      const lg=new T.Group();lg.scale.set(.275,.325,.222);e.add(lg);const lidg=new T.SphereGeometry(1,28,14,0,Math.PI*2,0,Math.PI/2),lm=mat(new T.Color(o.skin).multiplyScalar(.93),.65,{side:2});const up=mesh(lidg,lm),lo=mesh(lidg,lm);lg.add(up,lo);
      const lash=mesh(new T.TorusGeometry(1,.055,8,32,Math.PI),mat('#120c0b',.6));lash.rotation.x=Math.PI/2;up.add(lash);
      this.eyes.push({e,ir,up,lo,lg,s})}
    this.brows=[-1,1].map(s=>{const m=mesh(tube([V(0,0,0),V(.1,0,0),V(.2,0,0)],u=>.05,14,10),hair);h.add(m);return{m,s}});
    // mouth
    const mk=(n,m)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*2*3),3));const ix=[];for(let i=0;i<n-1;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);g.setIndex(ix);const o=new T.Mesh(g,m);o.frustumCulled=false;h.add(o);return o};
    this.mo=mk(25,new T.MeshBasicMaterial({color:'#4a0d14',side:2}));this.te=mk(25,new T.MeshBasicMaterial({color:'#fbf7f0',side:2}));this.to=mk(25,new T.MeshBasicMaterial({color:'#d2505a',side:2}));
    this.li=mesh(tube([V(0,0,0),V(.1,0,0),V(.2,0,0)],u=>.02,22,8),mat(new T.Color(o.skin).multiplyScalar(.5),.6));h.add(this.li);
    this.hairdo(h,hair);
    if(o.tash){for(const s of[-1,1]){const q=[.03,.17,.33,.43].map((x,i)=>proj(s*x,-.3+[0,.02,-.02,.06][i],.05));h.add(mesh(tube(q,u=>.075*Math.sin(Math.min(1,u*4+.4)*Math.PI/2)*(1-u*.75),14,10),hair))}}
    if(o.bindi)h.add(mesh(sph,mat('#c2183c',.5),proj(0,.42,.01).toArray(),[.045,.045,.02]));
    if(o.beard){const bg=new T.SphereGeometry(1,60,44),p=bg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),az=Math.abs(Math.atan2(x,z)),top=az<.45?-.62:az<1.5?L(-.62,.05,sm(.45,1.3,az)):-.9,k=sm(top+.04,top-.06,y);const s=L(.93,1.05+.03*Math.sin(az*30),k);p.setXYZ(i,x*A*tx(y)*s,y*B*s*(1+.07*k),z*C*tz(y)*s)}bg.computeVertexNormals();h.add(mesh(bg,hair))}
    if(o.glasses){for(const s of[-1,1]){const r=mesh(new T.TorusGeometry(.32,.03,10,40),mat('#20222c',.3),[s*.38,.08,1.0]);r.rotation.y=s*.22;h.add(r)}h.add(mesh(new T.BoxGeometry(.14,.035,.03),mat('#20222c',.3),[0,.1,1.05]))}
    // sunglasses (hidden until used)
    const sg=this.shades=new T.Group();for(const s of[-1,1]){const sh=new T.Shape();sh.moveTo(-.36,.2);sh.lineTo(.36,.2);sh.quadraticCurveTo(.38,-.22,.08,-.27);sh.quadraticCurveTo(-.32,-.28,-.36,.2);const r=mesh(new T.ExtrudeGeometry(sh,{depth:.05,bevelSize:.02,bevelThickness:.02,bevelSegments:3}),mat('#08080c',.08,{metalness:.4}),[s*.4,.08,1.02]);if(s<0)r.scale.x=-1,r.material.side=2;r.rotation.y=s*.24;sg.add(r);const a=mesh(new T.BoxGeometry(.04,.07,1),mat('#08080c',.2),[s*.98,.2,.5]);sg.add(a)}sg.add(mesh(new T.BoxGeometry(.2,.06,.05),mat('#08080c',.2),[0,.22,1.08]));sg.visible=false;h.add(sg);
    this.pose({})}
  hand(s){const g=new T.Group();const p=mesh(sph,this.skin,[0,-.1,0],[.155,.17,.095]);g.add(p);g.f=[];for(let i=0;i<4;i++){const f=new T.Group();f.position.set((i-1.5)*.075,-.21,0);f.add(mesh(new T.CapsuleGeometry(.043,.09,4,10),this.skin,[0,-.06,0]));const k=new T.Group();k.position.y=-.125;k.add(mesh(new T.CapsuleGeometry(.04,.07,4,10),this.skin,[0,-.045,0]));f.add(k);f.k=k;g.add(f);g.f.push(f)}
    const th=new T.Group();th.position.set(s*.12,-.07,.03);th.add(mesh(new T.CapsuleGeometry(.047,.1,4,10),this.skin,[0,-.07,0]));g.add(th);g.th=th;g.s=s;return g}
  hairdo(h,m){const o=this.o,st=o.style;
    const line=(az)=>{const a=Math.abs(az);// az 0 = front ; returns height below which there is no hair
      const front=st==='turban'?.5:st==='bowl'?.42:st==='girl'?.55:.62;return a<.75?front:a<1.35?L(front,-.02,sm(.75,1.35,a)):L(-.02,-.72,sm(1.35,2.1,a))};
    const g=new T.SphereGeometry(1,72,52),p=g.attributes.position,vol=st==='bowl'||st==='curly'?1.13:1.08;
    for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),az=Math.atan2(x,z),ln=line(az),k=sm(ln-.05,ln+.07,y);let s=L(.94,vol+(st==='quiff'?.05*Math.max(0,z)*y:0)+(.012*Math.sin(az*22+y*9)),k);p.setXYZ(i,x*A*tx(y)*s,y*B*s,z*C*tz(y)*s-(z<0?.03*k:0))}g.computeVertexNormals();h.add(mesh(g,m));
    const lock=(a,r0,r1=.012,seg=14)=>h.add(mesh(tube(a.map(q=>V(...q)),u=>L(r0,r1,u**1.3)*Math.sin(Math.min(1,u*5+.25)*Math.PI/2),seg,10),m));
    if(st==='quiff'){for(let i=0;i<9;i++){const u=i/8*2-1,x=u*.68;lock([[x*.95,.78-.18*u*u,.62-.16*u*u],[x*1.04+.06,1.12-.12*u*u,.82-.2*u*u],[x*1.1+.2,1.34-.2*u*u+(i%2)*.09,.72-.1*(i%3)]],.2)}for(let i=0;i<7;i++){const u=i/6*2-1;lock([[u*.6,1.0-.1*u*u,.2],[u*.7+.05,1.28-.12*u*u,.2],[u*.8+.2,1.42-.2*u*u,.02]],.2)}for(const s of[-1,1])lock([[s*.93,.42,.3],[s*1.0,.12,.33],[s*.96,-.16,.36]],.1)}
    if(st==='slick'){for(let i=0;i<13;i++){const u=i/12*2-1,x=u*.74,q=proj(x,.6-.05*u*u,.02),k=1-.22*u*u,sw=.1;lock([[q.x,q.y,q.z],[x*1.02+sw,.6+.56*k,.62*k+.06],[x*1.08+sw*1.6,.62+.62*k,.05],[x*1.05+sw,.55+.5*k,-.55]],.17,.09,20)}for(const s of[-1,1])lock([[s*.93,.45,.3],[s*1.0,.16,.33],[s*.97,-.08,.36]],.09)}
    if(st==='turban'){const tm=mat(o.turban||'#e07a1f',.8);const wrap=(y0,rx,rz,r,ti,z0=0)=>{const pts=[];for(let i=0;i<=10;i++){const a=i/10*Math.PI*2;pts.push(V(Math.sin(a)*rx,y0+Math.cos(a)*ti,Math.cos(a)*rz+z0))}h.add(mesh(tube(pts,()=>r,40,12),tm))};const g2=mesh(sph,tm,[0,.72,-.05],[1.05,.72,1.0]);h.add(g2);for(let i=0;i<5;i++)wrap(.56+i*.17,1.06-i*.1,1.0-i*.09,.17,.16-(i*.03),-.03);for(let i=0;i<4;i++){const u=i/3;h.add(mesh(tube([V(-.98+u*.2,.5+u*.14,.2),V(-.45+u*.2,.95+u*.1,.86-u*.08),V(.05,1.34+u*.06,.62-u*.1)],k=>.15,16,10),tm),mesh(tube([V(.98-u*.2,.5+u*.14,.2),V(.45-u*.2,.95+u*.1,.88-u*.08),V(-.05,1.34+u*.06,.64-u*.1)],k=>.15,16,10),tm))}}
    if(st==='bun'){for(let i=0;i<11;i++){const u=i/10*2-1,q=proj(u*.74,.6-.08*u*u,.01);lock([[q.x,q.y,q.z],[u*.8,.98-.1*u*u,.5],[u*.72,1.05-.15*u*u,-.2],[u*.3,.7,-.85]],.15,.1,18)}h.add(mesh(sph,m,[0,.62,-1.12],[.42,.4,.36]))}
    if(st==='uncle'){for(let i=0;i<11;i++){const u=i/10,q=proj(-.72+u*1.4,.66-.12*Math.abs(u-.5),.01);lock([[q.x,q.y,q.z],[q.x+.12,1.0-.1*Math.abs(u-.5),.55],[q.x*.9+.2,1.05-.15*Math.abs(u-.5),-.1],[q.x*.8+.15,.85,-.6]],.13,.08,16)}}
    if(st==='curly'){let sd=5;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<70;i++){const az=rn()*6.28-3.14,ln=line(az)+.02,y=L(ln,1,rn()**.8)*.99,r=Math.sqrt(1-Math.min(.999,y*y));h.add(mesh(sph,m,[Math.sin(az)*r*1.09*tx(y),y*1.13,Math.cos(az)*r*1.0],.15+rn()*.07))}}
    if(st==='bowl'){for(let i=0;i<13;i++){const u=i/12*2-1,x=u*.86,q=proj(x*.98,.62,.05),q2=proj(x*.97,.36+.03*(i%2),.07);lock([[x*.7,1.0,.45],[q.x,q.y+.05,q.z+.03],[q2.x,q2.y,q2.z]],.13,.05)}}
    if(st==='girl'){for(let i=0;i<9;i++){const u=i/8,q=proj(-.72+u*1.35,.62-.1*Math.abs(u-.35),.05);lock([[-.1+u*.2,1.1,.3],[q.x*.8,.92,q.z*.95+.1],[q.x,q.y-.06,q.z+.02]],.15,.04)}for(const s of[-1,1]){lock([[s*.9,.5,.2],[s*1.02,.1,.25],[s*.98,-.3,.28]],.12);const pn=[];for(let i=0;i<7;i++)h.add(mesh(sph,m,[s*(1.02+.1*Math.sin(i*.5)),-.35-i*.17,-.15],[.17-.012*i,.13,.17-.012*i]));h.add(mesh(sph,mat('#B3123F',.5),[s*1.12,-1.47,-.15],[.13,.09,.13]))}}}
  arm(s,target,pole){const sx=s==='L'?1:-1,sh=V(sx*.56*(1+(this.o.fat-1)*.15),2.02,0),t=V(...target);let l1=.6,l2=.6,d=t.clone().sub(sh),D=Math.min(d.length(),l1+l2-.02);d.normalize();const hand=sh.clone().add(d.clone().multiplyScalar(D)),a=(l1*l1-l2*l2+D*D)/(2*D),hh=Math.sqrt(Math.max(0,l1*l1-a*a));let po=V(...(pole||[sx*.8,-.6,-.5]));po.sub(d.clone().multiplyScalar(po.dot(d))).normalize();const el=sh.clone().add(d.clone().multiplyScalar(a)).add(po.multiplyScalar(hh));
    const S=sh.clone().add(V(-sx*.08,-.02,0)),m1=sh.clone().lerp(el,.55);
    tube([S,sh.clone().lerp(el,.35),m1.clone().lerp(el,.35)],u=>L(.21,.205,u)*(u<.02?.5:1),10,12,this.limbs['sl'+s].geometry);
    tube([sh.clone().lerp(el,.45),el.clone().lerp(sh,.12),el.clone().lerp(hand,.14),hand],u=>L(.135,.1,u),16,12,this.limbs['ar'+s].geometry);
    const f=hand.clone().sub(el).normalize(),H=this['h'+s];H.position.copy(hand);H.quaternion.setFromUnitVectors(V(0,-1,0),f);return H}
  pose(p){const q={x:0,y:0,z:0,ry:0,rx:0,rz:0,lean:0,twist:0,head:[0,0,0],L:[.75,1.0,.12],R:[-.75,1.0,.12],pL:null,pR:null,hL:'relax',hR:'relax',rL:0,rR:0,brow:0,browA:0,open:1,gx:0,gy:0,sq:0,m:0,w:1,sm:.35,feetL:[.26,0,.05],feetR:[-.26,0,.05],shades:0,stretch:1,blush:.6,iris:1,...p};this.q=q;
    this.g.position.set(q.x,q.y,q.z);this.g.rotation.set(q.rx,q.ry,q.rz);this.g.scale.set(1/Math.sqrt(q.stretch),q.stretch,1/Math.sqrt(q.stretch));
    this.body.rotation.set(q.lean,q.twist,0);this.neck.rotation.set(q.head[0],q.head[1],q.head[2]);
    for(const s of['L','R']){const H=this.arm(s,q[s],q['p'+s]);H.rotateY(q['r'+s]);const m=q['h'+s],c={relax:[.35,.35,.4,.45],fist:[1.6,1.6,1.6,1.6],point:[.05,1.6,1.6,1.6],open:[-.05,-.05,-.05,-.05],hold:[.9,.9,.9,.9]}[m];// finger order: index sits on the thumb side
      H.f.forEach((f,i)=>{const k=H.s>0?3-i:i,cc=c[k];f.rotation.set(-cc,0,(m==='open'?(i-1.5)*.16:0));f.k.rotation.x=-cc*1.05});H.th.rotation.set(m==='fist'||m==='point'?-.9:0,0,H.s*(m==='open'?1.0:m==='fist'||m==='point'?-.35:.45));
      const sx=s==='L'?1:-1,ft=q[s==='L'?'feetL':'feetR'],hip=V(sx*.27,1.0,0),fo=V(ft[0],ft[1]+.2,ft[2]-.05),kn=hip.clone().lerp(fo,.5).add(V(0,0,.05+.35*Math.max(0,1-hip.distanceTo(fo)/.82)));tube([hip,kn,fo],u=>this.o.girl?L(.17,.12,u):L(.25,.185,u),14,14,this.limbs['lg'+s].geometry);this.limbs['sh'+s].position.set(ft[0],ft[1]+.12,ft[2]+.08)}
    // eyes
    for(const e of this.eyes){e.ir.position.set(q.gx*.085,q.gy*.1,.15*Math.sqrt(1-(q.gx*.34)**2-(q.gy*.33)**2)-.024);e.ir.rotation.set(-q.gy*.3,q.gx*.4,0);e.ir.scale.set(q.iris,q.iris,1);const o=q.open;e.up.rotation.x=L(.12,-1.5,cl(o*.8));e.lo.rotation.x=Math.PI+L(.05,1.25,cl(1-q.sq*.75)*cl(o*1.5));e.lg.rotation.z=-e.s*q.browA*.32;e.e.scale.y=o>1?L(1,1.16,cl(o-1)):1;e.e.scale.x=o>1?L(1,1.07,cl(o-1)):1}
    for(const b of this.brows){const s=b.s,y=.53+q.brow*.17,an=q.browA;const P=(u)=>{const x=s*L(.14,.62,u);return proj(x,y+L(-.17*an,.1*an,u)+.05*Math.sin(u*Math.PI)*(1-Math.max(0,an)*.7)-(u>.8?.03:0),.05)};tube([P(0),P(.35),P(.7),P(1)],u=>.062*Math.sin(Math.min(1,u*4+.35)*Math.PI/2)*L(1,.45,u**2),14,10,b.m.geometry)}
    // mouth
    const n=25,w=.3*q.w,mo=cl(q.m,0,1.2),y0=-.47+.05*mo;const up=[],lo=[],fl=[];const f=(u)=>{const x=w*u,mid=y0+q.sm*.17*(u*u-.35);return[x,mid+mo*.07*(1-u*u),mid-mo*.34*(1-Math.abs(u)**2.6)]};
    const set=(o,fa)=>{const P=o.geometry.attributes.position;for(let i=0;i<n;i++){const u=i/(n-1)*2-1,[a,b]=fa(u);P.setXYZ(i*2,a.x,a.y,a.z);P.setXYZ(i*2+1,b.x,b.y,b.z)}P.needsUpdate=true};
    set(this.mo,u=>{const[x,a,b]=f(u);return[proj(x,a,.03),proj(x,b,.03)]});
    const vis=mo>.06;this.mo.visible=this.te.visible=this.to.visible=vis;
    set(this.te,u=>{const[x,a,b]=f(u*.9);return[proj(x,a,.04),proj(x,Math.max(b,a-Math.min(.085,(a-b)*.42)),.04)]});
    set(this.to,u=>{const[x,a,b]=f(u*.62),g=a-b;return[proj(x,b+g*.34*(1-u*u),.036),proj(x,b+.004,.036)]});
    tube([-1,-.66,-.33,0,.33,.66,1].map(u=>{const[x,a]=f(u);return proj(x,a,.03)}),u=>.022,22,8,this.li.geometry);
    this.blush.forEach(b=>b.material.opacity=q.blush);
    this.shades.visible=q.shades>0;this.shades.position.y=(1-q.shades)*2.6}
}
