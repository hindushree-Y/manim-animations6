<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{ topic.title }} – VisualMind</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#050510;
  --surface:#0c0c1e;
  --border:rgba(255,255,255,0.08);
  --text:#e8e8f0;
  --muted:#6b6b8a;
  --accent:{{ topic.color }};
}
body{
  background:var(--bg);color:var(--text);
  font-family:'Space Grotesk',sans-serif;
  min-height:100vh;overflow-x:hidden;
}
.bg-fx{
  position:fixed;inset:0;pointer-events:none;z-index:0;
  background:
    radial-gradient(ellipse 70% 50% at 50% 0%,{{ topic.color }}18 0%,transparent 60%),
    radial-gradient(ellipse 50% 40% at 20% 80%,rgba(59,130,246,0.07) 0%,transparent 60%);
}
.wrap{position:relative;z-index:1;max-width:1280px;margin:0 auto;padding:0 24px}

/* ── Nav ─────────────────────────────────────────── */
nav{
  display:flex;align-items:center;gap:16px;
  padding:18px 0;border-bottom:1px solid var(--border);
}
.logo{
  font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;
  background:linear-gradient(90deg,#7c3aed,#3b82f6,#10b981);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  text-decoration:none;
}
.back-btn{
  display:inline-flex;align-items:center;gap:6px;
  color:var(--muted);text-decoration:none;font-size:0.85rem;
  padding:6px 14px;border-radius:8px;border:1px solid var(--border);
  transition:color .2s,border-color .2s;margin-left:auto;
}
.back-btn:hover{color:var(--text);border-color:rgba(255,255,255,0.2)}

/* ── Player layout ───────────────────────────────── */
.player-layout{
  display:grid;
  grid-template-columns:1fr 320px;
  gap:24px;
  padding:32px 0 60px;
}
@media(max-width:900px){.player-layout{grid-template-columns:1fr}}

/* ── Video column ────────────────────────────────── */
.video-col{}

.video-header{margin-bottom:18px}
.topic-badge{
  display:inline-flex;align-items:center;gap:8px;
  font-size:0.72rem;letter-spacing:2px;text-transform:uppercase;
  color:var(--accent);border:1px solid {{ topic.color }}44;
  padding:4px 14px;border-radius:20px;
  background:{{ topic.color }}0f;margin-bottom:12px;
}
.video-title{
  font-family:'Syne',sans-serif;font-size:2rem;font-weight:800;
  letter-spacing:-0.5px;margin-bottom:8px;
}
.video-desc{font-size:0.9rem;color:var(--muted);line-height:1.6}

/* ── The player box ──────────────────────────────── */
.player-box{
  background:rgba(0,0,0,0.6);
  border:1px solid var(--border);
  border-radius:20px;
  overflow:hidden;
  position:relative;
  aspect-ratio:16/9;
}
.player-box video{
  width:100%;height:100%;object-fit:contain;
  background:#000;
}

/* ── Render screen (shown when video not ready) ───── */
.render-screen{
  display:flex;align-items:center;justify-content:center;flex-direction:column;
  gap:18px;position:absolute;inset:0;
  background:linear-gradient(135deg,#0a0020,#050510);
  text-align:center;padding:40px;
}
.render-icon{font-size:3.5rem;margin-bottom:4px}
.render-title{font-family:'Syne',sans-serif;font-size:1.3rem;font-weight:800}
.render-sub{font-size:0.85rem;color:var(--muted);max-width:300px;line-height:1.6}
.progress-track{
  width:260px;height:6px;
  background:rgba(255,255,255,0.06);border-radius:3px;overflow:hidden;
}
.progress-fill{
  height:100%;border-radius:3px;
  background:linear-gradient(90deg,{{ topic.color }},#3b82f6);
  transition:width .5s ease;width:5%;
}
.render-pct{font-size:0.8rem;color:var(--muted)}
.render-btn{
  display:inline-flex;align-items:center;gap:8px;
  padding:11px 28px;border-radius:12px;border:none;cursor:pointer;
  font-size:0.9rem;font-weight:600;font-family:'Space Grotesk',sans-serif;
  background:linear-gradient(90deg,{{ topic.color }},{{ topic.color }}99);
  color:#fff;transition:opacity .2s,transform .2s;
}
.render-btn:hover{opacity:0.88;transform:scale(1.04)}
.render-btn:disabled{opacity:0.5;cursor:not-allowed;transform:none}

/* ── Info panel ──────────────────────────────────── */
.info-col{}

.info-card{
  background:var(--surface);border:1px solid var(--border);
  border-radius:16px;padding:22px;margin-bottom:16px;
}
.info-card-title{
  font-size:0.7rem;letter-spacing:2px;text-transform:uppercase;
  color:var(--muted);margin-bottom:14px;font-weight:600;
}
.info-row{
  display:flex;justify-content:space-between;align-items:center;
  padding:9px 0;border-bottom:1px solid var(--border);font-size:0.85rem;
}
.info-row:last-child{border-bottom:none}
.info-key{color:var(--muted)}
.info-val{color:var(--text);font-weight:500}
.info-val.ready{color:#22c55e}
.info-val.pending{color:#f59e0b}

/* ── Other topics ────────────────────────────────── */
.other-topics{display:flex;flex-direction:column;gap:10px}
.topic-row{
  display:flex;align-items:center;gap:14px;
  padding:12px 16px;border-radius:12px;
  border:1px solid var(--border);
  text-decoration:none;color:var(--text);
  transition:border-color .2s,background .2s;
  background:var(--surface);
}
.topic-row:hover{
  border-color:rgba(255,255,255,0.18);
  background:rgba(255,255,255,0.04);
}
.topic-row.active{
  border-color:{{ topic.color }}55;
  background:{{ topic.color }}0a;
}
.topic-row-icon{font-size:1.5rem;width:32px;text-align:center}
.topic-row-info{}
.topic-row-name{font-size:0.88rem;font-weight:600;margin-bottom:2px}
.topic-row-sub{font-size:0.72rem;color:var(--muted)}

/* ── Spinner ─────────────────────────────────────── */
.spinner{
  width:40px;height:40px;border-radius:50%;
  border:3px solid rgba(255,255,255,0.1);
  border-top-color:{{ topic.color }};
  animation:spin .8s linear infinite;
}
@keyframes spin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div class="bg-fx"></div>

<div class="wrap">
  <!-- Nav -->
  <nav>
    <a href="/" class="logo">VisualMind</a>
    <a href="/" class="back-btn">
      ← All Topics
    </a>
  </nav>

  <div class="player-layout">
    <!-- LEFT: video -->
    <div class="video-col">
      <div class="video-header">
        <div class="topic-badge">{{ topic.icon }} {{ topic.subject }}</div>
        <div class="video-title">{{ topic.title }}</div>
        <div class="video-desc">{{ topic.desc }}</div>
      </div>

      <div class="player-box" id="playerBox">

        {% if vid_exists %}
        <!-- Video ready: show player directly -->
        <video id="mainVideo" controls autoplay>
          <source src="/static/videos/{{ topic.id }}.mp4" type="video/mp4">
        </video>
        {% else %}
        <!-- Video not ready: show render screen -->
        <div class="render-screen" id="renderScreen">
          <div class="render-icon">{{ topic.icon }}</div>
          <div class="render-title">Animation Not Rendered Yet</div>
          <div class="render-sub">
            Click below to generate this animation using Manim.
            Rendering takes 30–90 seconds.
          </div>
          <button class="render-btn" id="renderBtn" onclick="startRender()">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>
            Generate Animation
          </button>
          <div class="progress-track" id="progressTrack" style="display:none">
            <div class="progress-fill" id="progressFill"></div>
          </div>
          <div class="render-pct" id="renderPct" style="display:none">0%</div>
          <div class="spinner" id="renderSpinner" style="display:none"></div>
        </div>
        {% endif %}

      </div><!-- /player-box -->
    </div><!-- /video-col -->

    <!-- RIGHT: sidebar -->
    <div class="info-col">
      <!-- Info card -->
      <div class="info-card">
        <div class="info-card-title">Video Info</div>
        <div class="info-row">
          <span class="info-key">Subject</span>
          <span class="info-val" style="color:{{ topic.color }}">{{ topic.subject }}</span>
        </div>
        <div class="info-row">
          <span class="info-key">Duration</span>
          <span class="info-val">{{ topic.duration }}</span>
        </div>
        <div class="info-row">
          <span class="info-key">Engine</span>
          <span class="info-val">Manim CE</span>
        </div>
        <div class="info-row">
          <span class="info-key">Quality</span>
          <span class="info-val">720p · 30fps</span>
        </div>
        <div class="info-row">
          <span class="info-key">Status</span>
          <span class="info-val {% if vid_exists %}ready{% else %}pending{% endif %}" id="statusVal">
            {% if vid_exists %}✓ Ready{% else %}⏳ Pending{% endif %}
          </span>
        </div>
      </div>

      <!-- Other topics -->
      <div class="info-card">
        <div class="info-card-title">More Topics</div>
        <div class="other-topics">
          {% for t in topics %}
          <a href="/play/{{ t.id }}"
             class="topic-row {% if t.id == topic.id %}active{% endif %}">
            <span class="topic-row-icon">{{ t.icon }}</span>
            <span class="topic-row-info">
              <div class="topic-row-name">{{ t.title }}</div>
              <div class="topic-row-sub">{{ t.subject }} · {{ t.duration }}</div>
            </span>
          </a>
          {% endfor %}
        </div>
      </div>
    </div><!-- /info-col -->
  </div><!-- /player-layout -->
</div><!-- /wrap -->

<script>
const TOPIC_ID = "{{ topic.id }}";
let pollTimer = null;

async function startRender(){
  const btn = document.getElementById('renderBtn');
  btn.disabled = true;
  btn.textContent = 'Starting…';
  document.getElementById('progressTrack').style.display='block';
  document.getElementById('renderPct').style.display='block';
  document.getElementById('renderSpinner').style.display='block';

  await fetch('/api/render/'+TOPIC_ID, {method:'POST'});
  pollTimer = setInterval(pollStatus, 2000);
}

async function pollStatus(){
  const res = await fetch('/api/status/'+TOPIC_ID);
  const data = await res.json();

  if(data.status==='done'){
    clearInterval(pollTimer);
    setProgress(100);
    document.getElementById('statusVal').textContent='✓ Ready';
    document.getElementById('statusVal').className='info-val ready';
    // Replace render screen with video player
    setTimeout(()=>{
      const box = document.getElementById('playerBox');
      box.innerHTML = '<video id="mainVideo" controls autoplay style="width:100%;height:100%;object-fit:contain;background:#000"><source src="/static/videos/'+TOPIC_ID+'.mp4" type="video/mp4"></video>';
    }, 500);
  } else if(data.status==='error'){
    clearInterval(pollTimer);
    document.querySelector('.render-sub').textContent = '❌ Error: '+(data.error||'Unknown error');
    document.querySelector('.render-sub').style.color='#f87171';
    document.getElementById('renderSpinner').style.display='none';
  } else {
    setProgress(data.progress||10);
  }
}

function setProgress(pct){
  const fill = document.getElementById('progressFill');
  const lbl  = document.getElementById('renderPct');
  if(fill) fill.style.width = pct+'%';
  if(lbl)  lbl.textContent = Math.round(pct)+'%';
}

// If video is already there, auto-start polling to update status badge
{% if not vid_exists %}
// Auto-check if render was already triggered (e.g. page reload during render)
(async()=>{
  const res = await fetch('/api/status/'+TOPIC_ID);
  const data = await res.json();
  if(data.status==='rendering'){
    document.getElementById('renderBtn').disabled=true;
    document.getElementById('renderBtn').textContent='Rendering…';
    document.getElementById('progressTrack').style.display='block';
    document.getElementById('renderPct').style.display='block';
    document.getElementById('renderSpinner').style.display='block';
    pollTimer = setInterval(pollStatus, 2000);
  }
})();
{% endif %}
</script>
</body>
</html>
