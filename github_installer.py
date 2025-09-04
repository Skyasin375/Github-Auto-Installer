import os
import sys
import time
from colorama import init, Fore, Back, Style

# Initialize colorama
init(autoreset=True)

# Password system (30 passwords)
passwords = {
   "Gx7!pA4#Lm2qW9dF","Zj9$Hr6&Yq3vB8tN","Xw5^mR2!Kp8zC7sQ","Vn6*Jt4@Lb9yH1eF",
    "Qr8!Dk5#Wo7pZ2cM","Mt4&Xj7$Rq9vN6yK","Pz3!Lq9%Ft7yG8rJ","By7^Hn5@Jk3mT8xR",
    "Lq9$Vz2#Wp6yN4gF","Rx5&Km8^Jt4pC7vL","Cj8!Xr6%Mq2zV5yN","Nq7*Tp3@Lb8wR9kF",
    "Gw4!Jz7#Hp2mT6yX","Zt9$Lq5%Rn8xC2jK","Vy6!Wp3^Kt7mR8zL","Qm5&Xk8@Jp9vC2tN",
    "Wp7$Lr3#Zk8nM5yG","Hs6!Qj9%Rt4mB7xP","Yk2^Zn8!Lp5qC3vM","Fx9*Vt4@Jr7pW2yK",
    "Tr5!Km9#Xq8vP6zL","Mz7$Cj2%Wp5kN8yR","Pn3^Lt6@Jq9mV4xF","Lw8!Zr5#Np7vK2cM",
    "Qk6*Xj9%Rt3yM8pB","Vt2^Jn7@Lp5mR9zH","Cx9!Wq4#Tk7vP2yN","Zr5$Lm8%Jq9pV3tK",
    "Gs6*Xp2@Rn4yC9mF","Pq7!Kt5#Wz8vJ2yL","Mn9^Lr3%Xp6yV4tN","Rx4!Qj8@Tp5mW7cF",
    "Kw2$Zn9#Lp3vC6yR","Ht7*Xq5%Jr9pM2zL","Fy3!Vn8@Kt6wR4yP","Lp5$Zq9#Xj7mC2tN",
    "Ts8*Km4%Wn2yV9rJ","Qz6!Jp7@Lt3vX5yF","Nv9^Wr2#Xp8kM6yL","Cx7!Qm5%Jt9pR2yN",
    "Vz4*Ln8@Kq6mT3yF","Gr9$Xj2#Wp5vN7tM","Pt6^Lr4!Qk9mY8yF","Wn2!Jq7@Lt9vX5cK",
    "Mz8$Xp3%Rk6nV2yL","Ks4*Qj9#Wp8yM7tN","Nr5!Lt2@Xq6vC9yF","Hp7$Zm4#Kj8pR3tL",
    "Fy2^Vq9!Jn5mW8cN","Xk6!Lm7#Wp9vQ4tY","Rt2$Jn8%Kq3mV6yP","Zp5^Xr9!Lt4wM7cF",
    "Vn8*Qj6#Wp2yR5tL","Cq3!Km9@Zt7vX8yF","Ls4$Xp5%Rn2mW9yK","Yt9^Jq7!Lp3vN6zM",
    "Gn2*Vr8#Xp6yT5cL","Mq7!Wk3@Jt9pV2yN","Rs6^Ln5#Xq8vM4yF","Zx3!Kt7%Wp2mJ9cR",
    "Lw8$Qp4^Jr9mX2tF","Tr5!Kn6#Wp3yV8zM","Fy7*Lq2%Xj9vC5yR","Hp9!Wn3@Jt6pM4zL",
    "Nv2^Qj5#Xp7mK9yF","Gs8$Tr4%Lp3yW6vN","Pq5!Xm7@Kt2vJ9yL","Xz4^Rn9!Lp6mC3tF",
    "Kw8!Jp2#Lt9vQ5yN","Rt3$Xn6%Wq7mP8yL","Lz9*Vp5@Jt4yM2cF","Yn6^Qm3!Lp8vR7zK",
    "Fs2!Xk7#Wp9mN4tL","Zr8$Jt3%Qn5yV6yP","Mt4^Lp9@Xq7vC2yF","Pw7!Kn6#Jr2mM8yL",
    "Qx5$Rt3^Lp9mN2yK","Gs9!Vn4@Xq6vJ7tM","Ln3*Wp7#Kt2yM8zF","Hp2^Qr9!Jt5mX6yL",
    "Fy6$Lq8%Wp3vN7cR","Zt4!Xn9@Lp5mV2yF","Mq8^Kn7#Jr2vC6yL","Ws5*Lp3%Xq9mT8yK",
    "Rt7!Qj2@Wp4yN9vF","Cn6$Lp8^Jt3mX5yL","Yq2!Xk9#Wp6vM7zP","Hs3^Ln5!Jr9mT8yF",
    "Px9$Qm2%Lp7yV4cL","Vz6!Xn8@Kt3mW5yN","Gt4^Jp9#Wq2vC7yF","Lr5!Xm7%Np6yM8zK",
    "Kw3$Ln9^Jt2mX5yF","Nr8!Qj6@Wp7vM4yL","Fs9^Lp2#Xq5mV8yN","Zy7!Jt4%Wp6yC3tL",
    "Mq2*Xn9@Lr5vT7yF","Pt6!Wp8#Jn3mV9yL","Xq9$Lm5%Jr2yN7cF","Hs4!Kt7@Wp9vC6yL",
    "Vn2^Lp3#Xq8mT5yF","Zr7!Jn9%Wq6yM2cL","Gt5$Lp2@Xn9mV4yK","Rw8!Jt6^Qp3vC7yL",
    "Yq4^Ln2!Wp7mN9yF","Fs3!Xp9#Jr5vT8zM","Kt8$Lm7%Qn2yV6yL","Zp6!Xj5@Wp9vC3yF",
    "Nq7^Jt3#Lr2mW8yL","Gs9!Xn4%Wp5yM7tF","Pt2$Qm9@Ln6vK8yR","Lz5!Wp8^Jt7mN3yF",
    "Hr4*Xq6#Lp9vM2yL","Vn7!Jt5%Wp3yC8zF","Qx2$Lr9@Xn4mT6yK","Ys8!Jn7^Wp5vR3yF",
    "Fw9^Lp6#Xq2mV7yN","Zt3!Jp8%Wn9yC5tL","Kr5$Lm2@Xp7vM4yF","Np6!Xj9^Qt3mW8yL",
    "Gs2^Lr8#Wp5mN7yF","Vz9!Jn4%Xq6yC2tM","Rt7$Lp3@Wn8vK5yF","Yq6!Xk5^Jt9mM2yL",
    "Hs8*Ln2#Wp4yT7cF","Lw9!Qj3%Xp5mN6yK","Pr2$Lm7@Jt8vC9yL","Fx5!Xq9^Wp6mV3yF",
    "Gs7^Ln6#Jt4mW2yK","Zq8!Xp3%Wr9yM5tL","Ht4$Lm9@Jp7vC2yF","Rn6!Qk5^Xj8mV7yL",
    "Lq2^Wp7#Jt5mN8yF","Ps9!Xn3%Lm6yC4tL","Vr5$Jt8@Lp2vM9yK","Yw3!Xp6^Wq7mT2yL",
    "Nt8*Lm5#Jr9yV4zF","Kq2!Xj7%Wp3mN9yL","Fs6$Lr4@Wt8vC5yF","Zp7!Qm9^Ln2yM6yK",
    "Gs3^Xp8#Jt5mV2yL","Rx9!Ln4%Wq6yT7cF","Hw7$Lp5@Xn9vM2yF","Pn3!Jt8^Qk6mC9yL",
    "Vz5^Lq2#Wp7mN8yF","Ys9!Jp6%Xn3yV4tL","Kt4$Lm8@Wq2vC7yK","Fq7!Xj5^Ln9mM3yL",
    "Hr2*Lp9#Jt8yN6zF","Gs8!Qm4%Wp5mT9yK","Zr3$Xn6@Lp7vC2yF"
}

