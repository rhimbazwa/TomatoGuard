"""Patches App.jsx with Rwanda location picker, new signup form, and add-officer modal."""
import re

with open('App.jsx', 'r', encoding='utf-8') as f:
    src = f.read()

# ── 1. Insert RwandaLocationPicker + SignupForm before the AUTH PAGE comment ──
insert_before = '// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\r\n// AUTH PAGE'

new_components = r"""// ─── Rwanda Location Picker ───────────────────────────────────────
const selSt = {
  width: "100%", padding: "10px 12px", border: "1.5px solid #cbd5e1",
  borderRadius: 10, fontSize: 13, background: "#f8fafc", outline: "none",
  fontFamily: "'DM Sans',sans-serif", color: "#1a2e1a",
};
const RwandaLocationPicker = ({ value, onChange, locationData }) => {
  const { province = "", district = "", sector = "", cell = "", village = "" } = value;
  const loc     = locationData || {};
  const provinces = loc.provinces || [];
  const districts = province ? (loc.districts?.[province] || []) : [];
  const huye    = loc.hierarchy?.["Huye"] || {};
  const sectors = district === "Huye" ? Object.keys(huye) : [];
  const cells   = (district === "Huye" && sector && huye[sector]) ? Object.keys(huye[sector]) : [];
  const villages= (district === "Huye" && sector && cell && huye[sector]?.[cell]) ? huye[sector][cell] : [];

  const set = (field, val) => {
    const next = { province, district, sector, cell, village, [field]: val };
    if (field === "province") { next.district = ""; next.sector = ""; next.cell = ""; next.village = ""; }
    if (field === "district") { next.sector = ""; next.cell = ""; next.village = ""; }
    if (field === "sector")   { next.cell = ""; next.village = ""; }
    if (field === "cell")     { next.village = ""; }
    onChange(next);
  };
  const lbl = (k) => (
    <label style={{ display:"block", marginBottom:5, fontSize:12,
      fontWeight:700, color:"#1e3a8a", textTransform:"uppercase", letterSpacing:0.4 }}>
      {t(k)} *
    </label>
  );
  return (
    <div style={{ marginBottom:14, padding:"12px 14px",
      background:"linear-gradient(135deg,#eff6ff,#dbeafe)",
      borderRadius:10, borderLeft:"4px solid #3b82f6", marginTop:4 }}>
      <div style={{ fontSize:12, fontWeight:700, color:"#1d4ed8",
        marginBottom:10, textTransform:"uppercase", letterSpacing:0.5 }}>
        📍 {t("locationInfo")}
      </div>
      <div style={{ display:"grid", gridTemplateColumns:"1fr 1fr", gap:"10px 14px" }}>
        <div>{lbl("province")}
          <select value={province} onChange={e=>set("province",e.target.value)} style={selSt}>
            <option value="">{t("selectProvince")}</option>
            {provinces.map(p=><option key={p} value={p}>{p}</option>)}
          </select>
        </div>
        <div>{lbl("district")}
          <select value={district} onChange={e=>set("district",e.target.value)}
            style={{...selSt,opacity:!province?0.5:1}} disabled={!province}>
            <option value="">{t("selectDistrict")}</option>
            {districts.map(d=><option key={d} value={d}>{d}</option>)}
          </select>
        </div>
        <div>{lbl("sector")}
          <select value={sector} onChange={e=>set("sector",e.target.value)}
            style={{...selSt,opacity:!district?0.5:1}} disabled={!district}>
            <option value="">{sectors.length===0&&district?`(N/A for ${district})`:t("selectSector")}</option>
            {sectors.map(s=><option key={s} value={s}>{s}</option>)}
          </select>
        </div>
        <div>{lbl("cell")}
          <select value={cell} onChange={e=>set("cell",e.target.value)}
            style={{...selSt,opacity:!sector?0.5:1}} disabled={!sector}>
            <option value="">{t("selectCell")}</option>
            {cells.map(c=><option key={c} value={c}>{c}</option>)}
          </select>
        </div>
        <div style={{gridColumn:"1 / -1"}}>{lbl("village")}
          <select value={village} onChange={e=>set("village",e.target.value)}
            style={{...selSt,opacity:!cell?0.5:1}} disabled={!cell}>
            <option value="">{t("selectVillage")}</option>
            {villages.map(v=><option key={v} value={v}>{v}</option>)}
          </select>
        </div>
      </div>
    </div>
  );
};

// ─── Signup Sub-form ──────────────────────────────────────────────
const SignupForm = ({ onError, setLoading, loading }) => {
  const [firstName, setFirstName] = useState("");
  const [lastName,  setLastName]  = useState("");
  const [nid,       setNid]       = useState("");
  const [phone,     setPhone]     = useState("");
  const [email,     setEmail]     = useState("");
  const [loc, setLoc]             = useState({ province:"",district:"",sector:"",cell:"",village:"" });
  const [locationData, setLocationData] = useState(null);
  useEffect(() => {
    fetch("http://localhost:5000/api/locations")
      .then(r=>r.json()).then(setLocationData).catch(()=>{});
  }, []);
  const submit = async () => {
    onError(""); setLoading(true);
    try {
      await api("/auth/signup", { method:"POST", body:JSON.stringify({
        first_name:firstName, last_name:lastName, nid, phone_number:phone, email,
        province:loc.province, district:loc.district, sector:loc.sector,
        cell:loc.cell, village:loc.village,
      })});
      alert("Account created! Check your email for the password, then log in.");
    } catch(e) { onError(e.message); }
    finally { setLoading(false); }
  };
  return (
    <>
      <div style={{display:"grid",gridTemplateColumns:"1fr 1fr",gap:"0 12px"}}>
        <Input label={t("firstName")} value={firstName} onChange={setFirstName} placeholder="Rebecca" required />
        <Input label={t("lastName")}  value={lastName}  onChange={setLastName}  placeholder="HIMBAZWA" required />
      </div>
      <Input label={t("nid")}         value={nid}   onChange={setNid}   placeholder="1 XXXX X XXXXXXX X XX" required />
      <Input label={t("phoneNumber")} value={phone} onChange={setPhone} placeholder="+250 7XX XXX XXX" required />
      <Input label={t("email")} type="email" value={email} onChange={setEmail} placeholder="you@gmail.com" required />
      <RwandaLocationPicker value={loc} onChange={setLoc} locationData={locationData} />
      <p style={{fontSize:11,color:"#888",margin:"4px 0 14px",textAlign:"center"}}>
        💡 {t("signupNote")}
      </p>
      <Btn onClick={submit} disabled={loading} style={{width:"100%",justifyContent:"center"}}>
        {loading ? <Spinner /> : t("createAccount")}
      </Btn>
    </>
  );
};

"""

