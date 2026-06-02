import sys

def patch_backend():
    with open('backend_app.py', 'r', encoding='utf-8') as f:
        src = f.read()
    
    # 1. Update DB init
    if 'otp_code VARCHAR(10)' not in src:
        # Patch CREATE TABLE
        src = src.replace("village      VARCHAR(100),", "village      VARCHAR(100),\n                otp_code     VARCHAR(10),\n                otp_expiry   DATETIME,")
        
        # Patch safe DB alterations
        alt_insertion = """
        # Add location columns to existing users table (safe migration)
        for col in ['province', 'district', 'sector', 'cell', 'village', 'otp_code', 'otp_expiry']:
            col_type = 'DATETIME' if col == 'otp_expiry' else 'VARCHAR(100)' if col != 'otp_code' else 'VARCHAR(10)'
            try:
                cursor.execute(f'ALTER TABLE users ADD COLUMN {col} {col_type}')
                conn.commit()
            except Error:
                pass  # Column already exists
"""
        src = src.replace("""
        # Add location columns to existing users table (safe migration)
        for col in ['province', 'district', 'sector', 'cell', 'village']:
            try:
                cursor.execute(f'ALTER TABLE users ADD COLUMN {col} VARCHAR(100)')
                conn.commit()
            except Error:
                pass  # Column already exists
""", alt_insertion)

    # 2. Add Endpoints
    if '@app.route("/api/auth/forgot-password"' not in src:
        target = "# ─── Middlewares & Utilities ──────────────────────────────────"
        endpoints = """
@app.route("/api/auth/forgot-password", methods=["POST"])
def forgot_password():
    data = request.json
    email = data.get("email", "").strip()
    
    if not email:
        return jsonify({"error": "Email is required"}), 400
        
    conn, cursor = get_db_connection()
    if not conn: return jsonify({"error": "Database error"}), 500
    
    try:
        cursor.execute("SELECT first_name FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        
        if not user:
            return jsonify({"message": "If the email is registered, an OTP has been sent."}), 200
            
        import random, string
        otp = ''.join(random.choices(string.digits, k=6))
        
        cursor.execute(
            "UPDATE users SET otp_code = %s, otp_expiry = DATE_ADD(NOW(), INTERVAL 15 MINUTE) WHERE email = %s", 
            (otp, email)
        )
        conn.commit()
        
        body = f"Hello {user['first_name']},\\n\\nYour password reset OTP is: {otp}\\nThis OTP will expire in 15 minutes."
        send_email(email, "TomatoGuard - Password Reset", body)
        
        return jsonify({"message": "If the email is registered, an OTP has been sent."}), 200
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route("/api/auth/reset-password", methods=["POST"])
def reset_password():
    data = request.json
    email = data.get("email", "").strip()
    otp = data.get("otp", "").strip()
    new_password = data.get("new_password", "").strip()
    
    if not all([email, otp, new_password]):
        return jsonify({"error": "Missing info"}), 400
        
    conn, cursor = get_db_connection()
    if not conn: return jsonify({"error": "Database error"}), 500
    
    try:
        cursor.execute("SELECT id FROM users WHERE email = %s AND otp_code = %s AND otp_expiry > NOW()", (email, otp))
        user = cursor.fetchone()
        
        if not user:
            return jsonify({"error": "Invalid or expired OTP"}), 400
            
        hashed_pw = hashlib.sha256(new_password.encode()).hexdigest()
        cursor.execute(
            "UPDATE users SET password = %s, otp_code = NULL, otp_expiry = NULL WHERE id = %s", 
            (hashed_pw, user['id'])
        )
        conn.commit()
        return jsonify({"message": "Password reset successful"}), 200
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

"""
        src = src.replace(target, endpoints + target)
        
    with open('backend_app.py', 'w', encoding='utf-8') as f:
        f.write(src)
    print("Backend patched")


