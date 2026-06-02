with open('frontends/src/App.jsx', 'r', encoding='utf-8') as f:
    text = f.read()

bad_str = '{resetModalOpen && <OtpResetModal onClose={()=>setResetModalOpen(false)} />}\n      <div className="fade-in"'
bad_str_crlf = '{resetModalOpen && <OtpResetModal onClose={()=>setResetModalOpen(false)} />}\r\n      <div className="fade-in"'

good_str = '<div className="fade-in"'

# Let's count them
count = text.count(bad_str) + text.count(bad_str_crlf)
print('Found occurrences of injected code:', count)

# Just remove ALL of them
text = text.replace(bad_str, good_str)
text = text.replace(bad_str_crlf, good_str)

# Add it back ONLY to AuthPage, below the mappings
auth_target = '    <div style={{ minHeight:"100vh", display:"flex", alignItems:"center",\n      justifyContent:"center", background:"linear-gradient(135deg,#0a192f 0%,#1d4ed8 50%,#1e3a8a 100%)",\n      padding:20, position:"relative", overflow:"hidden" }}>\n\n      <div style={{ position:"absolute", top:20, right:20 }}><LangSwitcher /></div>\n\n      {["10%,20%","80%,60%","50%,90%"].map((pos,i)=>(\n        <div key={i} style={{ position:"absolute",\n          left:pos.split(",")[0], top:pos.split(",")[1],\n          width:[300,200,250][i], height:[300,200,250][i],\n          borderRadius:"50%", border:"1px solid rgba(255,255,255,0.05)",\n          pointerEvents:"none" }} />\n      ))}\n\n      <div className="fade-in" style={{ width:"100%", maxWidth:mode==="signup"?580:440 }}>'

auth_target_crlf = auth_target.replace('\n', '\r\n')
replacement = '{resetModalOpen && <OtpResetModal onClose={()=>setResetModalOpen(false)} />}\n      <div className="fade-in" style={{ width:"100%", maxWidth:mode==="signup"?580:440 }}>'

# Try injecting explicitly into AuthPage
if auth_target in text:
    text = text.replace(
        '<div className="fade-in" style={{ width:"100%", maxWidth:mode==="signup"?580:440 }}>',
        replacement
    )
    print("Injected into LF")
elif auth_target_crlf in text:
    text = text.replace(
        '<div className="fade-in" style={{ width:"100%", maxWidth:mode==="signup"?580:440 }}>',
        replacement.replace('\n', '\r\n')
    )
    print("Injected into CRLF")
else:
    print('COULD NOT FIND AUTHPAGE TARGET!')
    
with open('frontends/src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(text)

print('Fixed JSX')
