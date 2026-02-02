import subprocess
import argparse
import termcolor 
import pyfiglet
import shutil 
import os
from datetime import datetime 
from time import time
import re
from pathlib import Path
import requests
parse = argparse.ArgumentParser(prog="Elmagek_403 Bug Bounty Framework")
parse.add_argument("-wf", "--wildcard-file")
parse.add_argument("-rate", "--rate-limit", default=5)
parse.add_argument("-t", "--time-out", default=15)
parse.add_argument("-v","--verbose",action="store_true")
parse.add_argument("-dw",'--dork-wordlist', help="path to dorks file (pagodo)",action="store_true")
parse.add_argument("--show-methodology", help="Display Framework methodology",action="store_true")
parse.add_argument("--threads",help="number of threads to use (default 50)",default=50 ,type=int)
parse.add_argument("--tamper",help="Enter tamper you prefer in sqlmap default is (least). for more info see https://github.com/sqlmapproject/sqlmap/blob/master/tamper/plus2concat.py",default='least')
parse.add_argument("--level",help="Enter the level you prefer in sqlmap default is (1)",default='1')
parse.add_argument("--risk",help="Enter risk you prefer in sqlmap default is (1).",default='1')
parse.add_argument("--Burp-colap",help="Enter Web Hook to deal with Blind XSS scan",default=None)
arg = parse.parse_args()

Rate = int(arg.rate_limit)

threads=arg.threads

time_out = int(arg.time_out)


show_methodology=arg.show_methodology

wildcard_file=arg.wildcard_file

dir_name=None

Verbose_mode=arg.verbose

level=arg.level

risk=arg.risk

tamper_values=[
    '0eunion','apostrophemask',
    'apostrophenullencode','appendnullbyte',
    'base64encode','between',
    'binary','bluecoat',
    'chardoubleencode','charencode',
    'charunicodeencode','charunicodeescape',
    'commalesslimit','commalessmid',
    'commentbeforeparentheses','concat2concatws',
    'decentities','dunion',
    'equaltolike','equaltorlike',
    'escapequotes','greatest',
    'halfversionedmorekeywords','hex2char',
    'hexentities','htmlencode',
    'if2case','ifnull2casewhenisnull',
    'ifnull2ifisnull','informationschemacomment',
    'least','lowercase',
    'luanginx','luanginxmore',
    'misunion','modsecurityversioned',
    'modsecurityzeroversioned','multiplespaces',
    'ord2ascii','overlongutf8',
    'overlongutf8more','percentage',
    'plus2concat','plus2fnconcat',
    'randomcase','randomcomments',
    'schemasplit','scientific',
    'sleep2getlock','sleep2getlock',
    'space2comment','space2dash',
    'space2hash','space2morecomment',
    'space2morehash','space2mssqlblank',
    'space2mssqlhash','space2mysqlblank',
    'space2mysqldash','space2plus',
    'space2randomblank','substring2leftright',
    'symboliclogical','unionalltounion',
    'unmagicquotes','uppercase',
    'varnish','versionedkeywords',
    'versionedmorekeywords','xforwardedfor'
]

tamper=arg.tamper


def red(s):return termcolor.colored(s,'red')
def green(s):return termcolor.colored(s,'green')
def yellow(s):return termcolor.colored(s,'yellow')
def blue(s):return termcolor.colored(s,'blue')
def deco(s):
    return pyfiglet.figlet_format(s,font="5lineoblique")

def check_tamper():
    if tamper and tamper not in tamper_values:
        print(red(
            f'[-] Tamper "{tamper}" is not recognized by sqlmap and may crash the framework.\n'
            f'    See: https://github.com/sqlmapproject/sqlmap/tree/master/tamper'
        ))
        exit()
    return tamper

if tamper != 'least':
    print(tamper)
    check_tamper()

