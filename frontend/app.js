// NOTE: Replace firebaseConfig placeholders with your Firebase project values.
const firebaseConfig = {
  apiKey: "REPLACE_FIREBASE_API_KEY",
  authDomain: "REPLACE_FIREBASE_AUTH_DOMAIN",
  projectId: "REPLACE_FIREBASE_PROJECT_ID",
};

// Initialize Firebase
firebase.initializeApp(firebaseConfig);
const auth = firebase.auth();
const db = firebase.firestore();

const loginBtn = document.getElementById('loginBtn');
const logoutBtn = document.getElementById('logoutBtn');
const dashboard = document.getElementById('dashboard');
const loginSection = document.getElementById('login-section');
const usernameEl = document.getElementById('username');
const stressScoreEl = document.getElementById('stressScore');
const riskIndicatorEl = document.getElementById('riskIndicator');
const scheduleList = document.getElementById('scheduleList');
const chatOutput = document.getElementById('chatOutput');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');

loginBtn.onclick = () => {
  const provider = new firebase.auth.GoogleAuthProvider();
  auth.signInWithPopup(provider).catch(err=>alert(err.message));
};

logoutBtn.onclick = () => auth.signOut();

auth.onAuthStateChanged(async user => {
  if (user) {
    loginSection.style.display = 'none';
    dashboard.style.display = 'block';
    usernameEl.innerText = user.displayName || user.email;
    loadDashboard(user.uid);
  } else {
    loginSection.style.display = 'block';
    dashboard.style.display = 'none';
  }
});

async function loadDashboard(uid) {
  try {
    const logs = await db.collection('users').doc(uid)
              .collection('stress_logs')
              .orderBy('timestamp', 'desc')
              .limit(1).get();
    if (!logs.empty) {
      const d = logs.docs[0].data();
      stressScoreEl.innerText = d.stress_score || '-';
      const s = d.stress_score || 0;
      riskIndicatorEl.innerText = s>70? 'HIGH ⚠️' : s>40?'MODERATE':'LOW';
    } else {
      stressScoreEl.innerText = '-';
      riskIndicatorEl.innerText = '-';
    }

    // sample schedule - will be replaced by backend events
    scheduleList.innerHTML = '<li>Mon 4pm - Pomodoro (DSA)</li><li>Wed 6pm - Wellness Walk</li><li>Sat 10am - Revision</li>';
  } catch (e) {
    console.error(e);
  }
}

sendBtn.onclick = async () => {
  const text = userInput.value.trim();
  if (!text) return;
  chatOutput.innerHTML += `<p><b>You:</b> ${text}</p>`;
  userInput.value = '';
  try {
    const res = await fetch('http://localhost:8000/agent', {
      method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ message: text })
    });
    const j = await res.json();
    chatOutput.innerHTML += `<p><b>Agent:</b> ${j.reply}</p>`;
    chatOutput.scrollTop = chatOutput.scrollHeight;
  } catch (err) {
    chatOutput.innerHTML += `<p style="color:red;"><b>Error:</b> Could not reach backend.</p>`;
  }
};