src = src.replace(insert_before, new_components + insert_before, 1)

# ── 2. Replace old AuthPage body (state + submit + return) ──────────
old_auth = '''const AuthPage = ({ onLogin }) => {
  const [lang] = useLang();
  const [mode, setMode]         = useState("login");
  const [fullName, setFullName] = useState("");
  const [email, setEmail]       = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole]         = useState("farmer");
  const [loading, setLoading]   = useState(false);
  const [error, setError]       = useState("");

  const submit = async () => {
    setError(""); setLoading(true);
    try {
      const body = mode === "login"
        ? { email, password }
        : { full_name: fullName, email, password, role };
      const data = await api(`/auth/${mode}`, { method: "POST", body: JSON.stringify(body) });
      localStorage.setItem("token", data.token);
      onLogin(data.user);
    } catch (e) { setError(e.message); }
    finally { setLoading(false); }
  };

  return (
    <div style={{ minHeight: "100vh", display: "flex", alignItems: "center",
      justifyContent: "center", background: "linear-gradient(135deg,#0a192f 0%,#1d4ed8 50%,#1e3a8a 100%)",
      padding: 20, position: "relative", overflow: "hidden" }}>

      {/* Lang switcher top-right */}
      <div style={{ position: "absolute", top: 20, right: 20 }}>
        <LangSwitcher />
      </div>

      {["10%,20%","80%,60%","50%,90%"].map((pos, i) => (
        <div key={i} style={{ position: "absolute",
          left: pos.split(",")[0], top: pos.split(",")[1],
          width: [300,200,250][i], height: [300,200,250][i],
          borderRadius: "50%", border: "1px solid rgba(255,255,255,0.05)",
          pointerEvents: "none" }} />
      ))}

      <div className="fade-in" style={{ width: "100%", maxWidth: 440 }}>
        <div style={{ textAlign: "center", marginBottom: 32 }}>
          <div style={{ fontSize: 56, marginBottom: 8 }}>🍅</div>
          <h1 style={{ fontFamily: "'Playfair Display',serif", fontSize: 30,
            color: "#fff", fontWeight: 700, letterSpacing: "-0.5px" }}>TomatoGuard</h1>
          <p style={{ color: "rgba(255,255,255,0.6)", fontSize: 14, marginTop: 4 }}>
            {t("appSubtitle")}
          </p>
        </div>

        <Card>
          <div style={{ display: "flex", background: "#f0f4f8", borderRadius: 10,
            padding: 4, marginBottom: 24 }}>
            {["login","signup"].map(m => (
              <button key={m} onClick={() => { setMode(m); setError(""); }}
                style={{ flex: 1, padding: "9px 0", border: "none", borderRadius: 8,
                  fontSize: 14, fontWeight: 600, transition: "all 0.2s",
                  background: mode === m ? "#fff" : "transparent",
                  color: mode === m ? "#1d4ed8" : "#888",
                  boxShadow: mode === m ? "0 2px 8px rgba(0,0,0,0.1)" : "none" }}>
                {m === "login" ? t("login") : t("signup")}
              </button>
            ))}
          </div>

          <Alert msg={error} />

          {mode === "signup" && (
            <Input label={t("fullName")} value={fullName} onChange={setFullName}
              placeholder="Rebecca HIMBAZWA" required />
          )}
          <Input label={t("email")} type="email" value={email}
            onChange={setEmail} placeholder="you@example.com" required />
          <Input label={t("password")} type="password" value={password}
            onChange={setPassword} placeholder="\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022" required />

          {mode === "signup" && (
            <div style={{ marginBottom: 16 }}>
              <label style={{ display: "block", marginBottom: 6, fontSize: 13,
                fontWeight: 600, color: "#1e3a8a" }}>{t("role")} *</label>
              <select value={role} onChange={e => setRole(e.target.value)}
                style={{ width: "100%", padding: "11px 14px", border: "1.5px solid #cbd5e1",
                  borderRadius: 10, fontSize: 14, background: "#f8fafc", outline: "none" }}>
                <option value="farmer">\U0001f33e {t("farmer")}</option>
                <option value="agri_officer">\U0001f468\u200d\U0001f4bc {t("agriOfficer")}</option>
              </select>
            </div>
          )}

          <Btn onClick={submit} disabled={loading} style={{ width: "100%", justifyContent: "center" }}>
            {loading ? <Spinner /> : (mode === "login" ? t("login") : t("createAccount"))}
          </Btn>

          {mode === "login" && (
            <p style={{ textAlign: "center", marginTop: 16, fontSize: 12, color: "#888" }}>
              {t("defaultAdmin")}
            </p>
          )}
        </Card>
      </div>
    </div>
  );
};'''

