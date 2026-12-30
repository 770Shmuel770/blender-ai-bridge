const request = document.getElementById('request');
const feedback = document.getElementById('feedback');
document.getElementById('prepare').addEventListener('click', () => {
  const value = request.value.trim();
  if (!value) {
    feedback.textContent = 'כתוב קודם מה תרצה ליצור.';
    request.focus();
    return;
  }
  feedback.textContent = 'הבקשה נשמרה בדף הזה בלבד. חיבור לשרת ול־Blender יתווסף בשלב הבא.';
});