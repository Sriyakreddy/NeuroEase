
/*
Content script: runs a demo axe-core scan (requires axe-core available).
This demo tries to load axe-core from the CDN and run it on the page.
*/
(function(){
  async function loadAxeAndRun(){
    try{
      if(!window.axe){
        const s = document.createElement('script');
        s.src = 'https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.6.3/axe.min.js';
        s.onload = runAxe;
        document.head.appendChild(s);
      }else{
        runAxe();
      }
    }catch(e){
      console.error('Axe load error', e);
    }
  }
  function runAxe(){
    try{
      window.axe.run(document, {runOnly: {type: 'tag', values: ['wcag2aa','wcag21aa']}}, function(err, results){
        if(err){
          console.error(err);
        } else {
          // send message using window.postMessage which the popup listens for via content script injection
          window.postMessage({source:'neuroease-axe', payload: results}, '*');
        }
      });
    }catch(e){
      console.error('Axe run failed', e);
    }
  }
  loadAxeAndRun();
})();
