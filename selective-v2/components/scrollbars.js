/* Selective scrollbars: a scrolling area shows its thin scrollbar while you scroll it or move the pointer over it, and for a second after (see bundle.css). Load once per page. */
(function(){
  var hold=new WeakMap(), cur=null, raf=0, lx=0, ly=0, root=document.documentElement;
  function mark(el){ if(!el)return; el.setAttribute('data-scrolling',''); clearTimeout(hold.get(el)); hold.set(el,setTimeout(function(){ el.removeAttribute('data-scrolling'); if(cur===el)cur=null; },900)); }
  function scroller(el){ while(el&&el.nodeType===1&&el!==root&&el!==document.body){ var cs=getComputedStyle(el), oy=cs.overflowY, ox=cs.overflowX;
      if(((oy==='auto'||oy==='scroll')&&el.scrollHeight>el.clientHeight+1)||((ox==='auto'||ox==='scroll')&&el.scrollWidth>el.clientWidth+1))return el; el=el.parentElement; }
    return root.scrollHeight>root.clientHeight+1?root:null; }
  document.addEventListener('scroll',function(e){ mark(e.target===document?root:e.target); },true);
  document.addEventListener('pointermove',function(e){ lx=e.clientX; ly=e.clientY; if(raf)return; raf=requestAnimationFrame(function(){ raf=0; var t=document.elementFromPoint(lx,ly), s=t&&scroller(t); if(s!==cur&&cur){ clearTimeout(hold.get(cur)); cur.removeAttribute('data-scrolling'); } cur=s; mark(s); }); },{passive:true});
})();
