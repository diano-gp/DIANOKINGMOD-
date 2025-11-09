import os, sys, time, json, requests
from colorama import Fore, init, Style
init()  # colorama start

# 💎 Script by DIANOKING 😎
##########################################################################################################################################
##########################################################################################################################################

def pt(text, hex_color):
    """Print colored text using HEX color codes."""
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    ansi_code = f"\033[38;2;{r};{g};{b}m{text}\033[0m"
    print(ansi_code)

def cs():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    """Display the clean DIANOKING banner."""
    cs()
    pt("══════════════════════════════════════════════", "#ff00ff")
    pt("       💎  D I A N O K I N G   😎  💎", "#00ffff")
    pt("══════════════════════════════════════════════", "#ff00ff")
    print()

##########################################################################################################################################
##########################################################################################################################################
# Keys / APIs (kept same as original)
CPM1_FB_KEY = "AIzaSyBW1ZbMiUeDZHYUO2bY8Bfnf5rRgrQGPTM"
CPM1_INFO_API = "https://us-central1-cp-multiplayer.cloudfunctions.net/GetPlayerRecords2"
CPM1_RANK_API = "https://us-central1-cp-multiplayer.cloudfunctions.net/SetUserRating4"

CPM2_FB_KEY = "AIzaSyCQDz9rgjgmvmFkvVfmvr2-7fT4tfrzRRQ"
CPM2_INFO_API = "https://us-central1-cpm-2-7cea1.cloudfunctions.net/GetPlayerRecords2"
CPM2_RANK_API = "https://us-central1-cpm-2-7cea1.cloudfunctions.net/SetUserRating17"
##########################################################################################################################################
##########################################################################################################################################

##########################################################################################################################################
# Generic helpers
def firebase_sign_in(email, password, api_key):
    """Sign in with email/password — return idToken or None."""
    url = f"https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyPassword?key={api_key}"
    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }
    try:
        res = requests.post(url, json=payload)
        data = res.json()
        if res.status_code == 200 and "idToken" in data:
            return data["idToken"]
        return None, data
    except requests.exceptions.RequestException as e:
        return None, {"error": str(e)}

def firebase_update_account(id_token, api_key, update_fields):
    """Update account (email or password) using idToken. update_fields = dict e.g. {'email': newemail}."""
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:update?key={api_key}"
    payload = {"idToken": id_token, **update_fields, "returnSecureToken": True}
    try:
        res = requests.post(url, json=payload)
        return res.status_code, res.json()
    except requests.exceptions.RequestException as e:
        return None, {"error": str(e)}

def firebase_delete_account(id_token, api_key):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:delete?key={api_key}"
    try:
        res = requests.post(url, json={"idToken": id_token})
        return res.status_code, res.json()
    except requests.exceptions.RequestException as e:
        return None, {"error": str(e)}

##########################################################################################################################################
##########################################################################################################################################
# CPM1 - functions (register, login, account info, services)
def cpmOneReg():
    cs()
    banner()
    pt("/ CPM 1 - Register New Account", "#03fc1c")
    oneEmail = input("|- Email: ")
    onePassword = input("|- Password: ")
    api = f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={CPM1_FB_KEY}"
    payload = {'email': oneEmail, 'password': onePassword, 'returnSecureToken': True}
    try:
        response = requests.post(api, json=payload)
        response_data = response.json()
        if response.status_code == 200 and "idToken" in response_data:
            pt("✅ Account Created", "#00ff00")
            time.sleep(1)
            cpmOne()
            return response_data.get('idToken', None)
        else:
            pt(f"❌ Account Not created: {response_data.get('error', {}).get('message', str(response_data))}", "#ff0000")
            time.sleep(1)
            cpmOne()
            return None
    except requests.exceptions.RequestException as e:
        pt(f"⚠️ Request error: {e}", "#ff0000")
        time.sleep(1)
        cpmOne()
        return None

def cpmOneLogin():
    cs()
    banner()
    pt("/ CPM 1 - Login Account", "#03fc1c")
    pt("|- Please first Logout Account via game!", "#ff0000")
    oneEmail = input("|- Email: ")
    onePassword = input("|- Password: ")

    url = f"https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyPassword?key={CPM1_FB_KEY}"
    payload = {
        'email': oneEmail,
        'password': onePassword,
        'returnSecureToken': True
    }

    try:
        response = requests.post(url, json=payload)
        data = response.json()

        if response.status_code == 200 and "idToken" in data:
            oneToken = data["idToken"]
            pt("✅ Login Successful.", "#00ff00")
            time.sleep(1)
            cpmOneServices(oneEmail, onePassword, oneToken)
            return oneToken
        else:
            pt(f"❌ Error: {data.get('error', {}).get('message', 'Unknown error')}", "#ff0000")
            time.sleep(1)
            cpmOne()
            return None

    except requests.exceptions.RequestException as e:
        pt(f"⚠️ Request error: {e}", "#ff0000")
        time.sleep(1)
        cpmOne()
        return None

