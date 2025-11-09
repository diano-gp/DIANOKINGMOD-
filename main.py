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

##########################################################################################################################################
##########################################################################################################################################

def banner():
    """Display the clean DIANOKING banner."""
    cs()
    pt("══════════════════════════════════════════════", "#ff00ff")
    pt("       💎  D I A N O K I N G   😎  💎", "#00ffff")
    pt("══════════════════════════════════════════════", "#ff00ff")
    print()

##########################################################################################################################################
##########################################################################################################################################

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

##########################################################################################################################################
##########################################################################################################################################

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
CPM1_FB_KEY = "AIzaSyBW1ZbMiUeDZHYUO2bY8Bfnf5rRgrQGPTM"
CPM1_INFO_API = "https://us-central1-cp-multiplayer.cloudfunctions.net/GetPlayerRecords2"
CPM1_RANK_API = "https://us-central1-cp-multiplayer.cloudfunctions.net/SetUserRating4"
##########################################################################################################################################
##########################################################################################################################################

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
            print("✅ Account Created")
            time.sleep(1)
            cpmOne()
            return response_data.get('idToken', None)
        else:
            print(f"❌ Account Not created: {response_data.get('error', {}).get('message', '404')}")
            time.sleep(1)
            cpmOne()
            return None
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Request error: {e}")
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
            cpmOneAccountInfo(oneToken)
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

    a = requests.post(CPM1_INFO_API, headers=headers, json=xx)
    if a.status_code == 200:
        data = a.json()
        result_data = json.loads(data["result"])
        name = result_data.get("Name", "Unknown")
        localID = result_data.get("localID", "Unknown")
        money = result_data.get("money", 0)
        coin = result_data.get("coin", 0)
        return name, localID, money, coin
    return "Unknown"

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

def cpmOne():
    cs()
    banner()
    pt("/ CPM 1 - Choice", "#03fc1c")
    pt("|- 1 - Login", "#fcfc03")
    pt("|- 2 - Register", "#fcfc03")
    pt("|- 0 - Exit", "#fc0320")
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
        cs()
        time.sleep(0.5)
        cpmOne()

def cpmOneServices(oneEmail, onePassword, oneToken):
    name, localID, money, coin = cpmOneAccountInfo(oneToken)
    while True:
        cs()
        banner()
        pt("/ Account Info", "#fff700")
        pt(f"Email     | {oneEmail}", "#00ff00")
        pt(f"Password  | {onePassword}", "#00ff00")
        pt(f"Name      | {name}", "#00ff00")
        pt(f"LocalID   | {localID}", "#00ff00")
        pt(f"Money     | {money}", "#00ff00")
        pt(f"Coin      | {coin}", "#00ff00")
        pt("/ Services", "#fff700")
        pt("\\_1 - King Rank", "#00ff00")
        pt("\\_0 - Exit Script", "#ff0000")
        cmd = input("\\_Enter choice: ")
        if cmd == "0":
            cs()
            sys.exit()
        elif cmd == "1":
            cs()
            cpmOneGetKingRank(oneToken)

##########################################################################################################################################
##########################################################################################################################################
# MAIN ENTRY
##########################################################################################################################################
##########################################################################################################################################

if __name__ == '__main__':
    cs()
    banner()
    pt("🔥 Welcome to CPM Tool - by DIANOKING 😎 🔥", "#ff00ff")
    time.sleep(1.5)
    choice()