# All tools organized by category
tools = {
    "1. WIFI HACKING TOOLS": {
        "1. Aircrack-ng": "pkg install aircrack-ng -y",
        "2. Wifite": "pip install wifite",
        "3. Kismet": "pkg install kismet -y",
        "4. WiFi-Pumpkin": "git clone https://github.com/P0cL4bs/WiFi-Pumpkin.git && cd WiFi-Pumpkin && python setup.py install",
        "5. Fern WiFi Cracker": "git clone https://github.com/savio-code/fern-wifi-cracker && cd fern-wifi-cracker && chmod +x execute.py",
        "6. Wifiphisher": "pkg install wifiphisher -y",
        "7. Wifijammer": "git clone https://github.com/DanMcInerney/wifijammer && cd wifijammer && pip install -r requirements.txt",
        "8. Eaphammer": "git clone https://github.com/s0lst1c3/eaphammer && cd eaphammer && ./kali-setup",
        "9. Fluxion": "git clone https://github.com/FluxionNetwork/fluxion && cd fluxion && ./fluxion.sh",
        "10. Bully": "pkg install bully -y"
    },
    "2. WEBSITE HACKING TOOLS": {
        "1. SQLmap": "pkg install sqlmap -y",
        "2. XSStrike": "git clone https://github.com/s0md3v/XSStrike && cd XSStrike && pip install -r requirements.txt",
        "3. Commix": "pkg install commix -y",
        "4. WhatWeb": "pkg install whatweb -y",
        "5. Dirsearch": "git clone https://github.com/maurosoria/dirsearch && cd dirsearch",
        "6. RED_HAWK": "git clone https://github.com/Tuhinshubhra/RED_HAWK && cd RED_HAWK && php rhawk.php",
        "7. XAttacker": "git clone https://github.com/Moham3dRiahi/XAttacker && cd XAttacker && perl XAttacker.pl",
        "8. Slowloris": "pkg install slowloris -y",
        "9. WPScan": "gem install wpscan",
        "10. Sublist3r": "pip install sublist3r",
        "11. Nikto": "pkg install nikto -y",
        "12. Photon": "git clone https://github.com/s0md3v/Photon && cd Photon && pip install -r requirements.txt",
        "13. Skipfish": "pkg install skipfish -y",
        "14. Arachni": "pkg install arachni -y",
        "15. Wapiti": "pkg install wapiti -y"
    },
    "3. INFORMATION GATHERING": {
        "1. Nmap": "pkg install nmap -y",
        "2. theHarvester": "pip install theharvester",
        "3. Recon-ng": "pkg install recon-ng -y",
        "4. Infoga": "git clone https://github.com/m4ll0k/Infoga && cd Infoga && python setup.py install",
        "5. Sherlock": "git clone https://github.com/sherlock-project/sherlock && cd sherlock && pip install -r requirements.txt",
        "6. PhotonX": "git clone https://github.com/s0md3v/Photon && cd Photon && pip install -r requirements.txt",
        "7. OSINTgram": "git clone https://github.com/Datalux/Osintgram && cd Osintgram && pip install -r requirements.txt",
        "8. Maltego": "wget https://maltego-downloads.s3.us-east-2.amazonaws.com/linux/Maltego.v4.3.0.deb && dpkg -i Maltego.v4.3.0.deb",
        "9. Knockpy": "git clone https://github.com/guelfoweb/knock.git && cd knock && pip install -r requirements.txt",
        "10. Shodan CLI": "pip install shodan",
        "11. Sn1per": "git clone https://github.com/1N3/Sn1per && cd Sn1per && ./install.sh",
        "12. Foca": "git clone https://github.com/ElevenPaths/FOCA && cd FOCA",
        "13. Metagoofil": "pkg install metagoofil -y",
        "14. Dnsenum": "pkg install dnsenum -y",
        "15. Fierce": "pkg install fierce -y"
    },
    "4. PASSWORD ATTACKS": {
        "1. Hydra": "pkg install hydra -y",
        "2. John the Ripper": "pkg install john -y",
        "3. Hashcat": "pkg install hashcat -y",
        "4. Cupp": "git clone https://github.com/Mebus/cupp && cd cupp",
        "5. BruteX": "git clone https://github.com/1N3/BruteX && cd BruteX",
        "6. Ncrack": "pkg install ncrack -y",
        "7. Fcrackzip": "pkg install fcrackzip -y",
        "8. Wordlistctl": "pip install wordlistctl",
        "9. Medusa": "pkg install medusa -y",
        "10. RainbowCrack": "pkg install rainbowcrack -y"
    },
    "5. PHISHING TOOLS": {
        "1. Zphisher": "git clone https://github.com/htr-tech/zphisher && cd zphisher && bash zphisher.sh",
        "2. HiddenEye": "git clone https://github.com/DarkSecDevelopers/HiddenEye && cd HiddenEye && pip install -r requirements.txt",
        "3. BlackEye": "git clone https://github.com/An0nUD4Y/blackeye && cd blackeye && bash install.sh",
        "4. Lockphish": "git clone https://github.com/JasonJerry/lockphish && cd lockphish",
        "5. SayCheese": "git clone https://github.com/hangetzzu/saycheese && cd saycheese && chmod +x saycheese.sh",
        "6. CamPhish": "git clone https://github.com/techchipnet/CamPhish && cd CamPhish && bash camphish.sh",
        "7. MaskPhish": "git clone https://github.com/jaykali/maskphish && cd maskphish",
        "8. NexPhisher": "git clone https://github.com/htr-tech/nexphisher && cd nexphisher && bash setup",
        "9. Evilginx2": "git clone https://github.com/kgretzky/evilginx2 && cd evilginx2 && make",
        "10. King-Phisher": "pkg install king-phisher -y",
        "11. SocialFish": "git clone https://github.com/UndeadSec/SocialFish && cd SocialFish && pip install -r requirements.txt",
        "12. PhishX": "git clone https://github.com/RevengeComing/PhishX && cd PhishX"
    },
    "6. EXPLOITS TOOLS": {
        "1. Metasploit Framework": "pkg install metasploit -y",
        "2. Routersploit": "git clone https://github.com/threat9/routersploit && cd routersploit && pip install -r requirements.txt",
        "3. Social-Engineer Toolkit (SET)": "git clone https://github.com/trustedsec/social-engineer-toolkit/ && cd social-engineer-toolkit && pip install -r requirements.txt",
        "4. BeEF-XSS": "pkg install beef-xss -y",
        "5. Ghost-Phisher": "git clone https://github.com/savio-code/ghost-phisher && cd ghost-phisher",
        "6. Evil-Droid": "git clone https://github.com/M4sc3r4n0/Evil-Droid && cd Evil-Droid && chmod +x evil-droid",
        "7. Veil Framework": "git clone https://github.com/Veil-Framework/Veil && cd Veil && ./config/setup.sh",
        "8. ExploitDB": "pkg install exploitdb -y",
        "9. Pompem": "git clone https://github.com/rfunix/Pompem && cd Pompem",
        "10. Ettercap": "pkg install ettercap -y"
    },
    "7. DDOS/DOS TOOLS": {
        "1. Hping3": "pkg install hping3 -y",
        "2. Hammer": "git clone https://github.com/cyweb/hammer && cd hammer",
        "3. Slowloris": "pkg install slowloris -y",
        "4. GoldenEye": "git clone https://github.com/jseidl/GoldenEye && cd GoldenEye",
        "5. Xerxes": "git clone https://github.com/zanyarjamal/xerxes && cd xerxes && gcc xerxes.c -o xerxes",
        "6. Hulk": "git clone https://github.com/grafov/hulk && cd hulk",
        "7. Tor's Hammer": "git clone https://github.com/dotfighter/torshammer && cd torshammer",
        "8. UFONet": "git clone https://github.com/epsylon/ufonet && cd ufonet && python setup.py install",
        "9. LOIC": "git clone https://github.com/NewEraCracker/LOIC && cd LOIC",
        "10. R-U-Dead-Yet (RUDY)": "git clone https://github.com/sahilsehwag/RUDY-Attack-Tool && cd RUDY-Attack-Tool"
    },
    "8. MOBILE HACKING/TRACKING": {
        "1. Seeker": "git clone https://github.com/thewhiteh4t/seeker && cd seeker && pip install -r requirements.txt",
        "2. PhoneInfoga": "git clone https://github.com/sundowndev/phoneinfoga && cd phoneinfoga",
        "3. IP-Tracer": "git clone https://github.com/rajkumardusad/IP-Tracer && cd IP-Tracer && chmod +x install && ./install",
        "4. Track-IP": "git clone https://github.com/htr-tech/track-ip && cd track-ip",
        "5. Storm-Breaker": "git clone https://github.com/ultrasecurity/Storm-Breaker && cd Storm-Breaker && pip install -r requirements.txt",
        "6. Grabcam": "git clone https://github.com/noob-hackers/grabcam && cd grabcam && bash grabcam.sh",
        "7. CamHacker": "git clone https://github.com/KasRoudra/CamHacker && cd CamHacker && bash ch.sh",
        "8. DroidCam": "pkg install droidcam -y",
        "9. DroidTracker": "git clone https://github.com/kinghacker0/DroidTracker && cd DroidTracker",
        "10. LocationSmash": "git clone https://github.com/IO1337/location-smash && cd location-smash"
    },
    "9. OSINT & RECON TOOLS": {
        "1. ReconDog": "git clone https://github.com/s0md3v/ReconDog && cd ReconDog && pip install -r requirements.txt",
        "2. Datasploit": "git clone https://github.com/DataSploit/datasploit && cd datasploit && pip install -r requirements.txt",
        "3. Creepy": "git clone https://github.com/ilektrojohn/creepy && cd creepy",
        "4. Twint": "pip install twint",
        "5. InstaOSINT": "git clone https://github.com/sc1341/InstagramOSINT && cd InstagramOSINT && pip install -r requirements.txt",
        "6. GitMiner": "git clone https://github.com/UnkL4b/GitMiner && cd GitMiner",
        "7. GHunt": "pip install ghunt",
        "8. EmailHarvester": "git clone https://github.com/maldevel/EmailHarvester && cd EmailHarvester && pip install -r requirements.txt",
        "9. ReconSpider": "git clone https://github.com/bhavsec/reconspider && cd reconspider && python setup.py install",
        "10. Infog": "git clone https://github.com/thelinuxchoice/infog && cd infog"
    },
    "10. MISCELLANEOUS HACKING TOOLS": {
        "1. Lazymux": "git clone https://github.com/Gameye98/Lazymux && cd Lazymux && chmod +x lazymux.py",
        "2. Tool-X": "git clone https://github.com/Rajkumrdusad/Tool-X && cd Tool-X && chmod +x install.aex && ./install.aex",
        "3. Katoolin": "git clone https://github.com/LionSec/katoolin && cd katoolin && chmod +x katoolin.py",
        "4. AllHackingTools": "git clone https://github.com/Z4nzu/hackingtool && cd hackingtool && chmod +x install.sh && ./install.sh",
        "5. DarkFly": "git clone https://github.com/Ranginang67/DarkFly-Tool && cd DarkFly-Tool && python install.py",
        "6. Fsociety": "git clone https://github.com/Manisso/fsociety && cd fsociety && ./install.sh",
        "7. Termux-Style": "git clone https://github.com/adi1090x/termux-style && cd termux-style && ./install",
        "8. Termux-Black": "git clone https://github.com/Hax4us/TermuxBlack && cd TermuxBlack && chmod +x install.sh && ./install.sh",
        "9. Oh-My-Zsh": "sh -c \"$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)\"",
        "10. Termux-Banner": "git clone https://github.com/Bhai4You/Termux-Banner && cd Termux-Banner && chmod +x requirement.sh && chmod +x t-ban.sh && bash requirement.sh"
    },
    "11. SOCIAL MEDIA HACKING TOOLS": {
        "1. InstaHack": "git clone https://github.com/evildevill/instahack && cd instahack && pip install -r requirements.txt",
        "2. InstaInsane": "git clone https://github.com/evildevill/instainsane && cd instainsane && chmod +x instainsane.sh",
        "3. InstaBrute": "git clone https://github.com/Ha3MrX/InstaBrute && cd InstaBrute",
        "4. InstaShell": "git clone https://github.com/thelinuxchoice/instashell && cd instashell && chmod +x instashell.sh",
        "5. IGBrute": "git clone https://github.com/Oseid/IGBrute && cd IGBrute",
        "6. InstaReport": "git clone https://github.com/rixon-cochi/InstaReport && cd InstaReport && chmod +x InstaReport.sh",
        "7. FBBrute": "git clone https://github.com/Gameye98/FBBrute && cd FBBrute",
        "8. Facebook-Bot": "git clone https://github.com/Senitopeng/facebookbot && cd facebookbot",
        "9. FaceBoom": "git clone https://github.com/Oseid/FaceBoom && cd FaceBoom",
        "10. FBTOOL": "git clone https://github.com/FR13ND8/fbtool && cd fbtool",
        "11. Facebook-Checker": "git clone https://github.com/MatrixTM/FB-Checker && cd FB-Checker",
        "12. WhatsApp-Key-Database-Extractor": "git clone https://github.com/brunofacca/whatsapp-key-database-extractor && cd whatsapp-key-database-extractor",
        "13. WhatsApp-Crack": "git clone https://github.com/Shankshit8/WhatsApp-Crack && cd WhatsApp-Crack",
        "14. WA-Sniffer": "git clone https://github.com/mkdirlove/WA-Sniffer && cd WA-Sniffer",
        "15. WhatsHack": "git clone https://github.com/KasRoudra/WhatsHack && cd WhatsHack && bash whatsapp.sh",
        "16. TikTok-Username-Checker": "git clone https://github.com/sc1341/TikTok-OSINT && cd TikTok-OSINT && pip install -r requirements.txt",
        "17. TikTok-BruteForce": "git clone https://github.com/ShinobiCoder/TikTok-BruteForce && cd TikTok-BruteForce",
        "18. TeleGram-Scraper": "git clone https://github.com/th3unkn0n/TeleGram-Scraper && cd TeleGram-Scraper && pip install -r requirements.txt",
        "19. TeleGram-Hack": "git clone https://github.com/cybersecsi/RAUDI && cd RAUDI && python raudi.py",
        "20. SnapBrute": "git clone https://github.com/thelinuxchoice/snapbrute && cd snapbrute && chmod +x snapbrute.sh",
        "21. SnapHack": "git clone https://github.com/thelinuxchoice/snaphack && cd snaphack && chmod +x snaphack.sh"
    }
}