def cpmOneAccountInfo(oneToken):
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "authorization": f"Bearer {oneToken}",
    }
    xx = {"data": "null"}
    try:
        a = requests.post(CPM1_INFO_API, headers=headers, json=xx)
        if a.status_code == 200:
            data = a.json()
            result_data = json.loads(data.get("result", "{}"))
            name = result_data.get("Name", "Unknown")
            localID = result_data.get("localID", "Unknown")
            money = result_data.get("money", 0)
            coin = result_data.get("coin", 0)
            return name, localID, money, coin
    except requests.exceptions.RequestException:
        pass
    return "Unknown", "Unknown", 0, 0

def cpmOneGetKingRank(oneToken):
    cs()
    banner()
    pt("/ Applying King Rank...", "#00ffff")
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "authorization": f"Bearer {oneToken}",
    }
    ratingData = {
        "data": "{\"RatingData\" : {\"t_distance\" : 2000000000,\"time\" : 2000000000,\"speed_banner\" : 2000000000}}"
    }
    try:
        a = requests.post(CPM1_RANK_API, headers=headers, json=ratingData)
        if a.status_code == 200:
            pt("👑 King Rank Applied Successfully!", "#00ff00")
        else:
            pt(f"❌ Error: {a.text}", "#ff0000")
        time.sleep(2)
    except requests.exceptions.RequestException as e:
        pt(f"⚠️ Request error: {e}", "#ff0000")
        time.sleep(2)

def cpmOneChangeEmail(oneToken, onePassword):
    cs()
    banner()
    pt("/ CPM 1 - Change Email", "#03fc1c")
    oneOldEmail = input("|- Current Email: ")
    oneNewEmail = input("|- New Email: ")
    if not oneOldEmail or not onePassword or not oneNewEmail:
        pt("❌ Fill all fields!", "#ff0000")
        time.sleep(1)
        return
    # Re-authenticate to get fresh idToken
    auth_token = firebase_sign_in(oneOldEmail, onePassword, CPM1_FB_KEY)
    # firebase_sign_in returns (idToken) or (None, data)
    if isinstance(auth_token, tuple):
        idt, info = auth_token
    else:
        idt = auth_token
        info = None
    if not idt:
        pt("❌ Auth failed. Make sure email/password correct.", "#ff0000")
        time.sleep(1)
        return
    status, update_data = firebase_update_account(idt, CPM1_FB_KEY, {"email": oneNewEmail})
    if status == 200 and "email" in update_data:
        pt(f"✅ Email changed successfully! New Email: {update_data['email']}", "#00ff00")
        time.sleep(1)
    else:
        msg = update_data.get('error', {}).get('message', str(update_data))
        pt(f"❌ Error changing email: {msg}", "#ff0000")
        time.sleep(1)

def cpmOneChangePassword(oneToken):
    cs()
    banner()
    pt("/ CPM 1 - Change Password", "#03fc1c")
    oneOldPassword = input("|- Current Password: ")
    oneNewPassword = input("|- New Password: ")
    if not oneOldPassword or not oneNewPassword:
        pt("❌ Fill all fields!", "#ff0000")
        time.sleep(1)
        return
    # Need to re-authenticate to get idToken (use placeholder email? better ask user email — but we have token param)
    # We'll try to use provided oneToken if valid
    status, update_data = firebase_update_account(oneToken, CPM1_FB_KEY, {"password": oneNewPassword})
    if status == 200 and "passwordHash" in update_data:
        pt("✅ Password changed successfully!", "#00ff00")
        time.sleep(1)
    else:
        msg = update_data.get('error', {}).get('message', str(update_data))
        pt(f"❌ Error changing password: {msg}", "#ff0000")
        time.sleep(1)

def cpmOneDeleteAccount(oneToken):
    cs()
    banner()
    pt("/ CPM 1 - Delete Account", "#ff0000")
    confirm = input("|- Are you sure you want to DELETE this account? (yes/no): ").lower()
    if confirm != "yes":
        pt("Account deletion cancelled!", "#fff700")
        time.sleep(1)
        return
    status, delete_data = firebase_delete_account(oneToken, CPM1_FB_KEY)
    if status == 200:
        pt("✅ Account deleted successfully!", "#00ff00")
        time.sleep(1)
        cs()
        cpmOne()
    else:
        msg = delete_data.get('error', {}).get('message', str(delete_data))
        pt(f"❌ Error deleting account: {msg}", "#ff0000")
        time.sleep(1)

