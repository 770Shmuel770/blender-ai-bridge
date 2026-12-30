const request = document.getElementById('request');
const feedback = document.getElementById('feedback');
const statusText = document.getElementById('connectionText');
const statusDot = document.getElementById('connectionDot');
const API = 'http://127.0.0.1:8765';

async function checkConnection() {
  try {
    const response = await fetch(API + '/api/health', {cache: 'no-store'});
    if (!response.ok) throw new Error('offline');
    await response.json();
    statusText.textContent = 'השרת המקומי מחובר';
    statusDot.classList.add('online');
    feedback.textContent = 'החיבור למחשב פעיל. אפשר לשלוח בקשות מקומיות.';
  } catch {
    statusText.textContent = 'השרת המקומי לא פועל';
    statusDot.classList.remove('online');
    feedback.textContent = 'כדי להתחבר, הפעל במחשב את bridge_server.py והשאר את החלון פתוח.';
  }
}

document.getElementById('checkConnection').addEventListener('click', checkConnection);
document.getElementById('prepare').addEventListener('click', async () => {
  const prompt = request.value.trim();
  if (!prompt) {
    feedback.textContent = 'כתוב קודם מה תרצה ליצור.';
    request.focus();
    return;
  }
  feedback.textContent = 'שולח בקשה למחשב המקומי...';
  try {
    const response = await fetch(API + '/api/request', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({prompt})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'לא ניתן לשלוח');
    feedback.textContent = 'הבקשה הגיעה לשרת המקומי. בשלב הבא נחבר אותה ישירות לתוסף Blender.';
    await checkConnection();
  } catch {
    feedback.textContent = 'לא נמצא שרת מקומי. הפעל את local_bridge/bridge_server.py במחשב ונסה שוב.';
  }
});
checkConnection();