def animate_text(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.03)
    print()

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def show_banner():
    clear_screen()
    print(Fore.GREEN + r"""
─────────────────────────────────────────────────────
 ██╗   ██╗ █████╗ ███████╗██╗███╗   ██╗██╗  ██╗
 ╚██╗ ██╔╝██╔══██╗██╔════╝██║████╗  ██║╚██╗██╔╝
  ╚████╔╝ ███████║███████╗██║██╔██╗ ██║ ╚███╔╝ 
   ╚██╔╝  ██╔══██║╚════██║██║██║╚██╗██║ ██╔██╗ 
    ██║   ██║  ██║███████║██║██║ ╚████║██╔╝ ██╗
    ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝
─────────────────────────────────────────────────────
 🔥 GITHUB AUTO INSTALLER | MADE BY YASIN-X 🔥
─────────────────────────────────────────────────────
 💰 Buy Password: +91 9866340603 💰
─────────────────────────────────────────────────────""")

def check_password():
    show_banner()
    print(Fore.YELLOW + "\n🔒 This tool is password protected! 🔒")
    attempt = input(Fore.CYAN + "\n🔑 Enter Your Secret password: ")
    if attempt in passwords:
        animate_text(Fore.GREEN + "\n✅ Password Have Been Verified! Access Granted!")
        time.sleep(1)
        return True
    else:
        animate_text(Fore.RED + "\n❌ Wrong Password! Access Denied!")
        time.sleep(2)
        return False