def print_banner(isActive=True):
    # ANSI color codes
    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[96m"
    MAGENTA = "\033[95m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"

    print(f"{CYAN}{BOLD}============================================{RESET}")
    print(f"{MAGENTA}{BOLD}      Keep Hacking - Bug Bounty Framework{RESET}")
    print(f"{CYAN}{BOLD}============================================{RESET}")
    print(f"{YELLOW}Author: Elmagek_403{RESET}")
    if isActive:
        print(f"{green('Framework Mode: ACTIVE')} {RESET}")
        print(f"{CYAN}{BOLD}============================================{RESET}\n")
    else:
        print(f"{red('Framework Mode: Not-Active')}{RESET}")
        print(f"{CYAN}{BOLD}============================================{RESET}\n")


def deco(text, font="slant"):
    """Generate ASCII art that wraps at terminal width."""
    width = shutil.get_terminal_size().columns
    return pyfiglet.figlet_format(text, font=font, width=width)

def Phase_banner(text):
    """Print banner with lines fitting terminal width."""
    width = shutil.get_terminal_size().columns
    line = "=" * width
    print(blue(line))
    for l in text.splitlines():
        # center each line
        print(blue(l.center(width)))
    print(blue(line))

# Generate banner
banner = deco("Subdomain Enumeration", font="slant")  # smaller font
    
def Display_method():
    methdeology=["subdomain enumberation","Active Crawling",'Specify Active targets',"Anaysis Javascript files",'Endpoint Fuzzing','Hidden Parameter Fuzzing','Search for exposed repo',"Vulnerability scanning"]
    
    subdomain_enumeration=["subfinder","assetfinder","sublist3r",]
    
    other_enumeration=['katana - Crawling','gospider - Crawling','mantra - Analysis js ',
                    'arjun - Parameters Fuzz',
                    'pagodo - Dorking','magic-extractor - Extract inputs ',
                    'Gitjacker - Search for Exposed repo',
                    'httpx - Filter Filter Result - Tech Detect']
    
    Vuln_scan=[
        'Nuclie Scan - CVE & CWE ','SQLMAP scan - Sql injection',
            'fimap scan - File inclusion',
            'dalfox scan - XSS ','ssti scan - Template injection','lfi scan - Local File inclusion',
            'ssrfMap scan - SSRF',
            'CORS scan - CORS','crlfuzz - CRLF injection ','IDOR Scan',
            'commix - RCE','Nikto - Web Server Vulnerability Scanner']

    Phase_banner(deco("Methodology"))
    for i in methdeology:
        print(green(f"[+] {i}"))

    Phase_banner(deco("subdomain enumeration tools"))
    for i in subdomain_enumeration:
        print(green(f"[+] {i}"))

    Phase_banner(deco("information gathering"))
    for i in other_enumeration:
        print(green(f"[+] {i}"))

    Phase_banner(deco("vulnerabilities assessment"))
    for i in Vuln_scan:
        print(green(f"[+] {i}"))

    exit(1)


if show_methodology:
    Display_method()
if not wildcard_file:
    print_banner(isActive=False)
    parse.print_help()
    exit(1)

def subdomain_enumeration(input_file,verbose=False):
    try:
        print_banner(isActive=True)
        Phase_banner(banner)
        print(blue("[+] subfinder\n[+] assetfinder\n[+] sublist3r"))
        with open(input_file, "r") as f, open("cleared_wildcard", "w") as out:
            for line in f:
                line = line.strip()
                if line.startswith(("http://", "https://")):
                    out.write(line.split("://")[1] + "\n")
                else:
                    out.write(line + "\n")
        if verbose == False:
            subfinder_command = [
                "subfinder",
                "-dL", "cleared_wildcard",
                "-rl", str(Rate),
                "-timeout", str(time_out),
                "-o", "subFinder_Result"
            ]
            subfinder=subprocess.run(subfinder_command,text=True,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        else:
            subfinder_command = [
                "subfinder",
                "-dL", "cleared_wildcard",
                "-rl", str(Rate),
                "-timeout", str(time_out),
                "-o", "subFinder_Result"
            ]
            subfinder=subprocess.run(subfinder_command,text=True,capture_output=True)
            print(subfinder.stdout)
            print(subfinder.stderr)

        if subfinder.returncode== 0:
            print(green("[+] subfinder finished 100% \n[+] subfinder result saved as subFinder_Result"))
        
        with open('cleared_wildcard') as f , open('sublister_result',"w") as out:
            for line in f:
                domain=line.strip()
                if not domain:
                    continue
                
                sublister = subprocess.run(
                    [
                        'sublist3r', '-d', domain,'--no-color','-t', str(time_out)
                    ],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
                out.write(f"{sublister.stdout}")
            print(green("[+] sublist3r Finished 100%"))

        with open('cleared_wildcard') as f ,  open('assetfinder_result', 'a') as out :
            assetfinder = subprocess.run(
                ['assetfinder'],
            stdin=f,
            stdout=out,
            text=True,)
            if verbose != True:
                print(assetfinder.stdout)
                print(assetfinder.stderr)
        if assetfinder.returncode == 0:
            print(green("[+] assetfinder finished 100% \n[+] assetfinder result saved as assetfinder_result"))
    except KeyboardInterrupt:
        print_banner(isActive=False)
    except FileNotFoundError:
        print(red(f"[-] File {wildcard_file} not Found"))
        exit(1)

def enumeration_result_file():
    try:
        global dir_name
        """ Create File Contain Enumeration Result """
        dir_name="report"
        current_dir=os.getcwd()
        try:
            os.mkdir(f"{current_dir}/{dir_name}",)
        except FileExistsError: 
            time=datetime.now()
            split_time=str(time).split(" ")[1]
            dir_name=f"report_{split_time}"
            os.mkdir(dir_name)
        with open("sublister_result","r") as sublist3r , open('sublist3r_Result',"a") as result:
            lines=sublist3r.readlines()
            for line in lines:
                if re.match(r"\W+",line):
                    continue
                else:
                    result.write(line)
        os.remove('sublister_result')    
        print(green("[+] Created Clean sublist3r File and saved as sublist3r_result"))
        created_file=['subFinder_Result','sublist3r_Result','assetfinder_result'] 
        for file in created_file:
            with open(file,"r") as fe :
                file_content=fe.read()
                removed_duplicates=subprocess.run(
                    ["anew",f'{dir_name}/clean_subdomain'],input=file_content,text=True,stdout=subprocess.DEVNULL)
        if removed_duplicates.returncode == 0:
            print(green("[+] subdomains duplicates removed sucessfully - result saved as clean_subdomain"))
        else:
            print(red("removing duplicates failed "))
    except FileNotFoundError:
        print(red('[-] Error: File not found - you may delete an essential file/s'))
        exit(1)


def Run_HTTPX(rate_limit=5,threads=40,verbose=False):
    try:
        banner = deco("HTTPX Filter", font="slant")
        Phase_banner(banner)
        print(green("[+] Running HTTPX"))
        cmd=['httpx','-l',f'{dir_name}/clean_subdomain','-rl',f'{rate_limit}','--status-code','--title','-td','-o',f'{dir_name}/HTTPX_result']
        if verbose != False:
            httpx=subprocess.run(cmd,text=True)
        else:
            httpx = subprocess.run(
        cmd,
        stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        text=True)
        if httpx.returncode ==0:
            print(green("[+] HTTPX Finished 100%"))
            # Get HTTP result file to exfilltrate Active Target
            filter_HTTPX_file_content=open(f"{dir_name}/HTTPX_result","r")
            # Create active target file
            with open(f"{dir_name}/active_targets","w") as file:
                for i in filter_HTTPX_file_content:
                    # Get status code 
                    get_status=i.split()[1]
                    # extract the status code value 
                    match = re.match(r"\[(\d{3})\]", get_status)
                    if not match:
                        continue
                    status_code=int(match.group(1))
                    if 200 <= status_code < 300:
                        file.write(f"{i.split()[0]}\n")
            # Filter HTTP result from duplicates
            with open(f'{dir_name}/active_targets','r')as fe:
                cleared_Active_targets=fe.read()
                # Create New file Contain Active Target without duplicates
            anew= subprocess.run(
                ['anew',f'{dir_name}/Active_Target'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,input=cleared_Active_targets)
            if anew.returncode == 0:
                print(green("[+] Active Target Saved as Active_Target"))
                # Remove old file that contain duplicates
            os.remove(f"{dir_name}/active_targets")
    except FileNotFoundError:
        print(red("[-] Unexpected Error happen - File/s not Found"))
        exit(1)


def crawling(rate_limit=5,timeout=15,threads=50,verbose=False):
    banner=deco("Crawling",font="slant")
    Phase_banner(banner)
    print(blue("[-] Katana\n[-] gospider\n[-] mantra\n[-] magic-extractor\n"))
    try:
        katana_command=['katana','-u',f'{dir_name}/Active_Target','-kf','all','-rl',f'{str(rate_limit)}','-o',f'{dir_name}/katana_result']
        if Verbose_mode == False:
            run_katana=subprocess.run(katana_command,text=True,stdout=subprocess.PIPE)
        else: 
            run_katana=subprocess.run(katana_command,text=True)
        if run_katana.returncode ==0:
            print(green("[+] Katana finished 100%"))
        else:
            print(red("[-] Failed to tun katana"))
        gospider_command=['gospider','-S',f'{dir_name}/katana_result','--timeout',str(timeout),'--sitemap','--robots','-c',str(rate_limit),'--threads',str(threads),'-o',f'{dir_name}/GoSpider_Report']
        if Verbose_mode == False:
            rungospider_command=subprocess.run(gospider_command,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        else:
            rungospider_command=subprocess.run(gospider_command,text=True)
        if rungospider_command.returncode == 0:
            print(green("[+] gospider finished 100%"))
        else:
            print(red("[-] Failed to run gospider"))
        directory_path=Path(f'{dir_name}/GoSpider_Report') 
        goSpider_Files=[p for p in directory_path.iterdir() if p.is_file()]
        unique_url= set()
        for goSpider_File in goSpider_Files:
            with open(goSpider_File,"r") as fe:
                for line in fe:
                    line=line.strip()
                    url=re.search(r"https?://[^\s\"'>]+",line)
                    if url:
                        unique_url.add(url.group())
        with open(f'{dir_name}/cleared_goSpider',"a",encoding="utf-8") as cleared:
            for i in unique_url:
                cleared.write(f'{i}\n')
        print(green("[+] Cealn gospidr result created"))
        # Extract important urls like js files - robots.txt - xml - admin panles - apis\
        js_unique=set()
        txt_files=set()
        misce_files=set()
        with open(f"{dir_name}/cleared_goSpider","r")  as go_r :
            go_lines=go_r.readlines()
            for i in go_lines:
                i=i.strip()

                if i.endswith(".js"): # extract js urls from gospider
                    js_unique.add(i)
                elif i.endswith(".txt"):
                    txt_files.add(i)
                elif i.endswith(".zip"):
                    misce_files.add(i)
                elif "admin" in i:
                    misce_files.add(i)
                elif "/api" in i:
                    misce_files.add(i)
        with open(f"{dir_name}/katana_result") as kr:
            k_lines=kr.readlines()
            for i in k_lines:
                i=i.lower().strip()
                if i.endswith("js"): # Extract js urls from katana result
                    js_unique.add(i)
                elif i.endswith("txt"):
                    txt_files.add(i)
                elif i.endswith("zip"):
                    misce_files.add(i)
                elif "admin" in i:
                    misce_files.add(i)
                elif "/api" in i or i.endswith(".git") or i.endswith(".php~") or i.endswith(".old") or i.endswith(".exe") or i.endswith(".tar") or i.endswith(".deb") or i.endswith(".gz") or i.endswith(".bak") or i.startswith(".sql") or i.endswith(".xz") or i.endswith(".tmp") or i.endswith("db") or i.endswith("zip") or i.endswith(".xml"):
                    misce_files.add(i)
        with open(f"{dir_name}/js_files","a") as result:
            for js in js_unique:
                result.write(f"{js}\n")
        if txt_files or misce_files or misce_files:
            print(green("[+] Extracted js urls\n[+] Extracted Misc urls"))
            with open(f"{dir_name}/misce", "a") as misc:
                for s in (txt_files,misce_files):
                    for item in sorted(s):
                        misc.write(f"{item}\n")
                print(green("[+] mantra running"))
        with open(f"{dir_name}/js_files","r") as js_fi , open(f"{dir_name}/mantra_result","a") as man_rst:
            lines=js_fi.read()
            valid_js=False
            for i in lines.splitlines(): # check from js files - must not empty and contain at least 1 file
                if i.endswith(".js"):
                    valid_js=True
                    break
            if valid_js:
                mantra_command=subprocess.run(["mantra"],input=lines,stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
                man_rst.write(mantra_command.stdout)
                if mantra_command.returncode == 0 :
                    print(green("[+] mantra finished 100%"))
                else:
                    print(red("[-] Failed to run mantra"))
                    print(mantra_command.stderr)
        if verbose == False:
            magci_extractor=subprocess.run([
            'magic-extractor',
            '-l',
            f'{dir_name}/cleared_goSpider',
            '--delay','3',
            '-o',f'{dir_name}/inputs_1'],
            stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
            magci_extractor2=subprocess.run([
            'magic-extractor',
            '-l',
            f'{dir_name}/cleared_goSpider',
            '--delay','3',
            '-o',f'{dir_name}/inputs_2'],
            stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
            magci_extractor=subprocess.run([
            'magic-extractor',
            '-l',
            f'{dir_name}/cleared_goSpider',
            '--delay','3',
            '-o',f'{dir_name}/inputs_1'],
            stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
            magci_extractor2=subprocess.run([
            'magic-extractor',
            '-l',
            f'{dir_name}/cleared_goSpider',
            '--delay','3',
            '-o',f'{dir_name}/inputs_2'],
            stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        else:
            magci_extractor=subprocess.run([
            'magic-extractor',
            '-l',
            f'{dir_name}/cleared_goSpider',
            '--delay','3',
            '-o',f'{dir_name}/inputs_1'],text=True)
            magci_extractor2=subprocess.run([
            'magic-extractor',
            '-l',
            f'{dir_name}/cleared_goSpider',
            '--delay','3',
            '-o',f'{dir_name}/inputs_2'],text=True)

        if magci_extractor2.returncode == 0 :
            print(green("[+] magic-extractor finished 100% | extracted all inputs & forms and saved result as inputs"))
        else:
            print(red(f"[-] Failed to run magic-extractor\n{magci_extractor.stderr}"))
        
    except FileNotFoundError:
        print(red("Missing important files"))
    except KeyboardInterrupt:
        print_banner(isActive=False)



def infromation_gathering(verbose=False):
    try:
        banner = deco("Information Gathering", font="slant")
        Phase_banner(banner)
        print(blue("[-] arjun\n[-] pagodo"))
        with open('cleared_wildcard',"r") as wf:
            lines=wf.readlines()
            for i in lines:
                if verbose == False:
                    pagodo=subprocess.run([
                'pagodo','-d',i,'-i','40','-x','60','-s',f'{dir_name}/dork_result','-g','test_dork' # change this path to the real path
            ],stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
                    pagodo=subprocess.run([
                'pagodo','-d',i,'-i','40','-x','60','-s',f'{dir_name}/dork_result','-g','test_dork' # change this path to the real path
            ],stderr=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
                else :
                    pagodo=subprocess.run([
                'pagodo','-d',i,'-i','40','-x','60','-s',f'{dir_name}/dork_result','-g','test_dork' # change this path to the real path
            ],text=True)
                if pagodo.returncode !=0:
                    print(red(f'[-] Error happen during running pagodo {pagodo.stderr}'))
            if pagodo.returncode == 0:
                print(green('[+] pagodo finished 100% | result saved as dork_result'))
        if verbose == False:
            arjun=subprocess.run(['arjun','-t','15','-d','4','-i',f'{dir_name}/cleared_goSpider','-oT',f'{dir_name}arjun_resul1'],text=True,
                            stderr=subprocess.PIPE,stdout=subprocess.PIPE)
        else:
            arjun=subprocess.run(['arjun','-t','15','-d','4','-i',f'{dir_name}/cleared_goSpider','-oT',f'{dir_name}arjun_resul1'],text=True)
        if arjun.returncode !=0:
            print(red(f'Error Happen during run arjun\n{arjun.stderr}'))
        else:
            print(green(f'arjun finished 100% | result saved as arjun_result1'))
        if verbose == False:
            arjun2=subprocess.run(['arjun','-t','15','-d','4','-i',f'{dir_name}/katana_result','-oT',f'{dir_name}arjun_result2'],text=True,
                            stderr=subprocess.PIPE,stdout=subprocess.PIPE)
        else: 
            arjun2=subprocess.run(['arjun','-t','15','-d','4','-i',f'{dir_name}/katana_result','-oT',f'{dir_name}arjun_result2'],text=True)
        if arjun2.returncode !=0:
            print(red(f'Error Happen during run arjun\n{arjun2.stderr}'))
        else:
            print(green(f'[+] arjun finished 100% | result saved as arjun_result2'))
    except FileNotFoundError as e :
        print(red(f"Missing important File/s\n{e}"))
        print_banner(isActive=False)
        exit()
    except KeyboardInterrupt:
        print_banner(isActive=False)


def Vulnerability_assesment(rate_limit=15,verbose=False,Timeout=10,level=1,risk=1,tamper="least"):
    Phase_banner(deco("Vulnerability assesment"))
    def open_redirect():
        print(green("[+]open redirect scan\n[+] SSRF scan"))
        suspicious=0
        with open(f'report/inputs_1',"r") as fe , open(f'report/Open_redirect_result',"a") as open_result:
            lines = fe.readlines()
            for i in lines:
                i=i.strip()
                try:
                    url=i.split(" ")[0]
                    input_name=i.split(" ")[1]
                    input_value=i.split(" ")[2]
                except IndexError:
                    continue
                if input_name == "empty_name":
                    continue
                if input_name and input_value != "empty_value":
                    if "http" in input_value  or "/" in input_value:
                        param={input_name:"http://evil.com"}
                        get = requests.get(url,params=param,allow_redirects=False)
                        location_header=get.headers.get("Location")
                        if location_header and "http://evil.com" in location_header:
                            print(green(f"[+] open redirect found in parameter {input_name}\nurl {url}"))
                            open_result.write(url+" :"+input_name+" :"+url+"\n")
                            suspicious+=1
                        elif b"evil.com" in get.content:
                            print(blue(f"[+] Potentially open redirect due to reflected evil.com in response with parameter {input_name}\nurl {url}"))
                            open_result.write(url+" :"+input_name+" :"+url+"\n")
                            suspicious+=1
                        else:
                            post = requests.post(url,data=param,allow_redirects=False)
                            location_header_via_post= post.headers.get("Location")
                            if location_header_via_post:
                                if "evil.com" in location_header_via_post:
                                    print(green(f"[+] open redirect found with input: {input_name}\nurl {url}"))
                                    open_result.write(url+" :"+input_name+" :"+url+"\n")
                                    suspicious+=1
                            elif b"evil.com" in post.content:
                                print(blue(f"[+] Potentially open redirect due to reflected evil.com in response with parameter {input_name}\nurl {url}"))
                                suspicious+=1
                                open_result.write(url+" :"+input_name+" :"+url)
        if suspicious == 0:
            print(red('[-] Cannot dedect any open redirection misconfiguration'))
        else:
            print(green('[+] suspicious behavior dedected may lead to open redirect or SSRF | result saved as Open_redirect_result '))
    def IDOR_Dedection():
        print(green("[+] IDOR detection\n [!] Please Note That this Type of scan can be result in False Positive as will as this type of scan search for specific word like userid , recipentto , ...ETC "))
        with open (f'report/inputs_2',"r") as inp2 , open(f'report/inputs_1',"r") as inp1 , open("frame_work_wordlist","r") as wd , open(f'report/IDOR_SCAN',"a") as result:
            lines1=inp1.readlines()
            lines2=inp2.readlines()
            wordlist=wd.readlines()
            for i  in lines1:
                try:
                    i=i.strip()
                    url= i.split(" ")[0]
                    input_name = i.split(" ")[1]
                    input_value = i.split(" ")[2]
                except IndexError:
                    continue
                for w in wordlist:
                    w=w.strip()
                    if w in input_name:
                        print(blue(f"[+] suspicious input name: {input_name} Found in {url}"))
                        result.write("#"*60+"\n"+url+"\n"+"[+] "+input_name+"\n"+"[+]"+input_value+"#"*60)
                    elif w in input_value:
                        print(blue(f"[+] suspicious input value: {input_value} Found in {url}"))
                        result.write("#"*60+"\n"+url+"\n"+"[+] "+input_name+"\n"+"[+]"+input_value+"#"*60)
            for i2 in lines2:
                i2=i2.strip()
                try:
                    url2=i2.split(" ")[0]
                    input_name2=i2.split(" ")[1]
                    input_value2=i2.split(" ")[2]
                except IndexError: 
                    continue
                for w in wordlist:
                    w=w.strip()
                    if w in input_name2:
                        print(blue(f"[+] suspicious input name: {input_name2} Found in {url2}"))
                        result.write("#"*60+"\n"+url2+"\n"+"[+] "+input_name2+"\n"+"[+]"+input_value2+"#"*60)
                    elif w in input_value2:
                        print(blue(f"[+] suspicious input value: {input_value2} Found in {url2}"))
                        result.write("#"*60+"\n"+url2+"\n"+"[+] "+input_name2+"\n"+"[+]"+input_value2+"#"*60)
        with open(f"report/katana_result","r") as kr , open("frame_work_wordlist","r")as wd , open(f'report/IDOR_SCAN',"a") as rslt:
            lines=kr.readlines()
            wordlist=wd.readlines()
            for i in lines:
                for w in wordlist:
                    i=i.strip()
                    w=w.strip()
                    if w in i:
                        print(green(f"suspicious Word Found {green(w)} in {blue(i)}"))
                        rslt.write("#"*60+"\n"+i+"\n"+"[+] "+w+"\n"+"#"*60)
    def Run_nuclie():
        print(green("[+] nuclei Running"))
        try:
            with open(f"report/inputs_1","r") as inp1, open(f"report/inputs_2") as inp2 , open(f"report/Site_contains_inputs","a") as result: 
                file1_lines=inp1.readlines()
                file2_lines=inp2.readlines()
                for i in file1_lines:
                    i=i.strip()
                    url=i.split(" ")[0]
                    if url.endswith(":"):
                        url=url.replace(":","")
                    result.write(f"{url}\n")
                for i2 in file2_lines:
                    i2=i2.strip()
                    url2=i2.split(" ")[0]
                    if url2.endswith(":"):
                        url2=url2.replace(":","")
                    result.write(f"{url2}\n")
            nuclie=['nuclei','-l',f'report/Site_contains_inputs','-rate-limit',str(rate_limit),'-timeout',str(Timeout),'-retries','2','-o','report/nuclei_result']
            if verbose != False:
                run_command=subprocess.run(nuclie,text=True)
            else:
                run_command=subprocess.run(nuclie,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            if run_command.returncode == 0 :
                print(green("[+] Nuclei Finished"))

        except FileNotFoundError as e:
            print(red(f"Missig essential Files {e}"))
            exit()
        except KeyboardInterrupt:
            print_banner(isActive=False)
            print(red("You Terminate Your Work :("))
            exit()
    def Run_sqlmap():
        try:
            os.makedirs("sqlmap_report", exist_ok=True)
            with open("report/katana_result", "r") as fe:
                for i in fe:
                    i = i.strip()

                    if not i.startswith(("http://", "https://")):
                        continue

                    sqlmap_cmd = [
                        "sqlmap",
                        "-u", i,
                        "--dbs",
                        "--level", str(level),
                        "--risk", str(risk),
                        "--parse-errors",
                        "--output-dir=sqlmap_report",
                        "--batch"
                    ]

                    if tamper:
                        sqlmap_cmd.append(f"--tamper={tamper}")

                    if verbose:
                        subprocess.run(sqlmap_cmd, text=True)
                    else:
                        runSql = subprocess.run(
                            sqlmap_cmd,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            text=True
                        )
                        print(runSql.stdout)
                        print(runSql.stderr)
            sqlmap_cmd = [
                "sqlmap",
                "-u", i,
                "--dbs",
                "--level", str(level),
                "--risk", str(risk),
                "--parse-errors",
                "--output-dir=sqlmap_report",
                "--batch",
                "--forms"
            ]
            with open('report/inputs_1') as fe , open("sqlmap_report/Form_scan","a") as rst:
                lines= fe.readlines()
                for i in lines:
                    i=i.strip()
                    url=i.split(" ")[0]
                    r=requests.get(url)
                    if r.status_code not in range(200,399):
                        continue
                    if tamper:
                        sqlmap_cmd.append(f"--tamper={tamper}")
                    if verbose:
                        subprocess.run(sqlmap_cmd, text=True)
                    else:
                        runSql = subprocess.run(
                            sqlmap_cmd,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            text=True
                        )
                        rst.write(f"{runSql.stdout}\n")
                        rst.write(f"{runSql.stderr}\n")
        except FileNotFoundError as e:
            print_banner(isActive=False)
            print(red(f"[-] Missing Important File {e}"))
        except KeyboardInterrupt:
            print_banner(isActive=False)
            print(red("framework terminated :("))
    def dalfox():
        try:
            print(green("[+] dalfox Running"))
            os.makedirs("dalfox",exist_ok=True)
            dalfox_reflect=['dalfox','file','report/katana_result','report/katana_result','--delay','3','--waf-evasion']
            dalfox_dom=['dalfox','file','report/katana_result','--delay','3','--deep-domxss','--waf-evasion']
            with open('report/inputs_1',"r") as inpt1 , open('report/inputs_2',"r") as inp2 ,open('report/all_inputs',"a") as all:
                lines1=inpt1.readlines()
                lines2=inp2.readlines()
                unique_result=set()
                for i in lines1:
                    i=i.strip()
                    try:
                        url=i.split(" ")[0]
                        param=i.split(" ")[1]
                        mixed=url+" "+"-d"+" "+param
                        unique_result.add(mixed)
                    except IndexError:
                        continue
                for i2 in lines2:
                    i2=i2.strip()
                    try:
                        url2=i2.split(" ")[0]
                        param2=i2.split(" ")[1]
                        mixed2=url2+" "+"-d"+" "+param2
                        unique_result.add(mixed2)
                    except IndexError:
                        continue
                for i3 in unique_result:
                    i3=str(i3)
                    i3=i3.rstrip(":")
                    all.write(f"{i3}\n")
                if verbose:
                    run_dalfox=subprocess.run(dalfox_reflect,text=True)
                    run_dalfox=subprocess.run(dalfox_dom,text=True,stdout=subprocess.PIPE)
                else:
                    run_dalfox2=subprocess.run(dalfox_reflect,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
                    run_dalfox3=subprocess.run(dalfox_dom,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
                    with open("dalfox/reflected_scan","a") as rf:
                        rf.write(f"{run_dalfox2.stdout}\n")
                        rf.write(f"{run_dalfox2.stderr}\n")
                    with open("dalfox/Dom_scan","a") as do:
                        do.write(f"{run_dalfox3.stdout}\n")
                        do.write(f"{run_dalfox3.stderr}\n")
                    
                with open("report/all_inputs","r")as ain ,open("dalfox/Stored XSS result","a") as rslt:
                    lines=ain.readlines()
                    for line in lines:
                        line=line.strip()
                        if verbose:
                            run=subprocess.run([
                                'dalfox',
                                'url',
                                line,
                                '-o',
                                'dalfox/Stored-XSS-result.txt'
                            ],text=True)
                        else:
                            run=subprocess.run([
                                'dalfox',
                                'url',
                                f'{line}=FUZZ',
                            ],text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
                            rslt.write(f"{run.stdout}\n")
                            rslt.write(f"{run.stderr}\n")

        except KeyboardInterrupt:
            print_banner(isActive=False)
            print(red("[-] Framework terminated :("))
    # open_redirect()
    # IDOR_Dedection()
    # Run_nuclie()
    # Run_sqlmap()
    dalfox()


if __name__ =="__main__":
    # subdomain_enumeration(wildcard_file,verbose=True if Verbose_mode else False)
    # enumeration_result_file()
    # Run_HTTPX(Rate,threads,verbose= True if Verbose_mode else False)
    # crawling(Rate,time_out,threads,verbose=True if Verbose_mode else False)
    # infromation_gathering(verbose=True if Verbose_mode else False)
    Vulnerability_assesment(Rate,verbose=True if Verbose_mode else False,tamper=tamper)