def cpmOne():
    cs()
    banner()
    pt("/ CPM 1 - Choice", "#03fc1c")
    pt("|- 1 - Login", "#fcfc03")
    pt("|- 2 - Register", "#fcfc03")
    pt("|- 0 - Back to Main", "#fc0320")
    c1c = input("\\- Enter choice: ")
    if c1c.lower() == "0":
        cs()
        choice()
    elif c1c.lower() == "1":
        cs()
        cpmOneLogin()
    elif c1c.lower() == "2":
        cs()
        cpmOneReg()
    else:
        pt("Invalid choice", "#ff0000")
        time.sleep(0.5)
        cs()
        cpmOne()

def cpmOneServices(oneEmail, onePassword, oneToken):
    # Use token to fetch info
    while True:
        name, localID, money, coin = cpmOneAccountInfo(oneToken)
        cs()
        banner()
        pt("__________________________________________", "#a200ff")
        pt("\\      CPM 1 - by DIANOKING 😎     /", "#a200ff")
        pt(" ----------------------------------------", "#a200ff")
        pt("/ Account Info", "#fff700")
        pt(f"\\_Email     | {oneEmail}", "#00ff00")
        pt(f"\\_Password  | {onePassword}", "#00ff00")
        pt(f"\\_Name      | {name}", "#00ff00")
        pt(f"\\_LocalID   | {localID}", "#00ff00")
        pt(f"\\_Money     | {money}", "#00ff00")
        pt(f"\\_Coin      | {coin}", "#00ff00")
        pt("/--------------------------------------\\\\", "#a200ff")
        pt("\\--------------------------------------/", "#a200ff")
        pt("/ Services", "#fff700")
        pt("\\_1 - King Rank", "#00ff00")
        pt("\\_2 - Change Email", "#00ff00")
        pt("\\_3 - Change Password", "#00ff00")
        pt("\\_4 - Delete Account", "#00ff00")
        pt("\\_0 - Exit Script", "#ff0000")
        cpmOneCommand = input("\\_Enter choice: ")
        if cpmOneCommand.lower() == "0":
            cs()
            sys.exit()
        if cpmOneCommand.lower() == "1":
            cs()
            cpmOneGetKingRank(oneToken)
            continue
        if cpmOneCommand.lower() == "2":
            cs()
            cpmOneChangeEmail(oneToken, onePassword)
            continue
        if cpmOneCommand.lower() == "3":
            cs()
            cpmOneChangePassword(oneToken)
            continue
        if cpmOneCommand.lower() == "4":
            cs()
            cpmOneDeleteAccount(oneToken)
            continue
        pt("Invalid choice", "#ff0000")
        time.sleep(0.6)

##########################################################################################################################################
##########################################################################################################################################
# CPM2 - functions (register, login, account info, services) - mirror of CPM1 but with CPM2 keys
def cpmTwoReg():
    cs()
    banner()
    pt("/ CPM 2 - Register New Account", "#03fc1c")
    twoEmail = input("|- Email: ")
    twoPassword = input("|- Password: ")
    api = f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={CPM2_FB_KEY}"
    payload = {'email': twoEmail, 'password': twoPassword, 'returnSecureToken': True}
    try:
        response = requests.post(api, json=payload)
        response_data = response.json()
        if response.status_code == 200 and "idToken" in response_data:
            pt("✅ Account Created", "#00ff00")
            time.sleep(1)
            cpmTwo()
            return response_data.get('idToken', None)
        else:
            pt(f"❌ Account Not created: {response_data.get('error', {}).get('message', str(response_data))}", "#ff0000")
            time.sleep(1)
            cpmTwo()
            return None
    except requests.exceptions.RequestException as e:
        pt(f"⚠️ Request error: {e}", "#ff0000")
        time.sleep(1)
        cpmTwo()
        return None

