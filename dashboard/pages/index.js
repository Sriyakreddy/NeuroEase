
export default function Home() {
  async function fetchSummary() {
    const res = await fetch('http://localhost:8000/api/summarize', {
      method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({text:'This is a demo text to summarize for NeuroEase dashboard.'})
    });
    const json = await res.json();
    alert('Demo summary: ' + (json.summary || JSON.stringify(json)));
  }
  return (
    <main style={{fontFamily:'Arial, sans-serif', padding:24}}>
      <h1>NeuroEase Dashboard (Demo)</h1>
      <p>This is a simple Next.js dashboard scaffold. Click below to call the local backend.</p>
      <button onClick={fetchSummary} style={{padding:'8px 12px'}}>Run Demo Summarize</button>
    </main>
  );
}
