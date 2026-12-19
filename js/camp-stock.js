/* 合宿限定シャツ：Stripeの実際の残り数（data/camp-stock.json）で表示を更新する */
(function(){
  var lang=(document.documentElement.lang||'ja').slice(0,2);
  var T={ja:['残り{n}','売り切れ'],en:['{n} left','Sold out'],zh:['剩{n}件','售罄'],ko:['{n}장 남음','품절']}[lang]||['残り{n}','売り切れ'];
  var src=window.CAMP_STOCK_URL||'/data/camp-stock.json';
  fetch(src+'?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(d){
    if(!d||!d.items)return;
    document.querySelectorAll('a.cv').forEach(function(a){
      var it=d.items[a.getAttribute('href')]; if(!it)return;
      var sm=a.querySelector('small'), b=a.querySelector('b');
      if(it.left>0){ if(sm)sm.textContent=T[0].replace('{n}',it.left); return; }
      var s=document.createElement('span'); s.className='cv off soldout';
      s.innerHTML='<b></b><small></small>'; s.querySelector('b').textContent=b?b.textContent:''; s.querySelector('small').textContent=T[1];
      a.parentNode.replaceChild(s,a);
    });
  }).catch(function(){});
})();