def cpmTwoLogin():
    cs()
    banner()
    pt("/ CPM 2 - Login Account", "#03fc1c")
    pt("|- Please first Logout Account via game!", "#ff0000")
    twoEmail = input("|- Email: ")
    twoPassword = input("|- Password: ")

    url = f"https://www.googleapis.com/identitytoolkit/v3/relyingparty/verifyPassword?key={CPM2_FB_KEY}"
    payload = {
        'email': twoEmail,
        'password': twoPassword,
        'returnSecureToken': True
    }

    try:
        response = requests.post(url, json=payload)
        data = response.json()

        if response.status_code == 200 and "idToken" in data:
            twoToken = data["idToken"]
            pt("✅ Login Successful.", "#00ff00")
            time.sleep(1)
            cpmTwoServices(twoEmail, twoPassword, twoToken)
            return twoToken
        else:
            pt(f"❌ Error: {data.get('error', {}).get('message', 'Unknown error')}", "#ff0000")
            time.sleep(1)
            cpmTwo()
            return None

    except requests.exceptions.RequestException as e:
        pt(f"⚠️ Request error: {e}", "#ff0000")
        time.sleep(1)
        cpmTwo()
        return None

def cpmTwoAccountInfo(twoToken):
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "authorization": f"Bearer {twoToken}",
    }
    xx = {"data": "null"}
    try:
        a = requests.post(CPM2_INFO_API, headers=headers, json=xx)
        if a.status_code == 200:
            data = a.json()
            result_data = json.loads(data.get("result", "{}"))
            name = result_data.get("Name", "Unknown")
            localID = result_data.get("localID", "Unknown")
            money = result_data.get("money", 0)
            coin = result_data.get("coin", 0)
            return name, localID, money, coin
    except requests.exceptions.RequestException:
        pass
    return "Unknown", "Unknown", 0, 0

def cpmTwoGetKingRank(twoToken):
    cs()
    banner()
    pt("/ Applying King Rank...", "#00ffff")
    headers = {
        "accept": "*/*",
        "content-type": "application/json",
        "authorization": f"Bearer {twoToken}",
    }
    ratingData = {
        "data": "{\"RatingData\" : {\"t_distance\" : 2000000000,\"time\" : 2000000000,\"speed_banner\" : 2000000000}}"
    }
    try:
        a = requests.post(CPM2_RANK_API, headers=headers, json=ratingData)
        if a.status_code == 200:
            pt("👑 King Rank Applied Successfully!", "#00ff00")
        else:
            pt(f"❌ Error: {a.text}", "#ff0000")
        time.sleep(2)
    except requests.exceptions.RequestException as e:
        pt(f"⚠️ Request error: {e}", "#ff0000")
        time.sleep(2)

def cpmTwoChangeEmail(twoToken, twoPassword):
    cs()
    banner()
    pt("/ CPM 2 - Change Email", "#03fc1c")
    twoOldEmail = input("|- Current Email: ")
    twoNewEmail = input("|- New Email: ")
    if not twoOldEmail or not twoPassword or not twoNewEmail:
        pt("❌ Fill all fields!", "#ff0000")
        time.sleep(1)
        return
    # re-authenticate
    auth = firebase_sign_in(twoOldEmail, twoPassword, CPM2_FB_KEY)
    if isinstance(auth, tuple):
        idt, info = auth
    else:
        idt = auth
    if not idt:
        pt("❌ Auth failed. Make sure email/password correct.", "#ff0000")
        time.sleep(1)
        return
    status, update_data = firebase_update_account(idt, CPM2_FB_KEY, {"email": twoNewEmail})
    if status == 200 and "email" in update_data:
        pt(f"✅ Email changed successfully! New Email: {update_data['email']}", "#00ff00")
        time.sleep(1)
    else:
        msg = update_data.get('error', {}).get('message', str(update_data))
        pt(f"❌ Error changing email: {msg}", "#ff0000")
        time.sleep(1)

def cpmTwoChangePassword(twoToken):
    cs()
    banner()
    pt("/ CPM 2 - Change Password", "#03fc1c")
    twoOldPassword = input("|- Current Password: ")
    twoNewPassword = input("|- New Password: ")
    if not twoOldPassword or not twoNewPassword:
        pt("❌ Fill all fields!", "#ff0000")
        time.sleep(1)
        return
    status, update_data = firebase_update_account(twoToken, CPM2_FB_KEY, {"password": twoNewPassword})
    if status == 200 and "passwordHash" in update_data:
        pt("✅ Password changed successfully!", "#00ff00")
        time.sleep(1)
    else:
        msg = update_data.get('error', {}).get('message', str(update_data))
        pt(f"❌ Error changing password: {msg}", "#ff0000")
        time.sleep(1)

def cpmTwoDeleteAccount(twoToken):
    cs()
    banner()
    pt("/ CPM 2 - Delete Account", "#ff0000")
    confirm = input("|- Are you sure you want to DELETE this account? (yes/no): ").lower()
    if confirm != "yes":
        pt("Account deletion cancelled!", "#fff700")
        time.sleep(1)
        return
    status, delete_data = firebase_delete_account(twoToken, CPM2_FB_KEY)
    if status == 200:
        pt("✅ Account deleted successfully!", "#00ff00")
        time.sleep(1)
        cs()
        cpmTwo()
    else:
        msg = delete_data.get('error', {}).get('message', str(delete_data))
        pt(f"❌ Error deleting account: {msg}", "#ff0000")
        time.sleep(1)

