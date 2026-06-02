import React, { useState, useRef, useEffect } from "react";

const API = "http://localhost:5000/api";

// ─── Translations ─────────────────────────────────────────────────
const T = {
  en: {
    appSubtitle: "AI-Powered Disease Detection System",
    login: "Login", signup: "Sign Up",
    fullName: "Full Name", email: "Email Address", password: "Password",
    role: "Role", farmer: "Farmer", agriOfficer: "Agricultural Officer",
    createAccount: "Create Account", defaultAdmin: "Default admin: admin@tomato.com / admin123",
    farmerPortal: "Farmer Portal", officerPortal: "Officer Portal",
    detectDisease: "Detect Disease", myPredictions: "My Predictions",
    dashboard: "Dashboard", manageUsers: "Manage Users", treatments: "Treatments",
    logout: "Logout",
    // Predict
    diseaseDetection: "Disease Detection",
    diseaseDetectionSub: "Upload a tomato leaf image for AI-powered diagnosis",
    dropImage: "Drop leaf image here", orClick: "or click to browse",
    change: "Change", clear: "Clear", analyzeDisease: "🔍 Analyze Disease", analyzing: "Analyzing...",
    howItWorks: "How It Works",
    step1: "Upload a clear photo of the tomato leaf",
    step2: "AI analyzes patterns and symptoms",
    step3: "Get instant disease diagnosis",
    step4: "View treatment recommendations",
    plantHealthy: "Plant is Healthy!", diseaseDetected: "Disease Detected",
    predictedDisease: "Predicted Disease", confidence: "Confidence",
    description: "📋 Description", treatment: "💊 Treatment", prevention: "🛡️ Prevention",
    allProbabilities: "All Class Probabilities",
    analyzeAnother: "← Analyze Another Image",
    downloadReport: "⬇️ Download Report",
    // History
    myPredictionsTitle: "My Predictions",
    myPredictionsSub: "History of all your disease analyses",
    noPredictions: "No predictions yet. Upload a leaf image to get started!",
    // Dashboard
    systemDashboard: "System Dashboard",
    systemDashboardSub: "Monitor system performance and usage",
    totalFarmers: "Total Farmers", totalPredictions: "Total Predictions",
    diseasedCases: "Diseased Cases", healthyCases: "Healthy Cases",
    diseaseDistribution: "Disease Distribution",
    last7Days: "Last 7 Days Activity",
    noData: "No data yet.", noActivity: "No recent activity.",
    // Users
    manageUsersTitle: "Manage Users",
    manageUsersSub: "View and manage registered farmers",
    name: "Name", emailCol: "Email", roleCol: "Role", predictions: "Predictions",
    joined: "Joined", status: "Status", actions: "Actions",
    active: "Active", inactive: "Inactive",
    disable: "Disable", enable: "Enable", deleteBtn: "Delete",
    deleteConfirm: "Delete this user?",
    userUpdated: "User status updated.", userDeleted: "User deleted.",
    // Treatments
    treatmentsTitle: "Treatment Recommendations",
    treatmentsSub: "Update disease descriptions and treatment advice",
    editing: "✏️ Editing", saveChanges: "💾 Save Changes", cancel: "Cancel",
    lastUpdated: "Last updated", treatmentUpdated: "Treatment updated successfully!",
    editBtn: "✏️ Edit",
    // Report
    reportTitle: "TomatoGuard — My Disease Report",
    reportGenerated: "Report generated on",
    reportProfile: "Profile Information",
    reportHistory: "Prediction History",
    reportRecs: "Disease Recommendations",
    noRecs: "No disease-specific recommendations (all predictions healthy).",
    // Signup
    firstName: "First Name", lastName: "Last Name", nid: "National ID (NID)", phoneNumber: "Phone Number",
    signupNote: "A password will be generated and sent to your email.",
    // Location
    province: "Province", district: "District", sector: "Sector", cell: "Cell", village: "Village",
    selectProvince: "-- Select Province --", selectDistrict: "-- Select District --",
    selectSector: "-- Select Sector --", selectCell: "-- Select Cell --", selectVillage: "-- Select Village --",
    locationInfo: "Location Information",
    // Add Officer
    addOfficer: "+ Add Agri-Officer", addOfficerTitle: "Add New Agri-Officer", addOfficerBtn: "Create Account",
    locationCol: "Location",
    forgotPassword: "Forgot Password?", enterOtp: "Enter OTP", sendOtp: "Send OTP", resetPasswordBtn: "Reset Password", newPassword: "New Password", optPrompt: "Enter OTP sent to your email", otpSentAlert: "OTP has been sent to your email.", resetSuccessAlert: "Password successfully reset!",
    // Profile & About
    profile: "Profile", profileSub: "View your information and update your password.",
    personalInfo: "Personal Information", systemRole: "System Role",
    changePasswordTitle: "Change Password", currentPassword: "Current Password", confirmNewPassword: "Confirm New Password",
    updatePasswordBtn: "Update Password", passwordUpdated: "Password updated successfully!",
    pwdMismatch: "New passwords do not match.", pwdLength: "New password must be at least 6 characters.",
    aboutUs: "About Us", aboutTitle: "About TomatoGuard", aboutSub: "Learn more about our mission and technology.",
    ourMission: "Our Mission", howItWorksTitle: "How It Works", contactSupport: "Contact Support",
    missionText: "TomatoGuard was developed to empower farmers with cutting-edge Artificial Intelligence technology. Our mission is to help you detect tomato plant diseases early, prevent crop loss, and improve overall yield quality. By combining deep learning with local agricultural expertise, we provide instant, accurate diagnoses straight to your device.",
    howItWorksText: "Using a Convolutional Neural Network (CNN) trained on thousands of plant leaf images, TomatoGuard can accurately identify common tomato diseases such as Early Blight, Late Blight, Leaf Mold, and more. Simply upload a clear photo of a tomato leaf, and our system will analyze its patterns and symptoms in seconds.",
    supportText: "If you need assistance or want to report an issue, please contact our agricultural officers or administrators directly through the platform, or email us at ",
    // District Reports
    districtReports: "District Reports",
    districtReportsSub: "Submit and view district reports",
    submitNewReport: "+ Submit New Report",
    reportTitleLabel: "Report Title",
    reportPeriod: "Report Period",
    reportContent: "Report Content",
    reportContentPlaceholder: "Describe disease trends, observations, and recommendations...",
    submitReport: "Submit Report",
    weekly: "Weekly",
    monthly: "Monthly",
    quarterly: "Quarterly",
    annual: "Annual",
    reportSubmitted: "Report submitted successfully!",
    reportDeleted: "Report deleted successfully!",
    deleteReport: "Delete Report",
    deleteReportConfirm: "Delete this report?",
    submittedAt: "Submitted",
    statistics: "Statistics",
    reportContentLabel: "Report Content",
    noReports: "No reports submitted yet."
  },
  rw: {
    appSubtitle: "Sisitemu y'Imikorere y'Ubwonko bw'Ikoranabuhanga",
    login: "Injira", signup: "Iyandikishe",
    fullName: "Amazina Yuzuye", email: "Aderesi ya Email", password: "Ijambo Ryibanga",
    role: "Uruhare", farmer: "Umuhinzi", agriOfficer: "Umukozi w'Ubuhinzi",
    createAccount: "Fungura Konti", defaultAdmin: "Admin nkurikije: admin@tomato.com / admin123",
    farmerPortal: "Irembo ry'Umuhinzi", officerPortal: "Irembo ry'Umukozi",
    detectDisease: "Shaka Indwara", myPredictions: "Ibisubizo Byanjye",
    dashboard: "Imbonerahamwe", manageUsers: "Gucunga Abakoresha", treatments: "Imiti",
    logout: "Sohoka",
    // Predict
    diseaseDetection: "Kumenya Indwara",
    diseaseDetectionSub: "Shyiraho ifoto y'ikibabi cy'inyanya kugira ngo ubwonko bw'ikoranabuhanga bugenzure",
    dropImage: "Siga ifoto y'ikibabi hano", orClick: "cyangwa kanda kugira ngo ushakishe",
    change: "Hindura", clear: "Siba", analyzeDisease: "🔍 Genzura Indwara", analyzing: "Irimo kugenzura...",
    howItWorks: "Uburyo Bikora",
    step1: "Shyiraho ifoto igaragara y'ikibabi cy'inyanya",
    step2: "Ubwonko bw'ikoranabuhanga bugenzura imiterere n'ibimenyetso",
    step3: "Bona igisubizo cya bwangu cy'indwara",
    step4: "Reba inama z'ubuvuzi",
    plantHealthy: "Igihingwa Cyiza!", diseaseDetected: "Indwara Yabonetse",
    predictedDisease: "Indwara Igeragezwa", confidence: "Uburambe",
    description: "📋 Ibisobanuro", treatment: "💊 Ubuvuzi", prevention: "🛡️ Ukurinda",
    allProbabilities: "Amahirwe y'Ibyiciro Byose",
    analyzeAnother: "← Genzura Ifoto Indi",
    downloadReport: "⬇️ Kuramo Raporo",
    // History
    myPredictionsTitle: "Ibisubizo Byanjye",
    myPredictionsSub: "Amateka y'isesengura ryawe ryose ry'indwara",
    noPredictions: "Nta bisubizo bihari. Shyiraho ifoto y'ikibabi kugira ngo utangire!",
    // Dashboard
    systemDashboard: "Imbonerahamwe ya Sisitemu",
    systemDashboardSub: "Gukurikirana imikorere n'ikoreshwa rya sisitemu",
    totalFarmers: "Abahinzi Bose", totalPredictions: "Ibisubizo Byose",
    diseasedCases: "Indwara Zabonetse", healthyCases: "Ibihingwa Byiza",
    diseaseDistribution: "Ikwirakwizwa ry'Indwara",
    last7Days: "Ibikorwa by'Iminsi 7 Ishize",
    noData: "Nta makuru arahari.", noActivity: "Nta bikorwa bya vuba.",
    // Users
    manageUsersTitle: "Gucunga Abakoresha",
    manageUsersSub: "Reba no gucunga abahinzi biyandikishije",
    name: "Amazina", emailCol: "Email", roleCol: "Uruhare", predictions: "Ibisubizo",
    joined: "Yinjiye", status: "Imiterere", actions: "Ibikorwa",
    active: "Birakora", inactive: "Bitikorera",
    disable: "Hagarika", enable: "Fungura", deleteBtn: "Siba",
    deleteConfirm: "Siba uyu mukoresha?",
    userUpdated: "Imiterere y'umukoresha yahinduwe.", userDeleted: "Umukoresha yasibwe.",
    // Treatments
    treatmentsTitle: "Inama z'Ubuvuzi",
    treatmentsSub: "Hindura ibisobanuro by'indwara n'inama z'ubuvuzi",
    editing: "✏️ Uhinduye", saveChanges: "💾 Bika Impinduka", cancel: "Reka",
    lastUpdated: "Yahinduwe bwa nyuma", treatmentUpdated: "Ubuvuzi bwahinduwe neza!",
    editBtn: "✏️ Hindura",
    // Report
    reportTitle: "TomatoGuard — Raporo Yanjye y'Indwara",
    reportGenerated: "Raporo yakozwe ku",
    reportProfile: "Amakuru y'Umuntu",
    reportHistory: "Amateka y'Ibisubizo",
    reportRecs: "Inama z'Indwara Zabonetse",
    noRecs: "Nta nama zihariye (ibisubizo byose byatangaje ibihingwa byiza).",
    // Signup
    firstName: "Izina", lastName: "Irindi Zina", nid: "Indangamuntu (NID)", phoneNumber: "Numero ya Telefoni",
    signupNote: "Ijambo ryibanga rizakorwa kandi rigaherekwa kuri imeli yawe.",
    // Location
    province: "Intara", district: "Akarere", sector: "Umurenge", cell: "Akagari", village: "Umudugudu",
    selectProvince: "-- Hitamo Intara --", selectDistrict: "-- Hitamo Akarere --",
    selectSector: "-- Hitamo Umurenge --", selectCell: "-- Hitamo Akagari --", selectVillage: "-- Hitamo Umudugudu --",
    locationInfo: "Amakuru y'Aho Utuye",
    // Add Officer
    addOfficer: "+ Ongeraho Umukozi", addOfficerTitle: "Ongeraho Umukozi w'Ubuhinzi", addOfficerBtn: "Fungura Konti",
    locationCol: "Aho Atuye",
    forgotPassword: "Wibagiwe ijambo ryibanga?", enterOtp: "Injiza OTP", sendOtp: "Ohereza OTP", resetPasswordBtn: "Hindura ijambo ryibanga", newPassword: "Ijambo ryibanga rishya", optPrompt: "Injiza OTP yoherejwe kuri email yawe", otpSentAlert: "OTP yoherejwe kuri email yawe.", resetSuccessAlert: "Ijambo ryibanga ryahinduwe neza!",
    // Profile & About
    profile: "Umwirondoro", profileSub: "Reba amakuru yawe kandi uhindure ijambo ryibanga.",
    personalInfo: "Amakuru y'Umuntu", systemRole: "Uruhare muri Sisitemu",
    changePasswordTitle: "Hindura Ijambo Ryibanga", currentPassword: "Ijambo Ryibanga ry'Ubu", confirmNewPassword: "Emeza Ijambo Ryibanga Rishya",
    updatePasswordBtn: "Hindura Ijambo Ryibanga", passwordUpdated: "Ijambo ryibanga ryahinduwe neza!",
    pwdMismatch: "Amagambo yibanga mashya ntabwo ahuye.", pwdLength: "Ijambo ryibanga rishya rigomba kugira inyuguti byibura 6.",
    aboutUs: "Ibyerekeye Twebwe", aboutTitle: "Ibyerekeye TomatoGuard", aboutSub: "Menya byinshi ku ntego yacu n'ikoranabuhanga.",
    ourMission: "Intego Yacu", howItWorksTitle: "Uko Bikora", contactSupport: "Vugana n'Ubufasha",
    missionText: "TomatoGuard yakozwe kugira ngo ifashe abahinzi gukoresha ikoranabuhanga ry'ubwonko bw'ubukorikori (AI). Intego yacu ni ukugufasha kumenya indwara z'inyanya hakiri kare, kwirinda igihombo, no kongera ubwiza bw'umusaruro. Duhuza ikoranabuhanga n'ubumenyi bw'ubuhinzi bwaho, tugatanga ibisubizo byihuse kandi byizewe kuri telefoni yawe.",
    howItWorksText: "Dukoresheje Convolutional Neural Network (CNN) yigishijwe ku mafoto ibihumbi by'amababi y'ibihingwa, TomatoGuard ishobora kumenya neza indwara zikunze kwibasira inyanya nk'ibibembe (Early Blight), ibibembe by'imvura (Late Blight), n'izindi. Shyiraho gusa ifoto igaragara y'ikibabi cy'inyanya, sisitemu yacu isesengure imiterere yacyo mu masegonda macye.",
    supportText: "Niba ukeneye ubufasha cyangwa ushaka kumenyekanisha ikibazo, nyabuneka vugana n'abakozi b'ubuhinzi cyangwa abayobozi binyuze kuri uru rubuga, cyangwa utwandikire kuri ",
    // District Reports
    districtReports: "Raporo z'Akarere",
    districtReportsSub: "Tanga kandi urebe raporo z'akarere",
    submitNewReport: "+ Tanga Raporo Nshya",
    reportTitleLabel: "Umutwe wa Raporo",
    reportPeriod: "Igihe cya Raporo",
    reportContent: "Ibirimo Raporo",
    reportContentPlaceholder: "Sobanura imiterere y'indwara, ibyo wabonye, n'inama...",
    submitReport: "Tanga Raporo",
    weekly: "Icyumweru",
    monthly: "Ukwezi",
    quarterly: "Igihembwe",
    annual: "Umwaka",
    reportSubmitted: "Raporo yatanzwe neza!",
    reportDeleted: "Raporo yasibwe neza!",
    deleteReport: "Siba Raporo",
    deleteReportConfirm: "Siba iyi raporo?",
    submittedAt: "Yatanzwe",
    statistics: "Imibare",
    reportContentLabel: "Ibirimo Raporo",
    noReports: "Nta raporo zatanzwe."
  }
};