def patch_frontend():
    app_path = 'frontends/src/App.jsx'
    with open(app_path, 'r', encoding='utf-8', newline='') as f:
        src = f.read()
        
    # Translations
    if 'otpSentAlert' not in src:
        src = src.replace('forgotPassword: "Forgot Password?",', 'forgotPassword: "Forgot Password?", enterOtp: "Enter OTP", sendOtp: "Send OTP", resetPasswordBtn: "Reset Password", newPassword: "New Password", optPrompt: "Enter OTP sent to your email", otpSentAlert: "OTP has been sent to your email.", resetSuccessAlert: "Password successfully reset!",')
        src = src.replace('forgotPassword: "Wibagiwe ijambo ryibanga?",', 'forgotPassword: "Wibagiwe ijambo ryibanga?", enterOtp: "Injiza OTP", sendOtp: "Ohereza OTP", resetPasswordBtn: "Hindura ijambo ryibanga", newPassword: "Ijambo ryibanga rishya", optPrompt: "Injiza OTP yoherejwe kuri email yawe", otpSentAlert: "OTP yoherejwe kuri email yawe.", resetSuccessAlert: "Ijambo ryibanga ryahinduwe neza!",')

    # Modal component
    if 'OtpResetModal' not in src:
        modal_comp = """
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
      await api("/auth/forgot-password", { method:"POST", body:JSON.stringify({email}) });
      setStep(2);
      setMsg(t("otpSentAlert"));
    } catch(e) { setError(e.message); }
    finally { setLoading(false); }
  };

  const resetPassword = async () => {
    setError(""); setMsg(""); setLoading(true);
    try {
      await api("/auth/reset-password", { method:"POST", body:JSON.stringify({email, otp, new_password: newPassword}) });
      alert(t("resetSuccessAlert"));
      onClose();
    } catch(e) { setError(e.message); }
    finally { setLoading(false); }
  };

  return (
    <div style={{ position:"fixed", inset:0, background:"rgba(0,0,0,0.5)",
      display:"flex", alignItems:"center", justifyContent:"center", zIndex:1000 }}
      onClick={e=>{if(e.target===e.currentTarget)onClose();}}>
      <div style={{ background:"#fff", borderRadius:16, width:"100%", maxWidth:400,
        padding:28, boxShadow:"0 20px 60px rgba(0,0,0,0.3)" }}>
        <div style={{ display:"flex", justifyContent:"space-between", alignItems:"center", marginBottom:20 }}>
          <h2 style={{ fontFamily:"'Playfair Display',serif", fontSize:20, color:"#1a2e1a" }}>
            🔒 {t("forgotPassword")}
          </h2>
          <button onClick={onClose} style={{ background:"none", border:"none",
            fontSize:22, cursor:"pointer", color:"#888" }}>✕</button>
        </div>
        <Alert msg={error} />
        {msg && <Alert msg={msg} type="success" />}

        {step === 1 ? (
          <>
            <Input label={t("email")} type="email" value={email} onChange={setEmail} placeholder="you@example.com" required />
            <Btn onClick={sendOtp} disabled={loading||!email} style={{width:"100%",justifyContent:"center",marginTop:10}}>
              {loading ? <Spinner /> : t("sendOtp")}
            </Btn>
          </>
        ) : (
          <>
            <p style={{fontSize:13, color:"#666", marginBottom:14}}>{t("optPrompt")}</p>
            <Input label={t("enterOtp")} value={otp} onChange={setOtp} placeholder="123456" required />
            <Input label={t("newPassword")} type="password" value={newPassword} onChange={setNewPassword} placeholder="••••••••" required />
            <Btn onClick={resetPassword} disabled={loading||!otp||!newPassword} style={{width:"100%",justifyContent:"center",marginTop:10}}>
              {loading ? <Spinner /> : t("resetPasswordBtn")}
            </Btn>
          </>
        )}
      </div>
    </div>
  );
};
"""
        src = src.replace("const SignupForm = ", modal_comp + "\nconst SignupForm = ")

    # AuthPage State variable for modal
    if 'resetModalOpen' not in src:
        src = src.replace('const [error, setError]       = useState("");', 'const [error, setError]       = useState("");\n  const [resetModalOpen, setResetModalOpen] = useState(false);')
        
    # Inject Model in return
    if '<OtpResetModal' not in src:
        src = src.replace('<div className="fade-in"', '{resetModalOpen && <OtpResetModal onClose={()=>setResetModalOpen(false)} />}\n      <div className="fade-in"')
        
    # Hook up the Forgot Password button
    src = src.replace(
        'onClick={() => alert("Password reset functionality to be implemented.")}', 
        'onClick={() => setResetModalOpen(true)}'
    )
    
    with open(app_path, 'w', encoding='utf-8', newline='') as f:
        f.write(src)
    print("Frontend patched")

patch_backend()
patch_frontend()
