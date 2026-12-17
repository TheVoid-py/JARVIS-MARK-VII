import datetime, webbrowser, os, time, shutil

os.system("title J.A.R.V.I.S - MARK VII")
os.system("color 0A")

LEBAR = shutil.get_terminal_size().columns
if LEBAR < 80:
    LEBAR = 120

def tengah(teks=""):
    print(teks.center(LEBAR))

def garis():
    print(("-"*52).center(LEBAR))

def input_tengah():
    spasi = " " * ((LEBAR - 10) // 2)
    return input(spasi + ">> ").lower().strip()

def tengah_rata_kiri(lines):
    # Biar rapi: semua line dibikin sama panjang, terus bloknya di tengahin
    max_len = max(len(l) for l in lines)
    for l in lines:
        tengah(l.ljust(max_len))

def success():
    jam = datetime.datetime.now().strftime("%H:%M:%S")
    tengah(f"  [ {jam} ]  >> EXECUTION SUCCESS <<")
    garis()
    print()

os.system("cls")

print("\n\n")
tengah("="*52)
tengah("        J.A.R.V.I.S  -  MARK VII")
tengah("        JUST A RATHER VERY INTELLIGENT SYSTEM")
tengah("="*52)
tengah(f"  [ {datetime.datetime.now().strftime('%H:%M:%S')} ]  |  * ONLINE")
tengah(f"  [ CORE: 100% ]  [ NETWORK: STABLE ]  [ TEMP: 36C ]")
garis()

# BAGIAN COMMANDS YANG UDAH DIRAPIIN
tengah_rata_kiri([
    "  COMMANDS:",
    "  time  |  date  |  search [anything]",
    "  open : youtube  /  roblox  /",
    "         wa  /  google  /",
    "         discord  /  vscode",
    "             (exit  /  out)",
])
garis()
print()
tengah("JARVIS: All systems online.")
print()

while True:
    perintah = input_tengah()
    if perintah == "":
        continue

    if perintah == "time":
        tengah(f"JARVIS: Current time is {datetime.datetime.now().strftime('%H:%M:%S')}")
        success()

    elif perintah == "date":
        tengah(f"JARVIS: Today is {datetime.datetime.now().strftime('%d %B %Y')}")
        success()

    elif perintah.startswith("search "):
        q = perintah.replace("search ","")
        tengah(f"JARVIS: Searching for {q}...")
        webbrowser.open(f"https://www.google.com/search?q={q}")
        success()

    elif perintah.startswith("open "):
        t = perintah.replace("open ","")
        links = {
            "yt": "https://youtube.com",
            "google": "https://google.com",
            "roblox": "https://www.roblox.com/home",
            "wa": "https://web.whatsapp.com",
            "dc": "https://discord.com/app",
        }
        if t == "vscode":
            os.system("code")
            tengah("JARVIS: Opening VS Code...")
        elif t in links:
            tengah(f"JARVIS: Opening {t}...")
            webbrowser.open(links[t])
        else:
            tengah(f"JARVIS: Opening {t}...")
            webbrowser.open(f"https://www.google.com/search?q={t}")
        success()

    elif perintah in ["exit","out","quit","shutdown"]:
        tengah("JARVIS: Shutting down...")
        success()
        time.sleep(0.6)
        break
    else:
        tengah("JARVIS: SYSTEM ERROR - Command not recognized.")
        jam = datetime.datetime.now().strftime("%H:%M:%S")
        tengah(f"  [ {jam} ]  >> EXECUTION FAILED <<")
        garis()
        print()