// ─── Language Context ─────────────────────────────────────────────
let _lang = "en";
let _setLang = () => { };
const useLang = () => [_lang, _setLang];
const t = (key) => T[_lang][key] || T.en[key] || key;

// ─── Global Styles ────────────────────────────────────────────────
const injectStyles = () => {
  if (document.getElementById("tg-styles")) return;
  const s = document.createElement("style");
  s.id = "tg-styles";
  s.textContent = `
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@300;400;500;600&display=swap');
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: 'DM Sans', sans-serif; background: #f0f4f8; color: #1a2e1a; }
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #e2e8f0; }
    ::-webkit-scrollbar-thumb { background: #2563eb; border-radius: 3px; }
    @keyframes fadeIn { from { opacity:0; transform:translateY(16px); } to { opacity:1; transform:translateY(0); } }
    @keyframes spin { to { transform: rotate(360deg); } }
    @keyframes slideDown { from { opacity:0; transform:translateY(-8px); } to { opacity:1; transform:translateY(0); } }
    .fade-in { animation: fadeIn 0.4s ease forwards; }
    .spin { animation: spin 0.8s linear infinite; }
    button { cursor: pointer; font-family: 'DM Sans', sans-serif; }
    input, select, textarea { font-family: 'DM Sans', sans-serif; }
    .lang-dropdown { animation: slideDown 0.15s ease forwards; }
    /* Toggle switch */
    .toggle-wrap { display:flex; align-items:center; gap:8px; }
    .toggle { position:relative; width:44px; height:24px; }
    .toggle input { opacity:0; width:0; height:0; }
    .toggle-slider { position:absolute; inset:0; background:#ccc; border-radius:24px;
      transition:0.3s; cursor:pointer; }
    .toggle-slider:before { content:""; position:absolute; width:18px; height:18px;
      left:3px; bottom:3px; background:#fff; border-radius:50%; transition:0.3s; }
    input:checked + .toggle-slider { background:#2563eb; }
    input:checked + .toggle-slider:before { transform:translateX(20px); }
  `;
  document.head.appendChild(s);
};
injectStyles();