new_auth = '''const AuthPage = ({ onLogin }) => {
  const [mode, setMode]         = useState("login");
  const [email, setEmail]       = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading]   = useState(false);
  const [error, setError]       = useState("");

  return (
    <div style={{ minHeight:"100vh", display:"flex", alignItems:"center",
      justifyContent:"center", background:"linear-gradient(135deg,#0a192f 0%,#1d4ed8 50%,#1e3a8a 100%)",
      padding:20, position:"relative", overflow:"hidden" }}>

      <div style={{ position:"absolute", top:20, right:20 }}><LangSwitcher /></div>

      {["10%,20%","80%,60%","50%,90%"].map((pos,i)=>(
        <div key={i} style={{ position:"absolute",
          left:pos.split(",")[0], top:pos.split(",")[1],
          width:[300,200,250][i], height:[300,200,250][i],
          borderRadius:"50%", border:"1px solid rgba(255,255,255,0.05)",
          pointerEvents:"none" }} />
      ))}

      <div className="fade-in" style={{ width:"100%", maxWidth:mode==="signup"?580:440 }}>
        <div style={{ textAlign:"center", marginBottom:32 }}>
          <div style={{ fontSize:56, marginBottom:8 }}>🍅</div>
          <h1 style={{ fontFamily:"'Playfair Display',serif", fontSize:30,
            color:"#fff", fontWeight:700, letterSpacing:"-0.5px" }}>TomatoGuard</h1>
          <p style={{ color:"rgba(255,255,255,0.6)", fontSize:14, marginTop:4 }}>
            {t("appSubtitle")}
          </p>
        </div>

        <Card style={{ maxHeight:mode==="signup"?"88vh":"none", overflowY:mode==="signup"?"auto":"visible" }}>
          <div style={{ display:"flex", background:"#f0f4f8", borderRadius:10,
            padding:4, marginBottom:24 }}>
            {["login","signup"].map(m=>(
              <button key={m} onClick={()=>{setMode(m);setError("");}}
                style={{ flex:1, padding:"9px 0", border:"none", borderRadius:8,
                  fontSize:14, fontWeight:600, transition:"all 0.2s",
                  background:mode===m?"#fff":"transparent",
                  color:mode===m?"#1d4ed8":"#888",
                  boxShadow:mode===m?"0 2px 8px rgba(0,0,0,0.1)":"none" }}>
                {m==="login"?t("login"):t("signup")}
              </button>
            ))}
          </div>

          <Alert msg={error} />

          {mode==="signup" ? (
            <SignupForm onError={setError} setLoading={setLoading} loading={loading} />
          ) : (
            <>
              <Input label={t("email")} type="email" value={email}
                onChange={setEmail} placeholder="you@gmail.com" required />
              <Input label={t("password")} type="password" value={password}
                onChange={setPassword} placeholder="\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022" required />
              <Btn onClick={async()=>{
                setError(""); setLoading(true);
                try {
                  const data=await api("/auth/login",{method:"POST",body:JSON.stringify({email,password})});
                  localStorage.setItem("token",data.token);
                  onLogin(data.user);
                } catch(e){setError(e.message);}
                finally{setLoading(false);}
              }} disabled={loading} style={{width:"100%",justifyContent:"center"}}>
                {loading?<Spinner />:t("login")}
              </Btn>
              <p style={{textAlign:"center",marginTop:16,fontSize:12,color:"#888"}}>
                {t("defaultAdmin")}
              </p>
            </>
          )}
        </Card>
      </div>
    </div>
  );
};'''