def show_main_menu():
    print(Fore.MAGENTA + "\n📋 SELECT YOUR HACKING SOFTWARE :")
    for category in tools.keys():
        print(Fore.CYAN + f"{category}")

def show_category_tools(category):
    print(Fore.MAGENTA + f"\n🛠️ {category.split('. ')[1]} TOOLS:")
    for tool in tools[category].keys():
        print(Fore.CYAN + f"{tool}")

def install_tool(category, tool_num):
    tool_name = None
    for tool in tools[category].keys():
        if tool.startswith(tool_num + "."):
            tool_name = tool
            break
    
    if tool_name:
        install_cmd = tools[category][tool_name]
        animate_text(Fore.YELLOW + f"\n⚙️ Installing {tool_name.split('. ')[1]}...")
        try:
            os.system(install_cmd)
            animate_text(Fore.GREEN + f"\n🎉 {tool_name.split('. ')[1]} Congrulation The Tool Have Been Installed Successfully!")
        except Exception as e:
            animate_text(Fore.RED + f"\n❌ Error installing {tool_name.split('. ')[1]}: {str(e)}")
    else:
        animate_text(Fore.RED + "\n⚠️ Invalid tool selection!")

def main():
    if not check_password():
        return
    
    show_banner()
    animate_text(Fore.WHITE + "\n🔃 Your Hacking Tools Are Being Ready Please Wait")
    time.sleep(1)
    
    while True:
        show_banner()
        show_main_menu()
        
        print(Fore.WHITE + "\n⏹️  [0] Exit")
        try:
            choice = input(Fore.GREEN + "\n👉 ⚡ GITHUB AUTO INSTALLER ⚡  —  MADE BY YASIN-X  —  [SELECT OPTION ▶]: ")
            
            if choice == "0":
                animate_text(Fore.YELLOW + "\n👋 Exiting... Visit Our Tool Again!")
                break
            
            if choice in [str(i) for i in range(1, 12)]:
                category = f"{choice}. {list(tools.keys())[int(choice)-1].split('. ')[1]}"
                
                while True:
                    show_banner()
                    show_category_tools(category)
                    
                    print(Fore.WHITE + "\n↩️  [0] Back to main menu")
                    tool_choice = input(Fore.GREEN + f"\n🛠️ Select a tool (1-{len(tools[category])}): ")
                    
                    if tool_choice == "0":
                        break
                    
                    install_tool(category, tool_choice)
                    input(Fore.WHITE + "\n↵ Press Enter to continue...")
            else:
                animate_text(Fore.RED + "\n⚠️ Invalid selection! ⚡ GITHUB  AUTO INSTALLER ⚡  —  MADE BY YASIN-X  —  [SELECT OPTION ▶]")
                time.sleep(1)
        except KeyboardInterrupt:
            animate_text(Fore.YELLOW + "\n🛑 The User Cancled The Installation.")
            break
        except Exception as e:
            animate_text(Fore.RED + f"\n❌ An error occurred: {str(e)}")
            time.sleep(1)

if __name__ == "__main__":
    main()