// ─── API Helper ───────────────────────────────────────────────────
const api = async (path, options = {}) => {
  const token = localStorage.getItem("token");
  const res = await fetch(`${API}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...options.headers,
    },
    ...options,
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Request failed");
  return data;
};

// ─── PDF Report Generator ─────────────────────────────────────────
const generatePDF = async (user, dateFilter = "") => {
  // Fetch all data needed for the report
  let predictions = [];
  let treatments = [];
  try {
    predictions = await api("/my-predictions");
    if (dateFilter) {
      predictions = predictions.filter(p => p.created_at.startsWith(dateFilter));
    }
    treatments = await api("/treatments").catch(() => []);
  } catch { }

  const now = new Date().toLocaleString();
  const lang = _lang;

  // Build HTML content for the PDF window
  const diseasesInHistory = [...new Set(
    predictions.filter(p => !p.is_healthy).map(p => p.predicted_class)
  )];
  const relevantTreatments = treatments.filter(tr =>
    diseasesInHistory.includes(tr.disease)
  );

  const html = `<!DOCTYPE html>
<html lang="${lang}">
<head>
<meta charset="UTF-8"/>
<title>${T[lang].reportTitle}</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@400;600&display=swap');
  * { box-sizing:border-box; margin:0; padding:0; }
  body { font-family:'DM Sans',sans-serif; background:#fff; color:#1a2e1a; padding:40px; }
  .header { display:flex; align-items:center; gap:16px; border-bottom:3px solid #1d4ed8; padding-bottom:20px; margin-bottom:28px; }
  .logo { font-size:48px; }
  .app-name { font-family:'Playfair Display',serif; font-size:28px; color:#1d4ed8; }
  .app-sub { font-size:13px; color:#888; margin-top:2px; }
  .generated { font-size:12px; color:#aaa; margin-top:4px; }
  h2 { font-family:'Playfair Display',serif; font-size:18px; color:#1d4ed8;
       border-left:4px solid #1d4ed8; padding-left:10px; margin:28px 0 14px; }
  .profile-grid { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
  .profile-item { background:#f0f4f8; border-radius:8px; padding:12px 16px; }
  .profile-label { font-size:11px; color:#888; text-transform:uppercase; letter-spacing:0.5px; }
  .profile-value { font-size:15px; font-weight:600; color:#1a2e1a; margin-top:3px; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th { background:#1d4ed8; color:#fff; padding:10px 12px; text-align:left; font-size:12px; text-transform:uppercase; letter-spacing:0.5px; }
  td { padding:10px 12px; border-bottom:1px solid #e2e8f0; }
  tr:nth-child(even) td { background:#f8fafc; }
  .badge { display:inline-block; padding:2px 10px; border-radius:10px; font-size:11px; font-weight:600; }
  .badge-healthy { background:#dbeafe; color:#2563eb; }
  .badge-disease { background:#fff0f0; color:#c0392b; }
  .badge-high { background:#dbeafe; color:#2563eb; }
  .badge-mid  { background:#fff8e1; color:#e67e22; }
  .rec-card { border:1px solid #e2e8f0; border-radius:10px; padding:16px; margin-bottom:14px; }
  .rec-title { font-family:'Playfair Display',serif; font-size:15px; color:#1a2e1a; margin-bottom:10px; }
  .rec-row { display:flex; gap:8px; margin-bottom:6px; }
  .rec-label { font-size:11px; font-weight:700; text-transform:uppercase; min-width:90px; padding-top:1px; }
  .rec-text { font-size:13px; color:#555; line-height:1.5; }
  .footer { margin-top:40px; border-top:1px solid #e2e8f0; padding-top:14px;
            font-size:11px; color:#aaa; text-align:center; }
  @media print {
    body { padding:20px; }
    button { display:none; }
  }
</style>
</head>
<body>
  <div class="header">
    <div class="logo">🍅</div>
    <div>
      <div class="app-name">TomatoGuard</div>
      <div class="app-sub">${T[lang].appSubtitle}</div>
      <div class="generated">${T[lang].reportGenerated}: ${now}</div>
    </div>
  </div>

  <h2>${T[lang].reportProfile}</h2>
  <div class="profile-grid">
    <div class="profile-item">
      <div class="profile-label">${T[lang].fullName}</div>
      <div class="profile-value">${user.first_name} ${user.last_name}</div>
    </div>
    <div class="profile-item">
      <div class="profile-label">${T[lang].email}</div>
      <div class="profile-value">${user.email}</div>
    </div>
    <div class="profile-item">
      <div class="profile-label">${T[lang].roleCol}</div>
      <div class="profile-value">${user.role === "farmer" ? T[lang].farmer : T[lang].agriOfficer}</div>
    </div>
    <div class="profile-item">
      <div class="profile-label">${T[lang].totalPredictions}</div>
      <div class="profile-value">${predictions.length}</div>
    </div>
  </div>

  <h2>${T[lang].reportHistory}</h2>
  ${predictions.length === 0
      ? `<p style="color:#888;font-size:13px">${T[lang].noPredictions}</p>`
      : `<table>
        <thead><tr>
          <th>#</th>
          <th>${T[lang].detectDisease}</th>
          <th>${T[lang].status}</th>
          <th>${T[lang].confidence}</th>
          <th>${T[lang].joined}</th>
        </tr></thead>
        <tbody>
          ${predictions.map((p, i) => `
            <tr>
              <td>${i + 1}</td>
              <td>${p.predicted_class.replace("Tomato_", "").replace(/_/g, " ")}</td>
              <td><span class="badge ${p.is_healthy ? "badge-healthy" : "badge-disease"}">
                ${p.is_healthy ? T[lang].plantHealthy.replace("!", "") : T[lang].diseaseDetected}
              </span></td>
              <td><span class="badge ${p.confidence > 80 ? "badge-high" : "badge-mid"}">
                ${p.confidence?.toFixed(1)}%
              </span></td>
              <td>${p.created_at}</td>
            </tr>`).join("")}
        </tbody>
      </table>`}

  <h2>${T[lang].reportRecs}</h2>
  ${relevantTreatments.length === 0
      ? `<p style="color:#888;font-size:13px">${T[lang].noRecs}</p>`
      : relevantTreatments.map(tr => `
        <div class="rec-card">
          <div class="rec-title">${tr.disease.replace("Tomato_", "").replace(/_/g, " ")}</div>
          <div class="rec-row">
            <span class="rec-label" style="color:#3498db">${T[lang].description.replace("📋 ", "")}</span>
            <span class="rec-text">${tr.description || "-"}</span>
          </div>
          <div class="rec-row">
            <span class="rec-label" style="color:#e74c3c">${T[lang].treatment.replace("💊 ", "")}</span>
            <span class="rec-text">${tr.treatment || "-"}</span>
          </div>
          <div class="rec-row">
            <span class="rec-label" style="color:#2563eb">${T[lang].prevention.replace("🛡️ ", "")}</span>
            <span class="rec-text">${tr.prevention || "-"}</span>
          </div>
        </div>`).join("")}

  <div class="footer">TomatoGuard &mdash; ${T[lang].appSubtitle} &mdash; ${now}</div>

  <script>window.onload = () => window.print();</script>
</body>
</html>`;

  const win = window.open("", "_blank");
  win.document.write(html);
  win.document.close();
};

// ─── Components ───────────────────────────────────────────────────
const Spinner = () => (
  <div style={{
    width: 20, height: 20, border: "2px solid rgba(255,255,255,0.3)",
    borderTop: "2px solid #fff", borderRadius: "50%"
  }} className="spin" />
);

const Card = ({ children, style }) => (
  <div style={{
    background: "#fff", borderRadius: 16, padding: 28,
    boxShadow: "0 2px 16px rgba(0,0,0,0.07)", ...style
  }}>{children}</div>
);

const Btn = ({ children, onClick, variant = "primary", disabled, style, small }) => {
  const variants = {
    primary: { background: "linear-gradient(135deg,#1d4ed8,#3b82f6)", color: "#fff", border: "none" },
    outline: { background: "transparent", color: "#1d4ed8", border: "2px solid #1d4ed8" },
    danger: { background: "linear-gradient(135deg,#c0392b,#e74c3c)", color: "#fff", border: "none" },
    ghost: { background: "rgba(29, 78, 216, 0.08)", color: "#1d4ed8", border: "none" },
    download: { background: "linear-gradient(135deg,#1565c0,#1e88e5)", color: "#fff", border: "none" },
  };
  return (
    <button onClick={onClick} disabled={disabled} style={{
      ...variants[variant],
      padding: small ? "7px 16px" : "12px 24px",
      borderRadius: 10, fontSize: small ? 13 : 14, fontWeight: 600,
      opacity: disabled ? 0.6 : 1, cursor: disabled ? "not-allowed" : "pointer",
      display: "inline-flex", alignItems: "center", gap: 8,
      transition: "all 0.2s", ...style
    }}>{children}</button>
  );
};

const Input = ({ label, type = "text", value, onChange, placeholder, required }) => (
  <div style={{ marginBottom: 16 }}>
    {label && <label style={{
      display: "block", marginBottom: 6, fontSize: 13,
      fontWeight: 600, color: "#1e3a8a"
    }}>{label}{required && " *"}</label>}
    <input type={type} value={value} onChange={e => onChange(e.target.value)}
      placeholder={placeholder} required={required}
      style={{
        width: "100%", padding: "11px 14px", border: "1.5px solid #cbd5e1",
        borderRadius: 10, fontSize: 14, outline: "none", background: "#f8fafc",
        transition: "border 0.2s"
      }}
      onFocus={e => e.target.style.borderColor = "#3b82f6"}
      onBlur={e => e.target.style.borderColor = "#cbd5e1"} />
  </div>
);

const Alert = ({ msg, type = "error" }) => msg ? (
  <div style={{
    padding: "10px 14px", borderRadius: 8, marginBottom: 14, fontSize: 13,
    background: type === "error" ? "#fff0f0" : "#eff6ff",
    color: type === "error" ? "#c0392b" : "#2563eb",
    border: `1px solid ${type === "error" ? "#fcc" : "#93c5fd"}`
  }}>
    {type === "error" ? "⚠️" : "✅"} {msg}
  </div>
) : null;

// ─── Language Switcher ────────────────────────────────────────────
const LangSwitcher = () => {
  const [lang, setLang] = useLang();
  const [open, setOpen] = useState(false);
  const ref = useRef();

  useEffect(() => {
    const handler = (e) => { if (ref.current && !ref.current.contains(e.target)) setOpen(false); };
    document.addEventListener("mousedown", handler);
    return () => document.removeEventListener("mousedown", handler);
  }, []);

  const options = [
    { code: "en", label: "English", flag: "🇬🇧" },
    { code: "rw", label: "Kinyarwanda", flag: "🇷🇼" },
  ];
  const current = options.find(o => o.code === lang);

  return (
    <div ref={ref} style={{ position: "relative" }}>
      <button onClick={() => setOpen(!open)} style={{
        display: "flex", alignItems: "center", gap: 6,
        background: "rgba(255,255,255,0.12)", border: "1px solid rgba(255,255,255,0.25)",
        borderRadius: 8, padding: "6px 12px", color: "#fff", fontSize: 13,
        fontWeight: 600, cursor: "pointer", transition: "all 0.2s",
      }}>
        <span style={{ fontSize: 16 }}>{current.flag}</span>
        <span>{current.label}</span>
        <span style={{ fontSize: 10, opacity: 0.7, marginLeft: 2 }}>▼</span>
      </button>

      {open && (
        <div className="lang-dropdown" style={{
          position: "absolute", top: "calc(100% + 6px)", right: 0,
          background: "#fff", borderRadius: 10, overflow: "hidden",
          boxShadow: "0 8px 24px rgba(0,0,0,0.15)", minWidth: 160, zIndex: 999,
        }}>
          {options.map(opt => (
            <button key={opt.code} onClick={() => { setLang(opt.code); setOpen(false); }}
              style={{
                width: "100%", padding: "11px 16px", border: "none", textAlign: "left",
                fontSize: 14, fontWeight: lang === opt.code ? 700 : 400,
                background: lang === opt.code ? "#eff6ff" : "#fff",
                color: lang === opt.code ? "#1d4ed8" : "#333",
                display: "flex", alignItems: "center", gap: 10,
                cursor: "pointer", transition: "background 0.15s",
              }}>
              <span style={{ fontSize: 18 }}>{opt.flag}</span>
              <span>{opt.label}</span>
              {lang === opt.code && <span style={{ marginLeft: "auto", color: "#1d4ed8" }}>✓</span>}
            </button>
          ))}
        </div>
      )}
    </div>
  );
};

// ─── Toggle Switch ────────────────────────────────────────────────
const ToggleSwitch = ({ checked, onChange, label }) => (
  <div className="toggle-wrap">
    <label className="toggle">
      <input type="checkbox" checked={checked} onChange={e => onChange(e.target.checked)} />
      <span className="toggle-slider" />
    </label>
    {label && <span style={{
      fontSize: 13, fontWeight: 600,
      color: checked ? "#2563eb" : "#c0392b"
    }}>
      {checked ? t("active") : t("inactive")}
    </span>}
  </div>
);

// ══════════════════════════════════════════════════════════════════
// AUTH PAGE
// ══════════════════════════════════════════════════════════════════
const selSt = {
  width: "100%", padding: "10px 12px", border: "1.5px solid #cbd5e1",
  borderRadius: 10, fontSize: 13, background: "#f8fafc", outline: "none",
  fontFamily: "'DM Sans',sans-serif", color: "#1a2e1a",
};
const RwandaLocationPicker = ({ value, onChange, locationData }) => {
  const { province = "", district = "", sector = "", cell = "", village = "" } = value;
  const loc = locationData || {};
  const provinces = loc.provinces || [];
  const districts = province ? (loc.districts?.[province] || []) : [];
  const huye = loc.hierarchy?.["Huye"] || {};
  const sectors = district === "Huye" ? Object.keys(huye) : [];
  const cells = (district === "Huye" && sector && huye[sector]) ? Object.keys(huye[sector]) : [];
  const villages = (district === "Huye" && sector && cell && huye[sector]?.[cell]) ? huye[sector][cell] : [];
  const set = (field, val) => {
    const next = { province, district, sector, cell, village, [field]: val };
    if (field === "province") { next.district = ""; next.sector = ""; next.cell = ""; next.village = ""; }
    if (field === "district") { next.sector = ""; next.cell = ""; next.village = ""; }
    if (field === "sector") { next.cell = ""; next.village = ""; }
    if (field === "cell") { next.village = ""; }
    onChange(next);
  };
  const lbl = (k) => (<label style={{ display: "block", marginBottom: 5, fontSize: 12, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase" }}>{t(k)} *</label>);
  return (
    <div style={{ marginBottom: 14, padding: "12px 14px", background: "linear-gradient(135deg,#eff6ff,#dbeafe)", borderRadius: 10, borderLeft: "4px solid #3b82f6", marginTop: 4 }}>
      <div style={{ fontSize: 12, fontWeight: 700, color: "#1d4ed8", marginBottom: 10 }}>📍 {t("locationInfo")}</div>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "10px 14px" }}>
        <div>{lbl("province")}<select value={province} onChange={e => set("province", e.target.value)} style={selSt}><option value="">{t("selectProvince")}</option>{provinces.map(p => <option key={p} value={p}>{p}</option>)}</select></div>
        <div>{lbl("district")}<select value={district} onChange={e => set("district", e.target.value)} style={{ ...selSt, opacity: !province ? 0.5 : 1 }} disabled={!province}><option value="">{t("selectDistrict")}</option>{districts.map(d => <option key={d} value={d}>{d}</option>)}</select></div>
        <div>{lbl("sector")}<select value={sector} onChange={e => set("sector", e.target.value)} style={{ ...selSt, opacity: !district ? 0.5 : 1 }} disabled={!district}><option value="">{sectors.length === 0 && district ? `(N/A for ${district})` : t("selectSector")}</option>{sectors.map(s => <option key={s} value={s}>{s}</option>)}</select></div>
        <div>{lbl("cell")}<select value={cell} onChange={e => set("cell", e.target.value)} style={{ ...selSt, opacity: !sector ? 0.5 : 1 }} disabled={!sector}><option value="">{t("selectCell")}</option>{cells.map(c => <option key={c} value={c}>{c}</option>)}</select></div>
        <div style={{ gridColumn: "1 / -1" }}>{lbl("village")}<select value={village} onChange={e => set("village", e.target.value)} style={{ ...selSt, opacity: !cell ? 0.5 : 1 }} disabled={!cell}><option value="">{t("selectVillage")}</option>{villages.map(v => <option key={v} value={v}>{v}</option>)}</select></div>
      </div>
    </div>
  );
};


const OtpResetModal = ({ onClose }) => {
  const [step, setStep] = useState(1);
  const [email, setEmail] = useState("");
  const [otp, setOtp] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [msg, setMsg] = useState("");

  const sendOtp = async () => {
    setError(""); setMsg(""); setLoading(true);
    try {
      await api("/auth/forgot-password", { method: "POST", body: JSON.stringify({ email }) });
      setStep(2);
      setMsg(t("otpSentAlert"));
    } catch (e) { setError(e.message); }
    finally { setLoading(false); }
  };

  const resetPassword = async () => {
    setError(""); setMsg(""); setLoading(true);
    try {
      await api("/auth/reset-password", { method: "POST", body: JSON.stringify({ email, otp, new_password: newPassword }) });
      alert(t("resetSuccessAlert"));
      onClose();
    } catch (e) { setError(e.message); }
    finally { setLoading(false); }
  };

  return (
    <div style={{
      position: "fixed", inset: 0, background: "rgba(0,0,0,0.5)",
      display: "flex", alignItems: "center", justifyContent: "center", zIndex: 1000
    }}
      onClick={e => { if (e.target === e.currentTarget) onClose(); }}>
      <div style={{
        background: "#fff", borderRadius: 16, width: "100%", maxWidth: 400,
        padding: 28, boxShadow: "0 20px 60px rgba(0,0,0,0.3)"
      }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 20 }}>
          <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 20, color: "#1a2e1a" }}>
            🔒 {t("forgotPassword")}
          </h2>
          <button onClick={onClose} style={{
            background: "none", border: "none",
            fontSize: 22, cursor: "pointer", color: "#888"
          }}>✕</button>
        </div>
        <Alert msg={error} />
        {msg && <Alert msg={msg} type="success" />}

        {step === 1 ? (
          <>
            <Input label={t("email")} type="email" value={email} onChange={setEmail} placeholder="you@example.com" required />
            <Btn onClick={sendOtp} disabled={loading || !email} style={{ width: "100%", justifyContent: "center", marginTop: 10 }}>
              {loading ? <Spinner /> : t("sendOtp")}
            </Btn>
          </>
        ) : (
          <>
            <p style={{ fontSize: 13, color: "#666", marginBottom: 14 }}>{t("optPrompt")}</p>
            <Input label={t("enterOtp")} value={otp} onChange={setOtp} placeholder="123456" required />
            <Input label={t("newPassword")} type="password" value={newPassword} onChange={setNewPassword} placeholder="••••••••" required />
            <Btn onClick={resetPassword} disabled={loading || !otp || !newPassword} style={{ width: "100%", justifyContent: "center", marginTop: 10 }}>
              {loading ? <Spinner /> : t("resetPasswordBtn")}
            </Btn>
          </>
        )}
      </div>
    </div>
  );
};

const SignupForm = ({ onError, setLoading, loading }) => {
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [nid, setNid] = useState("");
  const [phone, setPhone] = useState("");
  const [email, setEmail] = useState("");
  const [loc, setLoc] = useState({ province: "", district: "", sector: "", cell: "", village: "" });
  const [locationData, setLocationData] = useState(null);
  useEffect(() => { fetch("http://localhost:5000/api/locations").then(r => r.json()).then(setLocationData).catch(() => { }); }, []);
  const nidValid = nid.length === 16;
  const submit = async () => {
    if (!nidValid) { onError("National ID must be exactly 16 digits."); return; }
    onError(""); setLoading(true);
    try {
      await api("/auth/signup", { method: "POST", body: JSON.stringify({ first_name: firstName, last_name: lastName, nid, phone_number: phone, email, province: loc.province, district: loc.district, sector: loc.sector, cell: loc.cell, village: loc.village }) });
      alert("✅ Account created! Check your email for the password.");
    } catch (e) { onError(e.message); } finally { setLoading(false); }
  };
  return (
    <>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "0 12px" }}>
        <Input label={t("firstName")} value={firstName} onChange={setFirstName} placeholder="Rebecca" required />
        <Input label={t("lastName")} value={lastName} onChange={setLastName} placeholder="HIMBAZWA" required />
      </div>
      {/* NID with 16-digit enforcement */}
      <div style={{ marginBottom: 16 }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 6 }}>
          <label style={{ fontSize: 13, fontWeight: 600, color: "#1e3a8a" }}>{t("nid")} *</label>
          <span style={{ fontSize: 11, fontWeight: 700, color: nidValid ? "#16a34a" : nid.length > 0 ? "#e67e22" : "#aaa" }}>
            {nid.length}/16 {nidValid ? "✓" : ""}
          </span>
        </div>
        <input
          type="text" inputMode="numeric" maxLength={16}
          value={nid}
          onChange={e => setNid(e.target.value.replace(/\D/g, "").slice(0, 16))}
          placeholder="1600080123456789"
          style={{
            width: "100%", padding: "11px 14px", fontSize: 14, outline: "none", background: "#f8fafc",
            border: `1.5px solid ${nidValid ? "#16a34a" : nid.length > 0 ? "#e67e22" : "#cbd5e1"}`,
            borderRadius: 10, fontFamily: "'DM Sans',sans-serif", letterSpacing: 1
          }}
        />
        {nid.length > 0 && !nidValid && (
          <p style={{ fontSize: 11, color: "#e67e22", marginTop: 4 }}>⚠️ Rwandan NID must be exactly 16 digits ({16 - nid.length} remaining)</p>
        )}
      </div>
      <Input label={t("phoneNumber")} value={phone} onChange={setPhone} placeholder="+250 7XX XXX XXX" required />
      <Input label={t("email")} type="email" value={email} onChange={setEmail} placeholder="you@gmail.com" required />
      <RwandaLocationPicker value={loc} onChange={setLoc} locationData={locationData} />
      <p style={{ fontSize: 11, color: "#888", margin: "4px 0 14px", textAlign: "center" }}>💡 {t("signupNote")}</p>
      <Btn onClick={submit} disabled={loading || !nidValid} style={{ width: "100%", justifyContent: "center" }}>{loading ? <Spinner /> : t("createAccount")}</Btn>
    </>
  );
};

const AuthPage = ({ onLogin }) => {
  const [mode, setMode] = useState("login");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [resetModalOpen, setResetModalOpen] = useState(false);

  return (
    <div style={{
      minHeight: "100vh", display: "flex", alignItems: "center",
      justifyContent: "center", background: "linear-gradient(135deg,#0a192f 0%,#1d4ed8 50%,#1e3a8a 100%)",
      padding: 20, position: "relative", overflow: "hidden"
    }}>

      <div style={{ position: "absolute", top: 20, right: 20 }}><LangSwitcher /></div>

      {["10%,20%", "80%,60%", "50%,90%"].map((pos, i) => (
        <div key={i} style={{
          position: "absolute",
          left: pos.split(",")[0], top: pos.split(",")[1],
          width: [300, 200, 250][i], height: [300, 200, 250][i],
          borderRadius: "50%", border: "1px solid rgba(255,255,255,0.05)",
          pointerEvents: "none"
        }} />
      ))}

      {resetModalOpen && <OtpResetModal onClose={() => setResetModalOpen(false)} />}
      <div className="fade-in" style={{ width: "100%", maxWidth: mode === "signup" ? 580 : 440 }}>
        <div style={{ textAlign: "center", marginBottom: 32 }}>
          <div style={{ fontSize: 56, marginBottom: 8 }}>🍅</div>
          <h1 style={{
            fontFamily: "'Playfair Display',serif", fontSize: 30,
            color: "#fff", fontWeight: 700, letterSpacing: "-0.5px"
          }}>TomatoGuard</h1>
          <p style={{ color: "rgba(255,255,255,0.6)", fontSize: 14, marginTop: 4 }}>
            {t("appSubtitle")}
          </p>
        </div>

        <Card style={{ maxHeight: mode === "signup" ? "88vh" : "none", overflowY: mode === "signup" ? "auto" : "visible" }}>
          <div style={{
            display: "flex", background: "#f0f4f8", borderRadius: 10,
            padding: 4, marginBottom: 24
          }}>
            {["login", "signup"].map(m => (
              <button key={m} onClick={() => { setMode(m); setError(""); }}
                style={{
                  flex: 1, padding: "9px 0", border: "none", borderRadius: 8,
                  fontSize: 14, fontWeight: 600, transition: "all 0.2s",
                  background: mode === m ? "#fff" : "transparent",
                  color: mode === m ? "#1d4ed8" : "#888",
                  boxShadow: mode === m ? "0 2px 8px rgba(0,0,0,0.1)" : "none"
                }}>
                {m === "login" ? t("login") : t("signup")}
              </button>
            ))}
          </div>

          <Alert msg={error} />

          {mode === "signup" ? (
            <SignupForm onError={setError} setLoading={setLoading} loading={loading} />
          ) : (
            <>
              <Input label={t("email")} type="email" value={email}
                onChange={setEmail} placeholder="you@gmail.com" required />
              <Input label={t("password")} type="password" value={password}
                onChange={setPassword} placeholder="••••••••" required />
              <div style={{ textAlign: "right", marginTop: -6, marginBottom: 16 }}>
                <button type="button" onClick={() => setResetModalOpen(true)}
                  style={{
                    background: "none", border: "none", color: "#3b82f6", fontSize: 12,
                    fontWeight: 600, cursor: "pointer", padding: 0
                  }}>
                  {t("forgotPassword")}
                </button>
              </div>
              <Btn onClick={async () => {
                setError(""); setLoading(true);
                try {
                  const data = await api("/auth/login", { method: "POST", body: JSON.stringify({ email, password }) });
                  localStorage.setItem("token", data.token);
                  onLogin(data.user);
                } catch (e) { setError(e.message); }
                finally { setLoading(false); }
              }} disabled={loading} style={{ width: "100%", justifyContent: "center" }}>
                {loading ? <Spinner /> : t("login")}
              </Btn>
            </>
          )}
        </Card>
      </div>
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// LAYOUT
// ══════════════════════════════════════════════════════════════════
const Layout = ({ user, onLogout, children, activePage, setPage }) => {
  const isFarmer = user.role === "farmer";
  const isAdmin = user.role === "admin";
  const farmerNav = [
    { id: "predict", icon: "🔍", label: t("detectDisease") },
    { id: "history", icon: "📋", label: t("myPredictions") },
    { id: "about", icon: "ℹ️", label: t("aboutUs") || "About Us" },
    { id: "profile", icon: "👤", label: t("profile") || "Profile" },
  ];
  const officerNav = [
    { id: "dashboard", icon: "📊", label: t("dashboard") },
    { id: "users", icon: "👥", label: t("manageUsers") },
    { id: "treatments", icon: "💊", label: t("treatments") },
    { id: "reports", icon: "📄", label: t("districtReports") },
    { id: "predict", icon: "🔍", label: t("detectDisease") },
    { id: "history", icon: "📋", label: t("myPredictions") },
    { id: "profile", icon: "👤", label: t("profile") || "Profile" },
  ];
  let navItems = isFarmer ? farmerNav : officerNav;
  if (isAdmin) {
    navItems = navItems.filter(item => item.id !== "predict" && item.id !== "history");
  }

  return (
    <div style={{ display: "flex", minHeight: "100vh" }}>
      <aside style={{
        width: 240, background: "linear-gradient(180deg,#0a192f,#1e40af)",
        display: "flex", flexDirection: "column", position: "fixed",
        top: 0, left: 0, height: "100vh", zIndex: 100
      }}>

        <div style={{ padding: "24px 20px", borderBottom: "1px solid rgba(255,255,255,0.1)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
            <span style={{ fontSize: 28 }}>🍅</span>
            <div>
              <div style={{
                fontFamily: "'Playfair Display',serif", color: "#fff",
                fontSize: 16, fontWeight: 700
              }}>TomatoGuard</div>
              <div style={{ color: "rgba(255,255,255,0.5)", fontSize: 11 }}>
                {isFarmer ? t("farmerPortal") : isAdmin ? "Admin Portal" : t("officerPortal")}
              </div>
            </div>
          </div>
        </div>

        <div style={{ padding: "16px 12px", flex: 1 }}>
          {navItems.map(item => (
            <button key={item.id} onClick={() => setPage(item.id)}
              style={{
                width: "100%", padding: "11px 14px", border: "none",
                borderRadius: 10, marginBottom: 4, display: "flex", alignItems: "center",
                gap: 10, fontSize: 14, fontWeight: 500, transition: "all 0.2s",
                background: activePage === item.id ? "rgba(255,255,255,0.15)" : "transparent",
                color: activePage === item.id ? "#fff" : "rgba(255,255,255,0.6)"
              }}>
              <span style={{ fontSize: 18 }}>{item.icon}</span>
              {item.label}
            </button>
          ))}
        </div>

        <div style={{ padding: "16px 12px", borderTop: "1px solid rgba(255,255,255,0.1)" }}>
          <div style={{
            padding: "10px 14px", background: "rgba(255,255,255,0.08)",
            borderRadius: 10, marginBottom: 10
          }}>
            <div style={{ color: "#fff", fontSize: 13, fontWeight: 600 }}>{user.first_name} {user.last_name}</div>
            <div style={{ color: "rgba(255,255,255,0.5)", fontSize: 11 }}>{user.email}</div>
            <div style={{ marginTop: 4 }}>
              <span style={{
                background: isFarmer ? "#3b82f6" : isAdmin ? "#7c3aed" : "#e67e22",
                color: "#fff", fontSize: 10, padding: "2px 8px", borderRadius: 10, fontWeight: 600
              }}>
                {isFarmer ? t("farmer") : isAdmin ? "👑 Admin" : t("agriOfficer")}
              </span>
            </div>
          </div>
          <button onClick={onLogout}
            style={{
              width: "100%", padding: "9px", border: "1px solid rgba(255,255,255,0.2)",
              borderRadius: 10, background: "transparent", color: "rgba(255,255,255,0.7)",
              fontSize: 13, fontWeight: 500
            }}>
            🚪 {t("logout")}
          </button>
        </div>
      </aside>

      {/* Top bar */}
      <div style={{
        position: "fixed", top: 0, left: 240, right: 0, height: 56,
        background: "linear-gradient(90deg,#1d4ed8,#1e3a8a)",
        display: "flex", alignItems: "center", justifyContent: "flex-end",
        padding: "0 28px", zIndex: 99,
        boxShadow: "0 2px 12px rgba(0,0,0,0.12)"
      }}>
        <LangSwitcher />
      </div>

      <main style={{ marginLeft: 240, flex: 1, padding: "80px 32px 32px", minHeight: "100vh" }}>
        {children}
      </main>
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// PREDICT PAGE
// ══════════════════════════════════════════════════════════════════
const PredictPage = ({ user }) => {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [drag, setDrag] = useState(false);
  const [dlLoading, setDlLoading] = useState(false);
  const fileRef = useRef();

  const handleFile = (file) => {
    if (!file?.type.startsWith("image/")) return;
    setImage(file); setResult(null); setError("");
    const r = new FileReader();
    r.onload = e => setPreview(e.target.result);
    r.readAsDataURL(file);
  };

  const predict = async () => {
    if (!image) return;
    setLoading(true); setError("");
    try {
      const fd = new FormData();
      fd.append("file", image);
      const token = localStorage.getItem("token");
      const res = await fetch(`${API}/predict`, {
        method: "POST", body: fd,
        headers: { Authorization: `Bearer ${token}` }
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      setResult(data);
    } catch (e) { setError(e.message); }
    finally { setLoading(false); }
  };

  const handleDownload = async () => {
    setDlLoading(true);
    await generatePDF(user);
    setDlLoading(false);
  };

  const COLORS = {
    Tomato_Bacterial_spot: "#e65100",
    Tomato_Early_blight: "#b71c1c",
    Tomato_Late_blight: "#283593",
    Tomato_Leaf_Mold: "#6a1b9a",
    Tomato_Septoria_leaf_spot: "#004d40",
    Tomato_healthy: "#1b5e20",
  };
  const accent = result ? (COLORS[result.predicted_class] || "#1d4ed8") : "#1d4ed8";

  return (
    <div className="fade-in">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: 28 }}>
        <div>
          <h2 style={{
            fontFamily: "'Playfair Display',serif", fontSize: 26,
            marginBottom: 4, color: "#1a2e1a"
          }}>{t("diseaseDetection")}</h2>
          <p style={{ color: "#666" }}>{t("diseaseDetectionSub")}</p>
        </div>
        <Btn variant="download" onClick={handleDownload} disabled={dlLoading}
          style={{ flexShrink: 0 }}>
          {dlLoading ? <Spinner /> : t("downloadReport")}
        </Btn>
      </div>

      {!result ? (
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 24 }}>
          <Card>
            <div onDragOver={e => { e.preventDefault(); setDrag(true); }}
              onDragLeave={() => setDrag(false)}
              onDrop={e => { e.preventDefault(); setDrag(false); handleFile(e.dataTransfer.files[0]); }}
              onClick={() => !preview && fileRef.current.click()}
              style={{
                border: `2px dashed ${drag ? "#3b82f6" : "#cbd5e1"}`,
                borderRadius: 12, minHeight: 260, display: "flex",
                alignItems: "center", justifyContent: "center",
                cursor: preview ? "default" : "pointer",
                background: drag ? "#eff6ff" : "#f8fafc",
                overflow: "hidden", position: "relative", transition: "all 0.2s"
              }}>
              <input ref={fileRef} type="file" accept="image/*" style={{ display: "none" }}
                onChange={e => handleFile(e.target.files[0])} />
              {preview ? (
                <>
                  <img src={preview} alt="leaf"
                    style={{ width: "100%", height: "100%", position: "absolute", inset: 0, objectFit: "cover" }} />
                  <button onClick={e => { e.stopPropagation(); fileRef.current.click(); }}
                    style={{
                      position: "absolute", bottom: 10, right: 10,
                      background: "rgba(0,0,0,0.6)", color: "#fff", border: "none",
                      borderRadius: 20, padding: "6px 14px", fontSize: 12
                    }}>
                    {t("change")}
                  </button>
                </>
              ) : (
                <div style={{ textAlign: "center", padding: 32 }}>
                  <div style={{ fontSize: 48, marginBottom: 12 }}>🌿</div>
                  <p style={{ fontWeight: 600, color: "#1e3a8a", marginBottom: 4 }}>
                    {t("dropImage")}
                  </p>
                  <p style={{ fontSize: 13, color: "#999" }}>{t("orClick")}</p>
                </div>
              )}
            </div>
            <Alert msg={error} />
            <div style={{ display: "flex", gap: 10, marginTop: 16 }}>
              {preview && (
                <Btn variant="outline" onClick={() => { setImage(null); setPreview(null); }}>
                  {t("clear")}
                </Btn>
              )}
              <Btn onClick={predict} disabled={!image || loading}
                style={{ flex: 1, justifyContent: "center" }}>
                {loading ? <><Spinner /> {t("analyzing")}</> : t("analyzeDisease")}
              </Btn>
            </div>
          </Card>

          <Card style={{
            display: "flex", flexDirection: "column", justifyContent: "center",
            alignItems: "center", textAlign: "center", background: "linear-gradient(135deg,#eff6ff,#dbeafe)"
          }}>
            <div style={{ fontSize: 64, marginBottom: 16 }}>🍃</div>
            <h3 style={{
              fontFamily: "'Playfair Display',serif", fontSize: 20,
              color: "#1d4ed8", marginBottom: 8
            }}>{t("howItWorks")}</h3>
            {[t("step1"), t("step2"), t("step3"), t("step4")].map((s, i) => (
              <div key={i} style={{
                display: "flex", alignItems: "center", gap: 10,
                marginTop: 12, textAlign: "left", width: "100%"
              }}>
                <span style={{
                  width: 26, height: 26, borderRadius: "50%",
                  background: "#1d4ed8", color: "#fff", display: "flex",
                  alignItems: "center", justifyContent: "center",
                  fontSize: 12, fontWeight: 700, flexShrink: 0
                }}>{i + 1}</span>
                <span style={{ fontSize: 13, color: "#555" }}>{s}</span>
              </div>
            ))}
          </Card>
        </div>
      ) : (
        <div className="fade-in">
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1.6fr", gap: 24, marginBottom: 24 }}>
            <Card>
              <img src={preview} alt="analyzed"
                style={{ width: "100%", borderRadius: 12, objectFit: "cover", maxHeight: 280 }} />
              <div style={{
                marginTop: 14, padding: "10px 14px", borderRadius: 10,
                background: result.is_healthy ? "#eff6ff" : "#fff8f0",
                border: `1px solid ${result.is_healthy ? "#93c5fd" : "#fcc"}`,
                textAlign: "center"
              }}>
                <div style={{ fontSize: 22, marginBottom: 4 }}>
                  {result.is_healthy ? "✅" : "⚠️"}
                </div>
                <div style={{ fontWeight: 700, color: result.is_healthy ? "#2563eb" : "#c0392b" }}>
                  {result.is_healthy ? t("plantHealthy") : t("diseaseDetected")}
                </div>
              </div>
            </Card>

            <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
              <Card style={{ borderLeft: `4px solid ${accent}` }}>
                <div style={{
                  fontSize: 12, color: "#888", textTransform: "uppercase",
                  letterSpacing: 1, marginBottom: 4
                }}>{t("predictedDisease")}</div>
                <div style={{
                  fontFamily: "'Playfair Display',serif", fontSize: 22,
                  color: accent, fontWeight: 700
                }}>
                  {result.predicted_class.replace("Tomato_", "").replace(/_/g, " ")}
                </div>
                <div style={{ marginTop: 10 }}>
                  <div style={{ fontSize: 12, color: "#888", marginBottom: 4 }}>
                    {t("confidence")}: {result.confidence}%
                  </div>
                  <div style={{ height: 8, background: "#e2e8f0", borderRadius: 4, overflow: "hidden" }}>
                    <div style={{
                      height: "100%", width: `${result.confidence}%`,
                      background: accent, borderRadius: 4, transition: "width 0.8s ease"
                    }} />
                  </div>
                </div>
              </Card>

              {result.disease_info && (
                <>
                  {[[t("description"), _lang === "rw" ? (result.disease_info.description_rw || result.disease_info.description) : result.disease_info.description, "#3498db"],
                  [t("treatment"), _lang === "rw" ? (result.disease_info.treatment_rw || result.disease_info.treatment) : result.disease_info.treatment, "#e74c3c"],
                  [t("prevention"), _lang === "rw" ? (result.disease_info.prevention_rw || result.disease_info.prevention) : result.disease_info.prevention, "#2563eb"]].map(([title, text, color]) => (
                    <Card key={title} style={{ borderLeft: `3px solid ${color}`, padding: 16 }}>
                      <div style={{ fontSize: 12, fontWeight: 700, color, marginBottom: 4 }}>{title}</div>
                      <div style={{ fontSize: 13, color: "#555", lineHeight: 1.6 }}>{text}</div>
                    </Card>
                  ))}
                </>
              )}
            </div>
          </div>

          <Card>
            <h3 style={{ fontSize: 14, fontWeight: 700, marginBottom: 16, color: "#1d4ed8" }}>
              {t("allProbabilities")}
            </h3>
            {result.all_probabilities.map(p => (
              <div key={p.class} style={{
                display: "flex", alignItems: "center",
                gap: 12, marginBottom: 10
              }}>
                <span style={{ width: 200, fontSize: 12, color: "#555", flexShrink: 0 }}>
                  {p.class.replace("Tomato_", "").replace(/_/g, " ")}
                </span>
                <div style={{
                  flex: 1, height: 8, background: "#e2e8f0",
                  borderRadius: 4, overflow: "hidden"
                }}>
                  <div style={{
                    height: "100%", width: `${p.probability}%`,
                    background: p.class === result.predicted_class ? accent : "#ccc",
                    borderRadius: 4, transition: "width 0.6s ease"
                  }} />
                </div>
                <span style={{
                  width: 50, textAlign: "right", fontSize: 12,
                  fontWeight: 600, color: "#555"
                }}>{p.probability}%</span>
              </div>
            ))}
          </Card>

          <div style={{ marginTop: 20, display: "flex", gap: 12 }}>
            <Btn variant="outline" onClick={() => { setResult(null); setImage(null); setPreview(null); }}>
              {t("analyzeAnother")}
            </Btn>
            <Btn variant="download" onClick={handleDownload} disabled={dlLoading}>
              {dlLoading ? <Spinner /> : t("downloadReport")}
            </Btn>
          </div>
        </div>
      )}
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// HISTORY PAGE
// ══════════════════════════════════════════════════════════════════
const HistoryPage = ({ user }) => {
  const [predictions, setPredictions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dlLoading, setDlLoading] = useState(false);
  const [dateFilter, setDateFilter] = useState("");

  useEffect(() => {
    api("/my-predictions").then(setPredictions).finally(() => setLoading(false));
  }, []);

  const handleDownload = async () => {
    setDlLoading(true);
    await generatePDF(user, dateFilter);
    setDlLoading(false);
  };

  const filtered = dateFilter ? predictions.filter(p => p.created_at.startsWith(dateFilter)) : predictions;

  return (
    <div className="fade-in">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 20 }}>
        <div>
          <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 4 }}>
            {t("myPredictionsTitle")}
          </h2>
          <p style={{ color: "#666" }}>{t("myPredictionsSub")}</p>
        </div>
        <div style={{ display: "flex", gap: 12, alignItems: "center" }}>
          <input 
            type="date" 
            value={dateFilter} 
            onChange={e => setDateFilter(e.target.value)} 
            style={{ padding: "8px 12px", borderRadius: 8, border: "1px solid #cbd5e1", outline: "none", fontFamily: "'DM Sans',sans-serif", color: "#1a2e1a" }}
          />
          <Btn variant="download" onClick={handleDownload} disabled={dlLoading}>
            {dlLoading ? <Spinner /> : t("downloadReport")}
          </Btn>
        </div>
      </div>

      <Card style={{ padding: 0, overflow: "hidden" }}>
        <table style={{ width: "100%", borderCollapse: "collapse" }}>
          <thead>
            <tr style={{ background: "#f0f4f8" }}>
              <th style={{ padding: "14px 16px", textAlign: "left", fontSize: 12, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase" }}>Status</th>
              <th style={{ padding: "14px 16px", textAlign: "left", fontSize: 12, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase" }}>Disease</th>
              <th style={{ padding: "14px 16px", textAlign: "left", fontSize: 12, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase" }}>Confidence</th>
              <th style={{ padding: "14px 16px", textAlign: "left", fontSize: 12, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase" }}>Date</th>
              <th style={{ padding: "14px 16px", textAlign: "left", fontSize: 12, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase" }}>Image</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={5} style={{ padding: 40, textAlign: "center" }}><Spinner /></td></tr>
            ) : filtered.length === 0 ? (
              <tr><td colSpan={5} style={{ padding: 40, textAlign: "center", color: "#888" }}>{t("noPredictions")}</td></tr>
            ) : filtered.map(p => (
              <tr key={p.id} style={{ borderTop: "1px solid #f0f4f8" }}>
                <td style={{ padding: "14px 16px" }}>
                  <span style={{ fontSize: 18 }}>{p.is_healthy ? "✅" : "⚠️"}</span>
                </td>
                <td style={{ padding: "14px 16px", fontWeight: 600, color: "#1a2e1a" }}>
                  {p.predicted_class.replace("Tomato_", "").replace(/_/g, " ")}
                </td>
                <td style={{ padding: "14px 16px", color: p.confidence > 80 ? "#2563eb" : "#e67e22", fontWeight: 600 }}>
                  {p.confidence?.toFixed(1)}%
                </td>
                <td style={{ padding: "14px 16px", fontSize: 13, color: "#555" }}>
                  {p.created_at}
                </td>
                <td style={{ padding: "14px 16px", fontSize: 13, color: "#888" }}>
                  {p.image_name}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// DASHBOARD PAGE
// ══════════════════════════════════════════════════════════════════
const DashboardPage = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api("/officer/stats").then(setStats).finally(() => setLoading(false));
  }, []);

  if (loading) return <div style={{ padding: 60, textAlign: "center" }}><Spinner /></div>;
  if (!stats) return null;

  const statCards = [
    { label: t("totalFarmers"), value: stats.total_farmers, color: "#1d4ed8" },
    { label: t("totalPredictions"), value: stats.total_predictions, color: "#2980b9" },
    { label: t("diseasedCases"), value: stats.total_diseased, color: "#c0392b" },
    { label: t("healthyCases"), value: stats.total_predictions - stats.total_diseased, color: "#2563eb" },
  ];

  return (
    <div className="fade-in">
      <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 6 }}>
        {t("systemDashboard")}
      </h2>
      <p style={{ color: "#666", marginBottom: 28 }}>{t("systemDashboardSub")}</p>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(4,1fr)", gap: 16, marginBottom: 28 }}>
        {statCards.map(s => (
          <Card key={s.label} style={{ 
            border: `2px solid #1d4ed8`, 
            borderRadius: 8, 
            textAlign: "center",
            aspectRatio: "1",
            display: "flex",
            flexDirection: "column",
            justifyContent: "center",
            boxShadow: "none"
          }}>
            <div style={{ fontSize: 36, fontWeight: 700, color: s.color }}>{s.value}</div>
            <div style={{ fontSize: 13, color: "#666", marginTop: 8, fontWeight: 500 }}>{s.label}</div>
          </Card>
        ))}
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 24 }}>
        <Card>
          <h3 style={{ fontSize: 15, fontWeight: 700, marginBottom: 24, color: "#1d4ed8" }}>
            {t("diseaseDistribution")}
          </h3>
          {stats.disease_distribution.length === 0 ? (
            <p style={{ color: "#888", fontSize: 13 }}>{t("noData")}</p>
          ) : (
            <div style={{ display: "flex", alignItems: "flex-end", height: 200, gap: 8, marginTop: 20 }}>
              {stats.disease_distribution.map(d => (
                <div key={d.predicted_class} style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "flex-end", height: "100%" }}>
                  <span style={{ fontSize: 11, fontWeight: 700, marginBottom: 4, color: "#444" }}>{d.count}</span>
                  <div style={{
                    width: "100%", maxWidth: 40, background: "#3b82f6", borderRadius: "4px 4px 0 0",
                    height: `${Math.max((d.count / stats.total_predictions * 100), 5)}%`,
                    transition: "height 0.5s ease"
                  }} />
                  <div style={{ width: "100%", borderTop: "2px solid #e2e8f0", paddingTop: 8, marginTop: 0, textAlign: "center", minHeight: 40 }}>
                    <span style={{ fontSize: 10, color: "#666", display: "inline-block", lineHeight: "1.2", wordWrap: "break-word" }}>
                      {d.predicted_class.replace("Tomato_", "").replace(/_/g, " ")}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </Card>

        <Card>
          <h3 style={{ fontSize: 15, fontWeight: 700, marginBottom: 16, color: "#1d4ed8" }}>
            {t("last7Days")}
          </h3>
          {stats.weekly_activity.length === 0 ? (
            <p style={{ color: "#888", fontSize: 13 }}>{t("noActivity")}</p>
          ) : stats.weekly_activity.map(w => (
            <div key={w.date} style={{
              display: "flex", alignItems: "center",
              gap: 12, marginBottom: 10
            }}>
              <span style={{ width: 90, fontSize: 12, color: "#888" }}>{w.date}</span>
              <div style={{ flex: 1, height: 8, background: "#e2e8f0", borderRadius: 4, overflow: "hidden" }}>
                <div style={{
                  height: "100%", background: "#1d4ed8", borderRadius: 4,
                  width: `${Math.min(w.count * 20, 100)}%`
                }} />
              </div>
              <span style={{ fontSize: 12, fontWeight: 700, width: 24 }}>{w.count}</span>
            </div>
          ))}
        </Card>
      </div>
    </div>
  );
};
// ══════════════════════════════════════════════════════════════════
// MANAGE USERS PAGE
// ═════════════════════════════════════════════════════════════════

// Compact field helper for forms
const CF = ({ label, value, onChange, placeholder, type = "text" }) => (
  <div style={{ marginBottom: 10 }}>
    <label style={{
      display: "block", fontSize: 11, fontWeight: 700, color: "#1e3a8a",
      textTransform: "uppercase", letterSpacing: 0.4, marginBottom: 3
    }}>{label} *</label>
    <input type={type} value={value} onChange={e => onChange(e.target.value)}
      placeholder={placeholder}
      style={{
        width: "100%", padding: "7px 10px", border: "1.5px solid #cbd5e1",
        borderRadius: 8, fontSize: 13, outline: "none", background: "#f8fafc",
        fontFamily: "'DM Sans',sans-serif"
      }}
      onFocus={e => e.target.style.borderColor = "#3b82f6"}
      onBlur={e => e.target.style.borderColor = "#cbd5e1"} />
  </div>
);

const AddOfficerModal = ({ onClose, onAdded }) => {
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [nid, setNid] = useState("");
  const [phone, setPhone] = useState("");
  const [email, setEmail] = useState("");
  const [loc, setLoc] = useState({ province: "", district: "", sector: "", cell: "", village: "" });
  const [locationData, setLocationData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  useEffect(() => {
    fetch("http://localhost:5000/api/locations")
      .then(r => r.json()).then(setLocationData).catch(() => { });
  }, []);
  const submit = async () => {
    if (nid.length !== 16) { setError("National ID must be exactly 16 digits."); return; }
    setError(""); setLoading(true);
    try {
      await api("/officer/users/add", {
        method: "POST", body: JSON.stringify({
          first_name: firstName, last_name: lastName, nid, phone_number: phone, email,
          role: "agri_officer",
          province: loc.province, district: loc.district, sector: loc.sector,
          cell: loc.cell, village: loc.village,
        })
      });
      onAdded(); onClose();
    } catch (e) { setError(e.message); }
    finally { setLoading(false); }
  };


  // compact location selects
  const { province = "", district = "", sector = "", cell = "", village = "" } = loc;
  const ld = locationData || {};
  const provinces = ld.provinces || [];
  const districts = province ? (ld.districts?.[province] || []) : [];
  const huye = ld.hierarchy?.["Huye"] || {};
  const sectors = district === "Huye" ? Object.keys(huye) : [];
  const cells = (district === "Huye" && sector && huye[sector]) ? Object.keys(huye[sector]) : [];
  const villages = (district === "Huye" && sector && cell && huye[sector]?.[cell]) ? huye[sector][cell] : [];
  const setL = (field, val) => {
    const next = { province, district, sector, cell, village, [field]: val };
    if (field === "province") { next.district = ""; next.sector = ""; next.cell = ""; next.village = ""; }
    if (field === "district") { next.sector = ""; next.cell = ""; next.village = ""; }
    if (field === "sector") { next.cell = ""; next.village = ""; }
    if (field === "cell") { next.village = ""; }
    setLoc(next);
  };
  const cSel = {
    width: "100%", padding: "7px 10px", border: "1.5px solid #cbd5e1",
    borderRadius: 8, fontSize: 12, background: "#f8fafc", outline: "none",
    fontFamily: "'DM Sans',sans-serif", color: "#1a2e1a"
  };
  const cLbl = {
    display: "block", fontSize: 11, fontWeight: 700, color: "#1e3a8a",
    textTransform: "uppercase", letterSpacing: 0.4, marginBottom: 3
  };

  return (
    <div style={{
      position: "fixed", inset: 0, background: "rgba(0,0,0,0.55)",
      display: "flex", alignItems: "flex-start", justifyContent: "center",
      overflowY: "auto", zIndex: 1000, padding: "30px 20px 40px"
    }}
      onClick={e => { if (e.target === e.currentTarget) onClose(); }}>
      <div style={{
        background: "#fff", borderRadius: 16, width: "100%", maxWidth: 580,
        padding: "20px 24px", boxShadow: "0 20px 60px rgba(0,0,0,0.3)"
      }}>

        {/* Header */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
          <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 18, color: "#1a2e1a", margin: 0 }}>
            {t("addOfficerTitle")}
          </h2>
          <button onClick={onClose} style={{
            background: "none", border: "none",
            fontSize: 20, cursor: "pointer", color: "#888", lineHeight: 1
          }}>✕</button>
        </div>

        <Alert msg={error} />

        {/* Name row */}
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "0 12px" }}>
          <CF label={t("firstName")} value={firstName} onChange={setFirstName} placeholder="Jean" />
          <CF label={t("lastName")} value={lastName} onChange={setLastName} placeholder="UWIMANA" />
        </div>

        {/* NID + Phone row */}
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "0 12px" }}>
          {/* NID with 16-digit counter */}
          <div style={{ marginBottom: 10 }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 3 }}>
              <label style={{ fontSize: 11, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase", letterSpacing: 0.4 }}>{t("nid")} *</label>
              <span style={{ fontSize: 10, fontWeight: 700, color: nid.length === 16 ? "#16a34a" : nid.length > 0 ? "#e67e22" : "#aaa" }}>
                {nid.length}/16{nid.length === 16 ? " ✓" : ""}
              </span>
            </div>
            <input
              type="text" inputMode="numeric" maxLength={16}
              value={nid}
              onChange={e => setNid(e.target.value.replace(/\D/g, "").slice(0, 16))}
              placeholder="1600080123456789"
              style={{
                width: "100%", padding: "7px 10px", fontSize: 13, outline: "none", background: "#f8fafc",
                border: `1.5px solid ${nid.length === 16 ? "#16a34a" : nid.length > 0 ? "#e67e22" : "#cbd5e1"}`,
                borderRadius: 8, fontFamily: "'DM Sans',sans-serif", letterSpacing: 0.5
              }}
            />
          </div>
          {/* Phone with 10-digit counter */}
          <div style={{ marginBottom: 10 }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 3 }}>
              <label style={{ fontSize: 11, fontWeight: 700, color: "#1e3a8a", textTransform: "uppercase", letterSpacing: 0.4 }}>{t("phoneNumber")} *</label>
              <span style={{ fontSize: 10, fontWeight: 700, color: phone.length === 10 ? "#16a34a" : phone.length > 0 ? "#e67e22" : "#aaa" }}>
                {phone.length}/10{phone.length === 10 ? " ✓" : ""}
              </span>
            </div>
            <input
              type="text" inputMode="numeric" maxLength={10}
              value={phone}
              onChange={e => setPhone(e.target.value.replace(/\D/g, "").slice(0, 10))}
              placeholder="07XXXXXXXX"
              style={{
                width: "100%", padding: "7px 10px", fontSize: 13, outline: "none", background: "#f8fafc",
                border: `1.5px solid ${phone.length === 10 ? "#16a34a" : phone.length > 0 ? "#e67e22" : "#cbd5e1"}`,
                borderRadius: 8, fontFamily: "'DM Sans',sans-serif", letterSpacing: 0.5
              }}
            />
          </div>
        </div>

        {/* Email */}
        <CF label={t("email")} type="email" value={email} onChange={setEmail} placeholder="officer@gmail.com" />

        {/* Compact Location */}
        <div style={{
          marginBottom: 10, padding: "10px 12px",
          background: "linear-gradient(135deg,#eff6ff,#dbeafe)",
          borderRadius: 8, borderLeft: "3px solid #3b82f6"
        }}>
          <div style={{ fontSize: 11, fontWeight: 700, color: "#1d4ed8", marginBottom: 8 }}>📍 {t("locationInfo")}</div>
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "8px 12px" }}>
            <div>
              <label style={cLbl}>{t("province")} *</label>
              <select value={province} onChange={e => setL("province", e.target.value)} style={cSel}>
                <option value="">{t("selectProvince")}</option>
                {provinces.map(p => <option key={p} value={p}>{p}</option>)}
              </select>
            </div>
            <div>
              <label style={cLbl}>{t("district")} *</label>
              <select value={district} onChange={e => setL("district", e.target.value)}
                style={{ ...cSel, opacity: !province ? 0.5 : 1 }} disabled={!province}>
                <option value="">{t("selectDistrict")}</option>
                {districts.map(d => <option key={d} value={d}>{d}</option>)}
              </select>
            </div>
            <div>
              <label style={cLbl}>{t("sector")} *</label>
              <select value={sector} onChange={e => setL("sector", e.target.value)}
                style={{ ...cSel, opacity: !district ? 0.5 : 1 }} disabled={!district}>
                <option value="">{sectors.length === 0 && district ? `(N/A for ${district})` : t("selectSector")}</option>
                {sectors.map(s => <option key={s} value={s}>{s}</option>)}
              </select>
            </div>
            <div>
              <label style={cLbl}>{t("cell")} *</label>
              <select value={cell} onChange={e => setL("cell", e.target.value)}
                style={{ ...cSel, opacity: !sector ? 0.5 : 1 }} disabled={!sector}>
                <option value="">{t("selectCell")}</option>
                {cells.map(c => <option key={c} value={c}>{c}</option>)}
              </select>
            </div>
            <div style={{ gridColumn: "1 / -1" }}>
              <label style={cLbl}>{t("village")} *</label>
              <select value={village} onChange={e => setL("village", e.target.value)}
                style={{ ...cSel, opacity: !cell ? 0.5 : 1 }} disabled={!cell}>
                <option value="">{t("selectVillage")}</option>
                {villages.map(v => <option key={v} value={v}>{v}</option>)}
              </select>
            </div>
          </div>
        </div>

        {/* Buttons */}
        <div style={{ display: "flex", gap: 10, marginTop: 10 }}>
          <Btn onClick={submit} disabled={loading} style={{ flex: 1, justifyContent: "center", padding: "9px 16px" }}>
            {loading ? <Spinner /> : t("addOfficerBtn")}
          </Btn>
          <Btn variant="outline" onClick={onClose} style={{ padding: "9px 20px" }}>{t("cancel")}</Btn>
        </div>
      </div>
    </div>
  );
};

const UsersPage = ({ user }) => {
  const isAdmin = user?.role === "admin";
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [msg, setMsg] = useState("");
  const [toggling, setToggling] = useState(null);
  const [showAdd, setShowAdd] = useState(false);
  const [roleFilter, setRoleFilter] = useState("");
  const [sectorFilter, setSectorFilter] = useState("");

  const load = () => {
    api("/officer/users").then(data => {
      console.log("👥 Users API response:", JSON.stringify(data, null, 2));
      setUsers(data);
    }).finally(() => setLoading(false));
  };
  useEffect(load, []);
  const toggleUser = async (id, cur) => {
    setToggling(id);
    try {
      await api(`/officer/users/${id}/toggle`, { method: "PUT" });
      setMsg(t("userUpdated"));
      setUsers(prev => prev.map(u => u.id === id ? { ...u, is_active: !cur } : u));
    } catch (e) { setMsg(e.message); } finally { setToggling(null); }
  };
  const deleteUser = async (id) => {
    if (!window.confirm(t("deleteConfirm"))) return;
    await api(`/officer/users/${id}`, { method: "DELETE" });
    setMsg(t("userDeleted")); load();
  };
  return (
    <div className="fade-in">
      {showAdd && <AddOfficerModal onClose={() => setShowAdd(false)}
        onAdded={() => { setMsg("Agri-Officer added successfully!"); load(); }} />}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: 20 }}>
        <div>
          <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 6 }}>
            {t("manageUsersTitle")}
          </h2>
          <p style={{ color: "#666" }}>{t("manageUsersSub")}</p>
        </div>
        {isAdmin && (
          <Btn onClick={() => setShowAdd(true)} style={{ flexShrink: 0 }}>{t("addOfficer")}</Btn>
        )}
      </div>
      <Alert msg={msg} type="success" />

      {isAdmin && (
        <div style={{ display: "flex", gap: 12, marginBottom: 16 }}>
          <select 
            value={roleFilter} 
            onChange={e => setRoleFilter(e.target.value)} 
            style={{ padding: "8px 12px", borderRadius: 6, border: "1px solid #cbd5e1", outline: "none", fontFamily: "'DM Sans',sans-serif", fontSize: 13 }}
          >
            <option value="">-- All Roles --</option>
            <option value="farmer">Farmer</option>
            <option value="agri_officer">Agri-Officer</option>
          </select>
          <select 
            value={sectorFilter} 
            onChange={e => setSectorFilter(e.target.value)}
            style={{ padding: "8px 12px", borderRadius: 6, border: "1px solid #cbd5e1", width: 220, outline: "none", fontFamily: "'DM Sans',sans-serif", fontSize: 13 }} 
          >
            <option value="">-- All Sectors --</option>
            <option value="Gishamvu">Gishamvu</option>
            <option value="Huye">Huye</option>
            <option value="Karama">Karama</option>
            <option value="Kigoma">Kigoma</option>
            <option value="Kinazi">Kinazi</option>
            <option value="Maraba">Maraba</option>
            <option value="Mbazi">Mbazi</option>
            <option value="Mukura">Mukura</option>
            <option value="Ngoma">Ngoma</option>
            <option value="Ruhashya">Ruhashya</option>
            <option value="Rusatira">Rusatira</option>
            <option value="Rwaniro">Rwaniro</option>
            <option value="Simbi">Simbi</option>
            <option value="Tumba">Tumba</option>
          </select>
        </div>
      )}

      <Card style={{ padding: 0, overflow: "hidden" }}>
        <table style={{ width: "100%", borderCollapse: "collapse" }}>
          <thead>
            <tr style={{ background: "#f0f4f8" }}>
              {[
                t("name"), t("emailCol"), t("roleCol"), t("locationCol"),
                t("predictions"), t("joined"),
                ...(isAdmin ? [t("status")] : [])
              ].map(h => (
                <th key={h} style={{
                  padding: "14px 16px", textAlign: "left",
                  fontSize: 12, fontWeight: 700, color: "#1e3a8a",
                  textTransform: "uppercase", letterSpacing: 0.5
                }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={isAdmin ? 7 : 6} style={{ padding: 40, textAlign: "center" }}><Spinner /></td></tr>
            ) : users
              .filter(u => isAdmin ? true : u.role === "farmer")
              .filter(u => roleFilter ? u.role === roleFilter : true)
              .filter(u => sectorFilter ? (u.sector || "").toLowerCase().includes(sectorFilter.toLowerCase()) : true)
              .map(u => (
                <tr key={u.id} style={{
                  borderTop: "1px solid #f0f4f8",
                  opacity: toggling === u.id ? 0.6 : 1, transition: "opacity 0.2s"
                }}>
                  <td style={{ padding: "14px 16px", fontWeight: 600, fontSize: 14 }}>
                    {u.first_name} {u.last_name}
                  </td>
                  <td style={{ padding: "14px 16px", fontSize: 13, color: "#666" }}>{u.email}</td>
                  <td style={{ padding: "14px 16px" }}>
                    <span style={{
                      background: u.role === "farmer" ? "#dbeafe" : "#fff3e0",
                      color: u.role === "farmer" ? "#1d4ed8" : "#e67e22",
                      padding: "3px 10px", borderRadius: 10, fontSize: 12, fontWeight: 600
                    }}>
                      {u.role === "farmer" 
                        ? `🌾 ${t("farmer")}` 
                        : `👨‍🌾 ${u.district || "District"} Officer`}
                    </span>
                  </td>
                  <td style={{ padding: "14px 16px", fontSize: 12, color: "#555" }}>
                    {(() => {
                      const parts = [u.village, u.cell, u.sector, u.district, u.province].filter(Boolean);
                      if (parts.length === 0) return <span style={{ color: "#ccc" }}>—</span>;
                      // Show up to 2 most specific parts
                      return <span title={parts.join(', ')}>{parts.slice(0, 2).join(', ')}</span>;
                    })()}
                  </td>
                  <td style={{ padding: "14px 16px", fontSize: 14, fontWeight: 600, color: "#1d4ed8" }}>
                    {u.total_predictions}
                  </td>
                  <td style={{ padding: "14px 16px", fontSize: 13, color: "#888" }}>{u.created_at}</td>
                  {isAdmin && (
                    <td style={{ padding: "14px 16px" }}>
                      <ToggleSwitch checked={!!u.is_active} onChange={() => toggleUser(u.id, u.is_active)} label={true} />
                    </td>
                  )}
                </tr>
              ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
};

// TREATMENTS PAGE
// ══════════════════════════════════════════════════════════════════
const TreatmentsPage = () => {
  const [treatments, setTreatments] = useState([]);
  const [editing, setEditing] = useState(null);
  const [form, setForm] = useState({});
  const [msg, setMsg] = useState("");
  const [loading, setLoading] = useState(true);

  const load = () => {
    api("/officer/treatments").then(setTreatments).finally(() => setLoading(false));
  };
  useEffect(load, []);

  const save = async () => {
    await api(`/officer/treatments/${editing}`, { method: "PUT", body: JSON.stringify(form) });
    setMsg(t("treatmentUpdated")); setEditing(null); load();
  };

  return (
    <div className="fade-in">
      <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 6 }}>
        {t("treatmentsTitle")}
      </h2>
      <p style={{ color: "#666", marginBottom: 28 }}>{t("treatmentsSub")}</p>
      <Alert msg={msg} type="success" />

      {loading ? (
        <div style={{ textAlign: "center", padding: 60 }}><Spinner /></div>
      ) : (
        <Card style={{ padding: 0, overflow: "hidden" }}>
          <table style={{ width: "100%", borderCollapse: "collapse" }}>
            <thead>
              <tr style={{ background: "#f0f4f8" }}>
                {["Disease", t("description"), t("treatment"), t("prevention"), t("actions")].map(h => (
                  <th key={h} style={{
                    padding: "14px 16px", textAlign: "left",
                    fontSize: 12, fontWeight: 700, color: "#1e3a8a",
                    textTransform: "uppercase", letterSpacing: 0.5
                  }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {treatments.map(tr => (
                <React.Fragment key={tr.id}>
                  {editing === tr.id ? (
                    <tr style={{ background: "#f8fafc" }}>
                      <td colSpan={5} style={{ padding: "20px" }}>
                        <div style={{ maxWidth: 800, margin: "0 auto" }}>
                          <h3 style={{ fontWeight: 700, marginBottom: 16, color: "#1d4ed8" }}>
                            {t("editing")}: {tr.disease.replace("Tomato_", "").replace(/_/g, " ")}
                          </h3>
                          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20 }}>
                            {/* English fields */}
                            <div>
                              <div style={{ marginBottom: 8, padding: "6px 10px", background: "#eff6ff", borderRadius: 6, fontSize: 11, fontWeight: 700, color: "#1d4ed8" }}>🇬🇧 English</div>
                              {[["description", t("description").replace("📋 ", "")],
                              ["treatment", t("treatment").replace("💊 ", "")],
                              ["prevention", t("prevention").replace("🛡️ ", "")]].map(([field, label]) => (
                                <div key={field} style={{ marginBottom: 14 }}>
                                  <label style={{ display: "block", fontSize: 13, fontWeight: 600, color: "#1e3a8a", marginBottom: 6 }}>{label}</label>
                                  <textarea value={form[field] || ""} onChange={e => setForm({ ...form, [field]: e.target.value })} rows={3} style={{ width: "100%", padding: "10px 14px", border: "1.5px solid #cbd5e1", borderRadius: 10, fontSize: 13, resize: "vertical", outline: "none", fontFamily: "'DM Sans',sans-serif" }} />
                                </div>
                              ))}
                            </div>
                            {/* Kinyarwanda fields */}
                            <div>
                              <div style={{ marginBottom: 8, padding: "6px 10px", background: "#fff8e1", borderRadius: 6, fontSize: 11, fontWeight: 700, color: "#e67e22" }}>🇷🇼 Kinyarwanda</div>
                              {[["description_rw", t("description").replace("📋 ", "")],
                              ["treatment_rw", t("treatment").replace("💊 ", "")],
                              ["prevention_rw", t("prevention").replace("🛡️ ", "")]].map(([field, label]) => (
                                <div key={field} style={{ marginBottom: 14 }}>
                                  <label style={{ display: "block", fontSize: 13, fontWeight: 600, color: "#92400e", marginBottom: 6 }}>{label} (Kinyarwanda)</label>
                                  <textarea value={form[field] || ""} onChange={e => setForm({ ...form, [field]: e.target.value })} rows={3} style={{ width: "100%", padding: "10px 14px", border: "1.5px solid #fcd34d", borderRadius: 10, fontSize: 13, resize: "vertical", outline: "none", fontFamily: "'DM Sans',sans-serif" }} />
                                </div>
                              ))}
                            </div>
                          </div>
                          <div style={{ display: "flex", gap: 10, marginTop: 10 }}>
                            <Btn onClick={save}>{t("saveChanges")}</Btn>
                            <Btn variant="outline" onClick={() => setEditing(null)}>{t("cancel")}</Btn>
                          </div>
                        </div>
                      </td>
                    </tr>
                  ) : (
                    <tr style={{ borderTop: "1px solid #f0f4f8" }}>
                      <td style={{ padding: "14px 16px", fontWeight: 600, fontSize: 14, color: "#1a2e1a" }}>
                        {tr.disease.replace("Tomato_", "").replace(/_/g, " ")}
                      </td>
                      <td style={{ padding: "14px 16px", fontSize: 13, color: "#555", maxWidth: 200 }}>
                        {_lang === "rw" ? (tr.description_rw || tr.description) : tr.description}
                      </td>
                      <td style={{ padding: "14px 16px", fontSize: 13, color: "#555", maxWidth: 200 }}>
                        {_lang === "rw" ? (tr.treatment_rw || tr.treatment) : tr.treatment}
                      </td>
                      <td style={{ padding: "14px 16px", fontSize: 13, color: "#555", maxWidth: 200 }}>
                        {_lang === "rw" ? (tr.prevention_rw || tr.prevention) : tr.prevention}
                      </td>
                      <td style={{ padding: "14px 16px" }}>
                        <Btn small variant="outline"
                          onClick={() => {
                            setEditing(tr.id); setForm({
                              description: tr.description, treatment: tr.treatment, prevention: tr.prevention,
                              description_rw: tr.description_rw, treatment_rw: tr.treatment_rw, prevention_rw: tr.prevention_rw
                            });
                          }}>
                          {t("editBtn")}
                        </Btn>
                      </td>
                    </tr>
                  )}
                </React.Fragment>
              ))}
            </tbody>
          </table>
        </Card>
      )}
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// DISTRICT REPORTS PAGE
// ══════════════════════════════════════════════════════════════════
const ReportsPage = () => {
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [formData, setFormData] = useState({
    report_title: "",
    report_content: "",
    report_period: "Monthly"
  });
  const [msg, setMsg] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const loadReports = () => {
    setLoading(true);
    api("/officer/reports")
      .then(setReports)
      .finally(() => setLoading(false));
  };

  useEffect(loadReports, []);

  const submitReport = async () => {
    if (!formData.report_title || !formData.report_content) {
      setMsg("Please fill in all fields");
      return;
    }
    setSubmitting(true);
    try {
      await api("/officer/reports", {
        method: "POST",
        body: JSON.stringify(formData)
      });
      setMsg(t("reportSubmitted"));
      setShowForm(false);
      setFormData({ report_title: "", report_content: "", report_period: "Monthly" });
      loadReports();
    } catch (e) {
      setMsg(e.message);
    } finally {
      setSubmitting(false);
    }
  };

  const deleteReport = async (id) => {
    if (!window.confirm(t("deleteReportConfirm"))) return;
    try {
      await api(`/officer/reports/${id}`, { method: "DELETE" });
      setMsg(t("reportDeleted"));
      loadReports();
    } catch (e) {
      setMsg(e.message);
    }
  };

  return (
    <div className="fade-in">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: 20 }}>
        <div>
          <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 6 }}>
            {t("districtReports")}
          </h2>
          <p style={{ color: "#666" }}>{t("districtReportsSub")}</p>
        </div>
        <Btn onClick={() => setShowForm(true)} style={{ flexShrink: 0 }}>
          {t("submitNewReport")}
        </Btn>
      </div>

      <Alert msg={msg} type={msg.includes("success") ? "success" : "error"} />

      {/* Report Form Modal */}
      {showForm && (
        <div style={{
          position: "fixed", inset: 0, background: "rgba(0,0,0,0.5)",
          display: "flex", alignItems: "center", justifyContent: "center", zIndex: 1000
        }}
          onClick={e => { if (e.target === e.currentTarget) setShowForm(false); }}>
          <div style={{
            background: "#fff", borderRadius: 16, width: "100%", maxWidth: 600,
            maxHeight: "90vh", overflowY: "auto", padding: 28,
            boxShadow: "0 20px 60px rgba(0,0,0,0.3)"
          }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 20 }}>
              <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 20, color: "#1a2e1a" }}>
                {t("submitNewReport")}
              </h2>
              <button onClick={() => setShowForm(false)} style={{
                background: "none", border: "none",
                fontSize: 22, cursor: "pointer", color: "#888", lineHeight: 1
              }}>×</button>
            </div>

            <Input
              label={t("reportTitleLabel")}
              value={formData.report_title}
              onChange={val => setFormData({ ...formData, report_title: val })}
              placeholder="e.g., Monthly Tomato Disease Report - May 2026"
              required
            />

            <div style={{ marginBottom: 16 }}>
              <label style={{
                display: "block", marginBottom: 6, fontSize: 13,
                fontWeight: 600, color: "#1e3a8a"
              }}>{t("reportPeriod")} *</label>
              <select
                value={formData.report_period}
                onChange={e => setFormData({ ...formData, report_period: e.target.value })}
                style={{
                  width: "100%", padding: "11px 14px", border: "1.5px solid #cbd5e1",
                  borderRadius: 10, fontSize: 14, outline: "none", background: "#f8fafc",
                  fontFamily: "'DM Sans',sans-serif"
                }}>
                <option value="Weekly">{t("weekly")}</option>
                <option value="Monthly">{t("monthly")}</option>
                <option value="Quarterly">{t("quarterly")}</option>
                <option value="Annual">{t("annual")}</option>
              </select>
            </div>

            <div style={{ marginBottom: 16 }}>
              <label style={{
                display: "block", marginBottom: 6, fontSize: 13,
                fontWeight: 600, color: "#1e3a8a"
              }}>{t("reportContent")} *</label>
              <textarea
                value={formData.report_content}
                onChange={e => setFormData({ ...formData, report_content: e.target.value })}
                placeholder={t("reportContentPlaceholder")}
                rows={10}
                style={{
                  width: "100%", padding: "11px 14px", border: "1.5px solid #cbd5e1",
                  borderRadius: 10, fontSize: 14, outline: "none", background: "#f8fafc",
                  fontFamily: "'DM Sans',sans-serif", resize: "vertical"
                }}
              />
            </div>

            <div style={{ display: "flex", gap: 10 }}>
              <Btn onClick={submitReport} disabled={submitting} style={{ flex: 1, justifyContent: "center" }}>
                {submitting ? <Spinner /> : t("submitReport")}
              </Btn>
              <Btn variant="outline" onClick={() => setShowForm(false)}>{t("cancel")}</Btn>
            </div>
          </div>
        </div>
      )}

      {/* Reports List */}
      {loading ? (
        <div style={{ textAlign: "center", padding: 60 }}><Spinner /></div>
      ) : reports.length === 0 ? (
        <Card style={{ textAlign: "center", padding: 60 }}>
          <div style={{ fontSize: 48, marginBottom: 12 }}>📄</div>
          <p style={{ color: "#888" }}>{t("noReports")}</p>
        </Card>
      ) : (
        <div style={{ display: "grid", gap: 16 }}>
          {reports.map(report => (
            <Card key={report.id} style={{ padding: 24 }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: 16 }}>
                <div style={{ flex: 1 }}>
                  <h3 style={{
                    fontFamily: "'Playfair Display',serif", fontSize: 18,
                    color: "#1a2e1a", marginBottom: 4
                  }}>
                    {report.report_title}
                  </h3>
                  <div style={{ display: "flex", gap: 12, fontSize: 12, color: "#888" }}>
                    <span>📅 {report.report_period}</span>
                    <span>•</span>
                    <span>{t("submittedAt")}: {report.submitted_at}</span>
                  </div>
                </div>
                <Btn small variant="danger" onClick={() => deleteReport(report.id)}>
                  {t("deleteReport")}
                </Btn>
              </div>

              <div style={{
                padding: "12px 16px", background: "#f0f4f8", borderRadius: 10,
                marginBottom: 14, borderLeft: "4px solid #3b82f6"
              }}>
                <div style={{ fontSize: 12, fontWeight: 700, color: "#1d4ed8", marginBottom: 8 }}>
                  {t("statistics")}
                </div>
                <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 12 }}>
                  <div>
                    <div style={{ fontSize: 11, color: "#888" }}>{t("totalFarmers")}</div>
                    <div style={{ fontSize: 18, fontWeight: 700, color: "#1d4ed8" }}>
                      {report.total_farmers}
                    </div>
                  </div>
                  <div>
                    <div style={{ fontSize: 11, color: "#888" }}>{t("totalPredictions")}</div>
                    <div style={{ fontSize: 18, fontWeight: 700, color: "#2980b9" }}>
                      {report.total_predictions}
                    </div>
                  </div>
                  <div>
                    <div style={{ fontSize: 11, color: "#888" }}>{t("diseasedCases")}</div>
                    <div style={{ fontSize: 18, fontWeight: 700, color: "#c0392b" }}>
                      {report.diseased_cases}
                    </div>
                  </div>
                  <div>
                    <div style={{ fontSize: 11, color: "#888" }}>{t("healthyCases")}</div>
                    <div style={{ fontSize: 18, fontWeight: 700, color: "#2563eb" }}>
                      {report.healthy_cases}
                    </div>
                  </div>
                </div>
              </div>

              <div>
                <div style={{ fontSize: 12, fontWeight: 700, color: "#1e3a8a", marginBottom: 6 }}>
                  {t("reportContentLabel")}
                </div>
                <div style={{
                  fontSize: 13, color: "#555", lineHeight: 1.6,
                  whiteSpace: "pre-wrap"
                }}>
                  {report.report_content}
                </div>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// ABOUT PAGE
// ══════════════════════════════════════════════════════════════════
const AboutPage = () => {
  return (
    <div className="fade-in">
      <div style={{ marginBottom: 28 }}>
        <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 4, color: "#1a2e1a" }}>
          {t("aboutTitle")}
        </h2>
        <p style={{ color: "#666" }}>{t("aboutSub")}</p>
      </div>

      <Card style={{ padding: "32px" }}>
        <h3 style={{ fontSize: 20, color: "#1d4ed8", marginBottom: 16 }}>{t("ourMission")}</h3>
        <p style={{ fontSize: 15, lineHeight: 1.6, color: "#444", marginBottom: 24 }}>
          {t("missionText")}
        </p>

        <h3 style={{ fontSize: 20, color: "#1d4ed8", marginBottom: 16 }}>{t("howItWorksTitle")}</h3>
        <p style={{ fontSize: 15, lineHeight: 1.6, color: "#444", marginBottom: 24 }}>
          {t("howItWorksText")}
        </p>

        <h3 style={{ fontSize: 20, color: "#1d4ed8", marginBottom: 16 }}>{t("contactSupport")}</h3>
        <p style={{ fontSize: 15, lineHeight: 1.6, color: "#444" }}>
          {t("supportText")} <strong style={{ color: "#1d4ed8" }}>support@tomatoguard.com</strong>.
        </p>
      </Card>
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// PROFILE PAGE
// ══════════════════════════════════════════════════════════════════
const ProfilePage = ({ user }) => {
  const [oldPassword, setOldPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (newPassword !== confirmPassword) {
      return setError(t("pwdMismatch"));
    }
    if (newPassword.length < 6) {
      return setError(t("pwdLength"));
    }
    setLoading(true);
    setError("");
    setSuccess("");
    try {
      await api("/auth/change-password", {
        method: "POST",
        body: JSON.stringify({ old_password: oldPassword, new_password: newPassword })
      });
      setSuccess(t("passwordUpdated"));
      setOldPassword("");
      setNewPassword("");
      setConfirmPassword("");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fade-in">
      <div style={{ marginBottom: 28 }}>
        <h2 style={{ fontFamily: "'Playfair Display',serif", fontSize: 26, marginBottom: 4, color: "#1a2e1a" }}>
          {t("profile")}
        </h2>
        <p style={{ color: "#666" }}>{t("profileSub")}</p>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 24 }}>
        <Card>
          <h3 style={{ fontSize: 18, color: "#1d4ed8", marginBottom: 16 }}>{t("personalInfo")}</h3>
          <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
            <div>
              <div style={{ fontSize: 12, color: "#888", fontWeight: 600, textTransform: "uppercase" }}>{t("name")}</div>
              <div style={{ fontSize: 15, fontWeight: 500, color: "#1a2e1a" }}>{user.first_name} {user.last_name}</div>
            </div>
            <div>
              <div style={{ fontSize: 12, color: "#888", fontWeight: 600, textTransform: "uppercase" }}>{t("emailCol")}</div>
              <div style={{ fontSize: 15, fontWeight: 500, color: "#1a2e1a" }}>{user.email}</div>
            </div>
            <div>
              <div style={{ fontSize: 12, color: "#888", fontWeight: 600, textTransform: "uppercase" }}>{t("systemRole")}</div>
              <div style={{ fontSize: 15, fontWeight: 500, textTransform: "capitalize", color: "#1a2e1a" }}>{user.role === "agri_officer" ? t("agriOfficer") : t("farmer")}</div>
            </div>
          </div>
        </Card>

        <Card>
          <h3 style={{ fontSize: 18, color: "#1d4ed8", marginBottom: 16 }}>{t("changePasswordTitle")}</h3>
          <Alert msg={error} />
          {success && <div style={{ background: "#dcfce7", color: "#166534", padding: "10px 14px", borderRadius: 8, fontSize: 13, marginBottom: 16, border: "1px solid #bbf7d0" }}>{success}</div>}
          
          <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: 14 }}>
            <Input label={t("currentPassword")} type="password" value={oldPassword} onChange={setOldPassword} required />
            <Input label={t("newPassword")} type="password" value={newPassword} onChange={setNewPassword} required />
            <Input label={t("confirmNewPassword")} type="password" value={confirmPassword} onChange={setConfirmPassword} required />
            
            <Btn style={{ marginTop: 8 }} disabled={loading}>
              {loading ? <Spinner /> : t("updatePasswordBtn")}
            </Btn>
          </form>
        </Card>
      </div>
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// FORCE PASSWORD CHANGE MODAL
// ══════════════════════════════════════════════════════════════════
const ForcePasswordChangeModal = ({ onSuccess }) => {
  const [oldPassword, setOldPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (newPassword !== confirmPassword) {
      return setError("New passwords do not match.");
    }
    if (newPassword.length < 6) {
      return setError("New password must be at least 6 characters.");
    }
    setLoading(true);
    setError("");
    try {
      await api("/auth/change-password", {
        method: "POST",
        body: JSON.stringify({ old_password: oldPassword, new_password: newPassword })
      });
      onSuccess();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fade-in" style={{
      position: "fixed", inset: 0, background: "rgba(10,25,47,0.85)", zIndex: 9999,
      display: "flex", alignItems: "center", justifyContent: "center", padding: 20, backdropFilter: "blur(4px)"
    }}>
      <Card style={{ width: "100%", maxWidth: 400 }}>
        <div style={{ textAlign: "center", marginBottom: 20 }}>
          <div style={{ fontSize: 40, marginBottom: 10 }}>🔒</div>
          <h2 style={{ fontFamily: "'Playfair Display',serif", color: "#1d4ed8", fontSize: 24, marginBottom: 8 }}>
            Change Required
          </h2>
          <p style={{ color: "#666", fontSize: 14 }}>
            For your security, please change your auto-generated password before continuing.
          </p>
        </div>

        <Alert msg={error} />

        <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: 16, marginTop: 16 }}>
          <Input label="Old Password" type="password" value={oldPassword} onChange={setOldPassword} required />
          <Input label="New Password" type="password" value={newPassword} onChange={setNewPassword} required />
          <Input label="Confirm New Password" type="password" value={confirmPassword} onChange={setConfirmPassword} required />
          
          <Btn style={{ width: "100%", justifyContent: "center", marginTop: 8 }} disabled={loading}>
            {loading ? <Spinner /> : "Update Password"}
          </Btn>
        </form>
      </Card>
    </div>
  );
};

// ══════════════════════════════════════════════════════════════════
// MAIN APP
// ══════════════════════════════════════════════════════════════════
export default function App() {
  const [lang, setLang] = useState("en");
  const [user, setUser] = useState(() => {
    try { return JSON.parse(localStorage.getItem("user")); } catch { return null; }
  });
  const [page, setPage] = useState(() =>
    (() => { try { const u = JSON.parse(localStorage.getItem("user")); return u?.role === "farmer" ? "predict" : "dashboard"; } catch { return "predict"; } })()
  );

  // Wire up global lang
  _lang = lang;
  _setLang = setLang;

  const handleLogin = (u) => {
    localStorage.setItem("user", JSON.stringify(u));
    setUser(u);
    setPage(u.role === "farmer" ? "predict" : "dashboard");
  };

  const handleLogout = async () => {
    try { await api("/auth/logout", { method: "POST" }); } catch { }
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    setUser(null);
  };

  const handlePasswordChanged = () => {
    const updatedUser = { ...user, needs_password_change: false };
    localStorage.setItem("user", JSON.stringify(updatedUser));
    setUser(updatedUser);
  };

  if (!user) return <AuthPage onLogin={handleLogin} />;

  const pages = {
    predict: <PredictPage user={user} />,
    history: <HistoryPage user={user} />,
    dashboard: <DashboardPage />,
    users: <UsersPage user={user} />,
    treatments: <TreatmentsPage />,
    reports: <ReportsPage />,
    profile: <ProfilePage user={user} />,
    about: <AboutPage />
  };

  return (
    <>
      <Layout user={user} onLogout={handleLogout} activePage={page} setPage={setPage}>
        {pages[page] || pages[user.role === "farmer" ? "predict" : "dashboard"]}
      </Layout>
      {user.needs_password_change && <ForcePasswordChangeModal onSuccess={handlePasswordChanged} />}
    </>
  );
}
