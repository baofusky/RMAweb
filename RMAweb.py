import streamlit as st

# ページ設定
st.set_page_config(page_title="RMA Submission Form", layout="wide")

st.title("📋 RMA Submission Form")
st.write("各項目に入力してください。最下部にコピー用のテキストが生成されます。")

# 2カラムレイアウトで入力フォームを配置
col1, col2 = st.columns(2)

with col1:
    st.subheader("💡 1. Issue & Basic Info")
    subject = st.text_input("Subject", "")
    issue = st.text_area("[Issue]", height=100)
    defective_parts = st.text_input("[Defective parts]", "")
    hw_failure_days = st.text_input("[H/W Failure Days]", "")
    
    st.subheader("🚚 2. Shipping Info")
    contact_name = st.text_input("CONTACT NAME", "")
    phone_number = st.text_input("PHONE NUMBER", "")
    email_address = st.text_input("EMAIL ADDRESS", "")
    company_name = st.text_input("COMPANY NAME", "")
    ship_to_address = st.text_area("SHIP TO ADDRESS", height=100)

with col2:
    st.subheader("🔍 3. Asset Status (<Original Status>)")
    st.markdown("**Defective customer’s unit**")
    orig_def_sn = st.text_input("S/N (Original Defective)", key="orig_def_sn")
    orig_def_prod = st.text_input("Product (Original Defective)", key="orig_def_prod")
    orig_def_user = st.text_input("End User Name (Original Defective)", key="orig_def_user")
    orig_def_site = st.text_input("Site ID (Original Defective)", key="orig_def_site")
    orig_def_ent = st.text_input("Entitlement End Date (Original Defective)", key="orig_def_ent")
    
    st.markdown("**Replacement unit**")
    orig_rep_sn = st.text_input("S/N (Original Replacement)", key="orig_rep_sn")
    orig_rep_prod = st.text_input("Product (Original Replacement)", key="orig_rep_prod")
    orig_rep_user = st.text_input("End User Name (Original Replacement)", key="orig_rep_user")
    orig_rep_site = st.text_input("Site ID (Original Replacement)", key="orig_rep_site")
    orig_rep_ent = st.text_input("Entitlement End Date (Original Replacement)", key="orig_rep_ent")

st.divider()

col3, col4 = st.columns(2)

with col3:
    st.subheader("🎯 4. Expected Current Status")
    st.markdown("**Defective customer’s unit (RMA unit)**")
    exp_def_sn = st.text_input("S/N (Expected Defective)", value=orig_def_sn)
    exp_def_prod = st.text_input("Product (Expected Defective)", value=orig_def_prod)
    exp_def_user = st.text_input("End User Name (Expected Defective)", value=orig_rep_user)
    exp_def_site = st.text_input("Site ID (Expected Defective)", value=orig_rep_site)
    exp_def_ent = st.text_input("Entitlement End Date (Expected Defective)", "N/A")
    
    st.markdown("**Replacement unit (Installed unit)**")
    exp_rep_sn = st.text_input("S/N (Expected Replacement)", value=orig_rep_sn)
    exp_rep_prod = st.text_input("Product (Expected Replacement)", value=orig_rep_prod)
    exp_rep_user = st.text_input("End User Name (Expected Replacement)", value=orig_def_user)
    exp_rep_site = st.text_input("Site ID (Expected Replacement)", value=orig_def_site)
    exp_rep_ent = st.text_input("Entitlement End Date (Expected Replacement)", "2027-01-16")

with col4:
    st.subheader("🇯🇵 5. 日本語詳細入力")
    jp_part1 = st.text_area("１．故障と判断されたパーツ", height=80)
    jp_part2 = st.text_area("２．実施した切り分け作業の結果", height=100)
    jp_part3 = st.text_area("３．解析用データの説明", height=80)

# テンプレート文字列の組み立て
formatted_text = f"""Subject: {subject} 

 [RMA] 

Description: * [Issue]
{issue}


 [Defective parts]
{defective_parts}



 [H/W Failure Days]
{hw_failure_days}



[Shipping Info]

CONTACT NAME: {contact_name}

PHONE NUMBER: {phone_number}

EMAIL ADDRESS: {email_address}

COMPANY NAME: {company_name}

SHIP TO ADDRESS: 
{ship_to_address}



 

 <Original Status>

 Defective customer’s unit S/N: {orig_def_sn}

 Product: {orig_def_prod}

 End User Information:
 Name- {orig_def_user} 
 Site ID- {orig_def_site}

 Entitlement End Date: {orig_def_ent}

 Replacement unit

 S/N: {orig_rep_sn}
 Product: {orig_rep_prod}
 End User Information:
 Name- {orig_rep_user} siteid- {orig_rep_site}
 
 Entitlement End Date: {orig_rep_ent}


 <Expected Current Status>

 Defective customer’s unit (RMA unit)

 S/N: {exp_def_sn}

 Product: {exp_def_prod}

 End User Information:
 Name {exp_def_user} 
 Site ID {exp_def_site}

 Entitlement End Date: {exp_def_ent}


 Replacement unit (Installed unit)

 S/N: {exp_rep_sn}

 Product: {exp_rep_prod}

 End User Information:
 Name {exp_rep_user}
 Site ID {exp_rep_site}

 Entitlement End Date: {exp_rep_ent}


１．故障と判断されたパーツ
{jp_part1}



２．実施した切り分け作業の結果
{jp_part2}



３．解析用データの説明 
{jp_part3}"""

st.divider()

# 出力セクション
st.header("📋 生成されたテキスト (Generated Output)")
st.write("以下のテキストボックス右上のコピーアイコン、または「Copy to Clipboard」ボタンを押してコピーしてください。")

# 標準のst.code（右上にコピーボタンが自動で出ます）
st.code(formatted_text, language="text")
