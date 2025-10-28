
chrome.runtime.onInstalled.addListener(()=>{
  chrome.contextMenus.create({
    id: 'neuroease_summarize',
    title: 'NeuroEase: Summarize selected text',
    contexts: ['selection']
  });
  chrome.contextMenus.create({
    id: 'neuroease_rewrite',
    title: 'NeuroEase: Rewrite selected text (professional)',
    contexts: ['selection']
  });
});

chrome.contextMenus.onClicked.addListener((info, tab) => {
  if(info.menuItemId === 'neuroease_summarize' || info.menuItemId === 'neuroease_rewrite'){
    const action = info.menuItemId === 'neuroease_summarize' ? 'summarize' : 'rewrite';
    chrome.scripting.executeScript({
      target: {tabId: tab.id},
      func: (selectedText, action) => {
        navigator.clipboard.writeText(selectedText).then(()=>{
          alert('Selected text copied. Open NeuroEase popup to run: ' + action);
        });
      },
      args: [info.selectionText, action]
    });
  }
});