if old_auth in src:
    src = src.replace(old_auth, new_auth, 1)
    print("✅ AuthPage replaced")
else:
    print("❌ AuthPage not found - checking snippet...")
    snippet = 'const [fullName, setFullName] = useState("");'
    print("Snippet present:", snippet in src)

# ── 3. Replace UsersPage to add Add Agri-Officer modal ─────────────
old_users_start = '// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\r\n// MANAGE USERS PAGE'
old_users_end   = '// \u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\r\n// TREATMENTS PAGE'

new_users_page = r"""// ══════════════════════════════════════════════════════════════════
// MANAGE USERS PAGE
// ══════════════════════════════════════════════════════════════════
const AddOfficerModal = ({ onClose, onAdded }) => {
  const [firstName, setFirstName] = useState("");
  const [lastName,  setLastName]  = useState("");
  const [nid,       setNid]       = useState("");
  const [phone,     setPhone]     = useState("");
  const [email,     setEmail]     = useState("");
  const [loc, setLoc]             = useState({ province:"",district:"",sector:"",cell:"",village:"" });
  const [locationData, setLocationData] = useState(null);
  const [loading, setLoading]     = useState(false);
  const [error, setError]         = useState("");

  useEffect(() => {
    fetch("http://localhost:5000/api/locations")
      .then(r=>r.json()).then(setLocationData).catch(()=>{});
  }, []);

  const submit = async () => {
    setError(""); setLoading(true);
    try {
      await api("/officer/users/add", { method:"POST", body:JSON.stringify({
        first_name:firstName, last_name:lastName, nid, phone_number:phone, email,
        role:"agri_officer",
        province:loc.province, district:loc.district, sector:loc.sector,
        cell:loc.cell, village:loc.village,
      })});
      onAdded();
      onClose();
    } catch(e) { setError(e.message); }
    finally { setLoading(false); }
  };

  return (
    <div style={{ position:"fixed", inset:0, background:"rgba(0,0,0,0.5)",
      display:"flex", alignItems:"center", justifyContent:"center", zIndex:1000 }}
      onClick={e=>{if(e.target===e.currentTarget)onClose();}}>
      <div style={{ background:"#fff", borderRadius:16, width:"100%", maxWidth:560,
        maxHeight:"90vh", overflowY:"auto", padding:28,
        boxShadow:"0 20px 60px rgba(0,0,0,0.3)" }}>
        <div style={{ display:"flex", justifyContent:"space-between", alignItems:"center", marginBottom:24 }}>
          <h2 style={{ fontFamily:"'Playfair Display',serif", fontSize:20, color:"#1a2e1a" }}>
            👨‍💼 {t("addOfficerTitle")}
          </h2>
          <button onClick={onClose} style={{ background:"none", border:"none", fontSize:20,
            cursor:"pointer", color:"#888", padding:"4px 8px" }}>✕</button>
        </div>
        <Alert msg={error} />
        <div style={{ display:"grid", gridTemplateColumns:"1fr 1fr", gap:"0 12px" }}>
          <Input label={t("firstName")} value={firstName} onChange={setFirstName} placeholder="Jean" required />
          <Input label={t("lastName")}  value={lastName}  onChange={setLastName}  placeholder="UWIMANA" required />
        </div>
        <Input label={t("nid")}         value={nid}   onChange={setNid}   placeholder="1 XXXX X XXXXXXX X XX" required />
        <Input label={t("phoneNumber")} value={phone} onChange={setPhone} placeholder="+250 7XX XXX XXX" required />
        <Input label={t("email")} type="email" value={email} onChange={setEmail} placeholder="officer@gmail.com" required />
        <RwandaLocationPicker value={loc} onChange={setLoc} locationData={locationData} />
        <div style={{ display:"flex", gap:10, marginTop:8 }}>
          <Btn onClick={submit} disabled={loading} style={{ flex:1, justifyContent:"center" }}>
            {loading ? <Spinner /> : t("addOfficerBtn")}
          </Btn>
          <Btn variant="outline" onClick={onClose}>{t("cancel")}</Btn>
        </div>
      </div>
    </div>
  );
};

const UsersPage = () => {
  const [users, setUsers]       = useState([]);
  const [loading, setLoading]   = useState(true);
  const [msg, setMsg]           = useState("");
  const [toggling, setToggling] = useState(null);
  const [showAdd, setShowAdd]   = useState(false);

  const load = () => {
    api("/officer/users").then(setUsers).finally(()=>setLoading(false));
  };
  useEffect(load, []);

  const toggleUser = async (id, currentActive) => {
    setToggling(id);
    try {
      await api(`/officer/users/${id}/toggle`, { method:"PUT" });
      setMsg(t("userUpdated"));
      setUsers(prev=>prev.map(u=>u.id===id?{...u,is_active:!currentActive}:u));
    } catch(e) { setMsg(e.message); }
    finally { setToggling(null); }
  };

  const deleteUser = async (id) => {
    if (!window.confirm(t("deleteConfirm"))) return;
    await api(`/officer/users/${id}`, { method:"DELETE" });
    setMsg(t("userDeleted")); load();
  };

  return (
    <div className="fade-in">
      {showAdd && <AddOfficerModal onClose={()=>setShowAdd(false)} onAdded={()=>{setMsg("Agri-Officer added!"); load();}} />}

      <div style={{ display:"flex", justifyContent:"space-between", alignItems:"flex-start", marginBottom:20 }}>
        <div>
          <h2 style={{ fontFamily:"'Playfair Display',serif", fontSize:26, marginBottom:6 }}>
            {t("manageUsersTitle")}
          </h2>
          <p style={{ color:"#666" }}>{t("manageUsersSub")}</p>
        </div>
        <Btn onClick={()=>setShowAdd(true)} style={{ flexShrink:0 }}>
          {t("addOfficer")}
        </Btn>
      </div>

      <Alert msg={msg} type="success" />

      <Card style={{ padding:0, overflow:"hidden" }}>
        <table style={{ width:"100%", borderCollapse:"collapse" }}>
          <thead>
            <tr style={{ background:"#f0f4f8" }}>
              {[t("name"), t("emailCol"), t("roleCol"), t("locationCol"), t("predictions"),
                t("joined"), t("status"), t("actions")].map(h=>(
                <th key={h} style={{ padding:"14px 16px", textAlign:"left",
                  fontSize:12, fontWeight:700, color:"#1e3a8a",
                  textTransform:"uppercase", letterSpacing:0.5 }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={8} style={{ padding:40, textAlign:"center" }}><Spinner /></td></tr>
            ) : users.map(u=>(
              <tr key={u.id} style={{ borderTop:"1px solid #f0f4f8",
                opacity:toggling===u.id?0.6:1, transition:"opacity 0.2s" }}>
                <td style={{ padding:"14px 16px", fontWeight:600, fontSize:14 }}>
                  {u.first_name} {u.last_name}
                </td>
                <td style={{ padding:"14px 16px", fontSize:13, color:"#666" }}>{u.email}</td>
                <td style={{ padding:"14px 16px" }}>
                  <span style={{ background:u.role==="farmer"?"#dbeafe":"#fff3e0",
                    color:u.role==="farmer"?"#1d4ed8":"#e67e22",
                    padding:"3px 10px", borderRadius:10, fontSize:12, fontWeight:600 }}>
                    {u.role==="farmer"?`🌾 ${t("farmer")}`:`👨‍💼 ${t("agriOfficer")}`}
                  </span>
                </td>
                <td style={{ padding:"14px 16px", fontSize:12, color:"#555" }}>
                  {u.district ? `${u.district}, ${u.province}` : "—"}
                </td>
                <td style={{ padding:"14px 16px", fontSize:14, fontWeight:600, color:"#1d4ed8" }}>
                  {u.total_predictions}
                </td>
                <td style={{ padding:"14px 16px", fontSize:13, color:"#888" }}>{u.created_at}</td>
                <td style={{ padding:"14px 16px" }}>
                  <ToggleSwitch checked={!!u.is_active} onChange={()=>toggleUser(u.id,u.is_active)} label={true} />
                </td>
                <td style={{ padding:"14px 16px" }}>
                  <Btn small variant="danger" onClick={()=>deleteUser(u.id)}>{t("deleteBtn")}</Btn>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
};

"""

# Find range between MANAGE USERS PAGE and TREATMENTS PAGE
idx_start = src.find(old_users_start)
idx_end   = src.find(old_users_end)

if idx_start != -1 and idx_end != -1:
    src = src[:idx_start] + new_users_page + src[idx_end:]
    print("✅ UsersPage replaced")
else:
    print(f"❌ UsersPage markers not found: start={'found' if idx_start!=-1 else 'MISSING'}, end={'found' if idx_end!=-1 else 'MISSING'}")

with open('App.jsx', 'w', encoding='utf-8') as f:
    f.write(src)

print("✅ App.jsx written successfully")
