"""patch_app3.py – inject RwandaLocationPicker + SignupForm definitions before AuthPage."""

with open('App.jsx', 'rb') as f:
    src = f.read()

if b'const SignupForm' in src:
    print('Already patched, skipping.')
else:
    target = b'const AuthPage = ({ onLogin })'
    idx = src.find(target)
    if idx == -1:
        print('ERROR: AuthPage not found'); exit(1)

    inject = (
        b'const selSt = {\r\n'
        b'  width:"100%", padding:"10px 12px", border:"1.5px solid #cbd5e1",\r\n'
        b'  borderRadius:10, fontSize:13, background:"#f8fafc", outline:"none",\r\n'
        b'  fontFamily:"\'DM Sans\',sans-serif", color:"#1a2e1a",\r\n'
        b'};\r\n'
        b'const RwandaLocationPicker = ({ value, onChange, locationData }) => {\r\n'
        b'  const { province="", district="", sector="", cell="", village="" } = value;\r\n'
        b'  const loc=locationData||{};\r\n'
        b'  const provinces=loc.provinces||[];\r\n'
        b'  const districts=province?(loc.districts?.[province]||[]):[];\r\n'
        b'  const huye=loc.hierarchy?.["Huye"]||{};\r\n'
        b'  const sectors=district==="Huye"?Object.keys(huye):[];\r\n'
        b'  const cells=(district==="Huye"&&sector&&huye[sector])?Object.keys(huye[sector]):[];\r\n'
        b'  const villages=(district==="Huye"&&sector&&cell&&huye[sector]?.[cell])?huye[sector][cell]:[];\r\n'
        b'  const set=(field,val)=>{\r\n'
        b'    const next={province,district,sector,cell,village,[field]:val};\r\n'
        b'    if(field==="province"){next.district="";next.sector="";next.cell="";next.village="";}\r\n'
        b'    if(field==="district"){next.sector="";next.cell="";next.village="";}\r\n'
        b'    if(field==="sector"){next.cell="";next.village="";}\r\n'
        b'    if(field==="cell"){next.village="";}\r\n'
        b'    onChange(next);\r\n'
        b'  };\r\n'
        b'  const lbl=(k)=>(<label style={{display:"block",marginBottom:5,fontSize:12,fontWeight:700,color:"#1e3a8a",textTransform:"uppercase"}}>{t(k)} *</label>);\r\n'
        b'  return(\r\n'
        b'    <div style={{marginBottom:14,padding:"12px 14px",background:"linear-gradient(135deg,#eff6ff,#dbeafe)",borderRadius:10,borderLeft:"4px solid #3b82f6",marginTop:4}}>\r\n'
        b'      <div style={{fontSize:12,fontWeight:700,color:"#1d4ed8",marginBottom:10}}>\xf0\x9f\x93\x8d {t("locationInfo")}</div>\r\n'
        b'      <div style={{display:"grid",gridTemplateColumns:"1fr 1fr",gap:"10px 14px"}}>\r\n'
        b'        <div>{lbl("province")}<select value={province} onChange={e=>set("province",e.target.value)} style={selSt}><option value="">{t("selectProvince")}</option>{provinces.map(p=><option key={p} value={p}>{p}</option>)}</select></div>\r\n'
        b'        <div>{lbl("district")}<select value={district} onChange={e=>set("district",e.target.value)} style={{...selSt,opacity:!province?0.5:1}} disabled={!province}><option value="">{t("selectDistrict")}</option>{districts.map(d=><option key={d} value={d}>{d}</option>)}</select></div>\r\n'
        b'        <div>{lbl("sector")}<select value={sector} onChange={e=>set("sector",e.target.value)} style={{...selSt,opacity:!district?0.5:1}} disabled={!district}><option value="">{sectors.length===0&&district?`(N/A for ${district})`:t("selectSector")}</option>{sectors.map(s=><option key={s} value={s}>{s}</option>)}</select></div>\r\n'
        b'        <div>{lbl("cell")}<select value={cell} onChange={e=>set("cell",e.target.value)} style={{...selSt,opacity:!sector?0.5:1}} disabled={!sector}><option value="">{t("selectCell")}</option>{cells.map(c=><option key={c} value={c}>{c}</option>)}</select></div>\r\n'
        b'        <div style={{gridColumn:"1 / -1"}}>{lbl("village")}<select value={village} onChange={e=>set("village",e.target.value)} style={{...selSt,opacity:!cell?0.5:1}} disabled={!cell}><option value="">{t("selectVillage")}</option>{villages.map(v=><option key={v} value={v}>{v}</option>)}</select></div>\r\n'
        b'      </div>\r\n'
        b'    </div>\r\n'
        b'  );\r\n'
        b'};\r\n'
        b'\r\n'
        b'const SignupForm = ({ onError, setLoading, loading }) => {\r\n'
        b'  const [firstName,setFirstName]=useState("");\r\n'
        b'  const [lastName,setLastName]=useState("");\r\n'
        b'  const [nid,setNid]=useState("");\r\n'
        b'  const [phone,setPhone]=useState("");\r\n'
        b'  const [email,setEmail]=useState("");\r\n'
        b'  const [loc,setLoc]=useState({province:"",district:"",sector:"",cell:"",village:""});\r\n'
        b'  const [locationData,setLocationData]=useState(null);\r\n'
        b'  useEffect(()=>{ fetch("http://localhost:5000/api/locations").then(r=>r.json()).then(setLocationData).catch(()=>{}); },[]);\r\n'
        b'  const submit=async()=>{\r\n'
        b'    onError(""); setLoading(true);\r\n'
        b'    try {\r\n'
        b'      await api("/auth/signup",{method:"POST",body:JSON.stringify({first_name:firstName,last_name:lastName,nid,phone_number:phone,email,province:loc.province,district:loc.district,sector:loc.sector,cell:loc.cell,village:loc.village})});\r\n'
        b'      alert("\xe2\x9c\x85 Account created! Check your email for the password.");\r\n'
        b'    } catch(e){onError(e.message);} finally{setLoading(false);}\r\n'
        b'  };\r\n'
        b'  return(\r\n'
        b'    <>\r\n'
        b'      <div style={{display:"grid",gridTemplateColumns:"1fr 1fr",gap:"0 12px"}}>\r\n'
        b'        <Input label={t("firstName")} value={firstName} onChange={setFirstName} placeholder="Rebecca" required />\r\n'
        b'        <Input label={t("lastName")}  value={lastName}  onChange={setLastName}  placeholder="HIMBAZWA" required />\r\n'
        b'      </div>\r\n'
        b'      <Input label={t("nid")} value={nid} onChange={setNid} placeholder="1 XXXX X XXXXXXX X XX" required />\r\n'
        b'      <Input label={t("phoneNumber")} value={phone} onChange={setPhone} placeholder="+250 7XX XXX XXX" required />\r\n'
        b'      <Input label={t("email")} type="email" value={email} onChange={setEmail} placeholder="you@gmail.com" required />\r\n'
        b'      <RwandaLocationPicker value={loc} onChange={setLoc} locationData={locationData} />\r\n'
        b'      <p style={{fontSize:11,color:"#888",margin:"4px 0 14px",textAlign:"center"}}>\xf0\x9f\x92\xa1 {t("signupNote")}</p>\r\n'
        b'      <Btn onClick={submit} disabled={loading} style={{width:"100%",justifyContent:"center"}}>{loading?<Spinner />:t("createAccount")}</Btn>\r\n'
        b'    </>\r\n'
        b'  );\r\n'
        b'};\r\n'
        b'\r\n'
    )

    src = src[:idx] + inject + src[idx:]
    with open('App.jsx', 'wb') as f:
        f.write(src)
    print('Done! Size:', len(src))

# Final verification
with open('App.jsx', 'rb') as f:
    v = f.read()

checks = [
    b'const RwandaLocationPicker',
    b'const SignupForm',
    b'const AddOfficerModal',
    b'const UsersPage',
    b'const AuthPage',
]
print('\n=== Final Check ===')
for c in checks:
    print(f'  {c.decode()}: {"OK" if c in v else "MISSING"}')
print(f'  Total lines: {v.count(b"\\n")}')