def cpmTwo():
    cs()
    banner()
    pt("CPM 2 - Choice", "#03fc1c")
    pt("1 - Login", "#fcfc03")
    pt("2 - Register", "#fcfc03")
    pt("0 - Back to Main", "#fc0320")
    c2c = input("➤ Enter choice: ")
    if c2c.lower() == "0":
        cs()
        choice()
    elif c2c.lower() == "1":
        cs()
        cpmTwoLogin()
    elif c2c.lower() == "2":
        cs()
        cpmTwoReg()
    else:
        pt("Invalid choice", "#ff0000")
        time.sleep(0.5)
        cs()
        cpmTwo()

def cpmTwoServices(twoEmail, twoPassword, twoToken):
    while True:
        name, localID, money, coin = cpmTwoAccountInfo(twoToken)
        cs()
        banner()
        pt("__________________________________________", "#a200ff")
        pt("\\      CPM 2 - by DIANOKING 😎     /", "#a200ff")
        pt(" ----------------------------------------", "#a200ff")
        pt("/ Account Info", "#fff700")
        pt(f"\\_Email     | {twoEmail}", "#00ff00")
        pt(f"\\_Password  | {twoPassword}", "#00ff00")
        pt(f"\\_Name      | {name}", "#00ff00")
        pt(f"\\_LocalID   | {localID}", "#00ff00")
        pt(f"\\_Money     | {money}", "#00ff00")
        pt(f"\\_Coin      | {coin}", "#00ff00")
        pt("/--------------------------------------\\\\", "#a200ff")
        pt("\\--------------------------------------/", "#a200ff")
        pt("/ Services", "#fff700")
        pt("\\_1 - King Rank", "#00ff00")
        pt("\\_2 - Change Email", "#00ff00")
        pt("\\_3 - Change Password", "#00ff00")
        pt("\\_4 - Delete Account", "#00ff00")
        pt("\\_0 - Exit Script", "#ff0000")
        cpmTwoCommand = input("\\_Enter choice: ")
        if cpmTwoCommand.lower() == "0":
            cs()
            sys.exit()
        if cpmTwoCommand.lower() == "1":
            cs()
            cpmTwoGetKingRank(twoToken)
            continue
        if cpmTwoCommand.lower() == "2":
            cs()
            cpmTwoChangeEmail(twoToken, twoPassword)
            continue
        if cpmTwoCommand.lower() == "3":
            cs()
            cpmTwoChangePassword(twoToken)
            continue
        if cpmTwoCommand.lower() == "4":
            cs()
            cpmTwoDeleteAccount(twoToken)
            continue
        pt("Invalid choice", "#ff0000")
        time.sleep(0.6)

##########################################################################################################################################
##########################################################################################################################################
# Main menu
def choice_exit():
    cs()
    banner()
    pt("/ You exit?", "#ff0000")
    pt("| 0 - No", "#fff700")
    pt("\\ 1 - Yes", "#ff0000")
    ei = input("➤ Enter choice: ")
    if ei.lower() == "0":
        cs()
        choice()
    elif ei.lower() == "1":
        cs()
        pt("Goodbye 👋 - from DIANOKING 😎", "#ff0000")
        time.sleep(0.8)
        cs()
        sys.exit()
    else:
        pt("Invalid choice", "#ff0000")
        time.sleep(0.8)
        choice_exit()

def choice():
    cs()
    banner()
    pt("/- by DIANOKING 😎", "#ff00ff")
    pt("\\- Choice Game", "#ff00ff")
    pt("|- 1 - CPM1", "#fff700")
    pt("|- 2 - CPM2", "#fff700")
    pt("|- 0 - Exit", "#ff0000")
    chp = input("\\- Enter choice: ")
    if chp.lower() == "0":
        choice_exit()
    elif chp.lower() == "1":
        cpmOne()
    elif chp.lower() == "2":
        cpmTwo()
    else:
        pt("Invalid choice", "#ff0000")
        time.sleep(0.5)
        cs()
        choice()

##########################################################################################################################################
##########################################################################################################################################
# MAIN ENTRY
if __name__ == '__main__':
    cs()
    banner()
    pt("🔥 Welcome to CPM Tool - by DIANOKING 😎 🔥", "#ff00ff")
    time.sleep(1.2)
    choice()