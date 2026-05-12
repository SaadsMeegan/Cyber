import sys
import os
import colorama
from colorama import Fore, Style

colorama.init(autoreset=True)


def game_header(name, score) -> int:
    header_text = f"{name:<30}{score:>30}"
    
    # Calculate length and create the bar
    bar = "=" * len(header_text)
    
    print(header_text)
    print(bar)
    if name == 1:
        return 1
    elif name == 2:
        return 2
    elif name == 3:
        return 3
    elif name == 4:
        return 4
    elif name == 5:
        return 5
    elif name == 6:
        return 6
    elif name == 7:
        return 7
    elif name == 8:
        return 8    
    
# he's a free loader function
def add_question_depedent(dict, q_index, game_id, header_score) -> int:
    score = 0
    # gather scores
    # update header
    os.system("cls")
    game_header(game_id, header_score)
    # question x
    print(dict[q_index][0])
    # your input
    your_answer = input("Enter Answer (1-4): ")
    convert_answer_type = int(your_answer)
    # check answer
    if convert_answer_type == dict[q_index][1]:
        score+=1  # increment score
        print("That is correct my guy!")                               
    else:
        score+=0
        print("That is incorrect!") 
    return score

def load_questions(selected_questions) -> None:
    # this is for your mom, trivia phishing mode
    if selected_questions == 0:
        q1 = f"""
Question 1) Which of the following answers is an example of a
Vishing attack?

Select one of the following options:
    1 -> Receiving a text message claiming your bank
         account is locked with a link to "verify."
    2 -> Getting a phone call from "Insurance Admin" 
         asking for credit card info over the phone.
    3 -> Finding a USB drive in the parking lot and 
         plugging it in to find the owner.
    4 -> An email from a manager asking you to 
         download a malicious "Project Schedule."
"""

        q2 = """
Question 2) An employee receives a text stating: 'Package delivery
failed. Click here to reschedule.' What is this?

Select one of the following options:
    1 -> Spear Phishing
    2 -> Vishing
    3 -> Smishing
    4 -> Whaling
"""

        q3 = """
Question 3) What is the best definition of 'Tailgating' in a 
physical security context?

Select one of the following options:
    1 -> Following a coworker's car too closely.
    2 -> An unauthorized person following someone 
         into a secure area without a badge scan.
    3 -> Sending a follow-up email to a victim.
    4 -> Checking a screen over someone's shoulder.
"""

        q4 = """
Question 4) What is the primary difference between Phishing 
and Spear Phishing?

Select one of the following options:
    1 -> Phishing is phone-based; Spear is email.
    2 -> Phishing uses links; Spear uses files.
    3 -> Spear Phishing is a targeted attack 
         directed at a specific individual.
    4 -> There is no difference between them.
"""

        q5 = """
Question 5) You see an email from 'IT-Dept' using the domain 
@company-update.org instead of @company.com. This is:

Select one of the following options:
    1 -> Domain Squatting / Typosquatting
    2 -> Vishing
    3 -> Multi-Factor Authentication
    4 -> Encryption
"""

        q6 = """
Question 6) What should you do if you get a suspicious email 
from a known contact that seems out of character?

Select one of the following options:
    1 -> Reply to the email and ask if they sent it.
    2 -> Call the person on a trusted phone number 
         to verify the request.
    3 -> Click the link just to see where it goes.
    4 -> Forward the email to your whole team.
"""

        q7 = """
Question 7) A caller pretending to be 'Help Desk' asks you to 
install a tool to 'fix a virus.' This is:

Select one of the following options:
    1 -> Pretexting
    2 -> Baiting
    3 -> Whaling
    4 -> Smishing
"""

        q8 = """
Question 8) A 'Whaling' attack is a type of phishing that 
specifically targets which group?

Select one of the following options:
    1 -> New employees who are in training.
    2 -> The IT department exclusively.
    3 -> Senior executives like the CEO or CFO.
    4 -> Former employees of the company.
"""

        q9 = """
Question 9) What is the main goal of a 'Business Email 
Compromise' (BEC) attack?

Select one of the following options:
    1 -> To trick an employee into making an 
         unauthorized wire transfer.
    2 -> To crash the company's website.
    3 -> To physically break into the office.
    4 -> To install crypto-mining software.
"""

        q10 = """
Question 10) If caller ID says 'Internal IT' and they ask for 
your password, should you trust it?

Select one of the following options:
    1 -> Yes, Caller ID proves the origin.
    2 -> No, legitimate IT will never ask for 
         your password over the phone.
    3 -> Yes, but only if they have your ID number.
    4 -> Yes, if they sound professional.
"""
        
        
        # x = question string, answer int, score int
        questions = {
            "q1": [q1, 2, 0],
            "q2": [q2, 3, 0],
            "q3": [q3, 3, 0],
            "q4": [q4, 3, 0],
            "q5": [q5, 1, 0],
            "q6": [q6, 2, 0],
            "q7": [q7, 1, 0],
            "q8": [q8, 3, 0],
            "q9": [q9, 1, 0],
            "q10": [q10, 2, 0]
        }
        
        game_id = "Malware"
        total_score = 0
        
        q1 = """
Question 1) What is the primary objective of a Ransomware attack?

Select one of the following options:
    1 -> To steal your CPU power to mine cryptocurrency.
    2 -> To encrypt your data and demand a fee for the decryption key.
    3 -> To redirect your web traffic to advertisement sites.
    4 -> To monitor your webcam and microphone for spying.
"""

        q2 = """
Question 2) What is the difference between 'Locker' and 'Crypto' Ransomware?

Select one of the following options:
    1 -> Locker locks the OS; Crypto encrypts specific files/folders.
    2 -> Locker is for mobile phones; Crypto is for desktop PCs only.
    3 -> Locker deletes files; Crypto just hides them from view.
    4 -> There is no functional difference between the two types.
"""

        q3 = """
Question 3) What is 'Double Extortion' in a modern ransomware attack?

Select one of the following options:
    1 -> Charging the victim twice the original price.
    2 -> Attacking the same company two years in a row.
    3 -> Encrypting data AND threatening to leak it publicly.
    4 -> Requiring payment in two different cryptocurrencies.
"""

        q4 = """
Question 4) Which of these is considered the 'Gold Standard' for 
protecting against Ransomware data loss?

Select one of the following options:
    1 -> Using a very long Windows login password.
    2 -> Keeping your monitor turned off when not in use.
    3 -> Maintaining frequent, offline, and immutable backups.
    4 -> Installing three different antivirus programs at once.
"""

        q5 = """
Question 5) What does 'RaaS' stand for in the cybercrime world?

Select one of the following options:
    1 -> Recovery as a Solution
    2 -> Ransomware as a Service
    3 -> Remote Access and Security
    4 -> Redundant Array of Anonymous Servers
"""

        q6 = """
Question 6) Why do attackers prefer Bitcoin or Monero for ransom payments?

Select one of the following options:
    1 -> Because these currencies are more stable than the Dollar.
    2 -> Because bank transfers are blocked on weekends.
    3 -> Because they provide anonymity and bypass traditional banking.
    4 -> Because they want to help victims learn about blockchain.
"""

        q7 = """
Question 7) You find a file named 'DECRYPT_INSTRUCTIONS.txt' in every 
folder. What does this indicate?

Select one of the following options:
    1 -> A successful system optimization has finished.
    2 -> Your computer has been fully encrypted by ransomware.
    3 -> Windows has installed a new help documentation update.
    4 -> Your antivirus has successfully quarantined a virus.
"""

        q8 = """
Question 8) What is 'Wormable' ransomware (like WannaCry)?

Select one of the following options:
    1 -> It only affects computers used for biological research.
    2 -> It can spread itself across a network without human interaction.
    3 -> It requires a physical USB drive to move between PCs.
    4 -> It deletes itself after 24 hours to avoid detection.
"""

        q9 = """
Question 9) Why do security experts advise AGAINST paying the ransom?

Select one of the following options:
    1 -> There is no guarantee the criminals will provide a working key.
    2 -> It marks your company as a 'payer,' leading to more attacks.
    3 -> It provides funding for more advanced criminal operations.
    4 -> All of the above.
"""

        q10 = """
Question 10) What should be your FIRST step if you suspect 
ransomware is actively encrypting your computer?

Select one of the following options:
    1 -> Immediately shut down or disconnect the PC from the network.
    2 -> Pay the ransom as quickly as possible to save the files.
    3 -> Run a disk defragmenter to reorganize the data.
    4 -> Email the hackers to ask for a discount.
""" 
        
 
        os.system("cls")
        # total_score = 0 
    elif selected_questions == 1:
        q1 = """
Question 1) Which of the following answers is an example of a
Vishing attack?

Select one of the following options:
    1 -> Receiving a text message claiming your bank
         account is locked with a link to "verify."
    2 -> Getting a phone call from "Insurance Admin" 
         asking for credit card info over the phone.
    3 -> Finding a USB drive in the parking lot and 
         plugging it in to find the owner.
    4 -> An email from a manager asking you to 
         download a malicious "Project Schedule."
"""

        q2 = """
Question 2) An employee receives a text stating: 'Package delivery
failed. Click here to reschedule.' What is this?

Select one of the following options:
    1 -> Spear Phishing
    2 -> Vishing
    3 -> Smishing
    4 -> Whaling
"""

        q3 = """
Question 3) What is the best definition of 'Tailgating' in a 
physical security context?

Select one of the following options:
    1 -> Following a coworker's car too closely.
    2 -> An unauthorized person following someone 
         into a secure area without a badge scan.
    3 -> Sending a follow-up email to a victim.
    4 -> Checking a screen over someone's shoulder.
"""

        q4 = """
Question 4) What is the primary difference between Phishing 
and Spear Phishing?

Select one of the following options:
    1 -> Phishing is phone-based; Spear is email.
    2 -> Phishing uses links; Spear uses files.
    3 -> Spear Phishing is a targeted attack 
         directed at a specific individual.
    4 -> There is no difference between them.
"""

        q5 = """
Question 5) You see an email from 'IT-Dept' using the domain 
@company-update.org instead of @company.com. This is:

Select one of the following options:
    1 -> Domain Squatting / Typosquatting
    2 -> Vishing
    3 -> Multi-Factor Authentication
    4 -> Encryption
"""

        q6 = """
Question 6) What should you do if you get a suspicious email 
from a known contact that seems out of character?

Select one of the following options:
    1 -> Reply to the email and ask if they sent it.
    2 -> Call the person on a trusted phone number 
         to verify the request.
    3 -> Click the link just to see where it goes.
    4 -> Forward the email to your whole team.
"""

        q7 = """
Question 7) A caller pretending to be 'Help Desk' asks you to 
install a tool to 'fix a virus.' This is:

Select one of the following options:
    1 -> Pretexting
    2 -> Baiting
    3 -> Whaling
    4 -> Smishing
"""

        q8 = """
Question 8) A 'Whaling' attack is a type of phishing that 
specifically targets which group?

Select one of the following options:
    1 -> New employees who are in training.
    2 -> The IT department exclusively.
    3 -> Senior executives like the CEO or CFO.
    4 -> Former employees of the company.
"""

        q9 = """
Question 9) What is the main goal of a 'Business Email 
Compromise' (BEC) attack?

Select one of the following options:
    1 -> To trick an employee into making an 
         unauthorized wire transfer.
    2 -> To crash the company's website.
    3 -> To physically break into the office.
    4 -> To install crypto-mining software.
"""

        q10 = """
Question 10) If caller ID says 'Internal IT' and they ask for 
your password, should you trust it?

Select one of the following options:
    1 -> Yes, Caller ID proves the origin.
    2 -> No, legitimate IT will never ask for 
         your password over the phone.
    3 -> Yes, but only if they have your ID number.
    4 -> Yes, if they sound professional.
"""
# x = question string, answer int, score int
        questions = {
            "q1": [q1, 2, 0],
            "q2": [q2, 3, 0],
            "q3": [q3, 2, 0],
            "q4": [q4, 3, 0],
            "q5": [q5, 1, 0],
            "q6": [q6, 2, 0],
            "q7": [q7, 1, 0],
            "q8": [q8, 3, 0],
            "q9": [q9, 1, 0],
            "q10": [q10, 2, 0]
        }

        game_id = "malware"
        total_score = 0
    
    elif selected_questions == 2:
        q1 = """
Question 1) What is the primary goal of a typical Ransomware attack?

Select one of the following options:
    1 -> To use the victim's computer to mine Bitcoin.
    2 -> To redirect web traffic to a competitor's site.
    3 -> To encrypt a victim's files and demand payment 
         for the decryption key.
    4 -> To steal login credentials for social media.
"""

        q2 = """
Question 2) In the context of ransomware, what does 'Double 
Exfiltration' (or Double Extortion) refer to?

Select one of the following options:
    1 -> Stealing sensitive data before encrypting it 
         to threaten a public leak.
    2 -> Encrypting the same file two times.
    3 -> Attacking both a laptop and a phone at once.
    4 -> Asking for payment in two different currencies.
"""

        q3 = """
Question 3) Which of these is considered the most effective 
defense against losing data to a ransomware attack?

Select one of the following options:
    1 -> Disconnecting the mouse from the computer.
    2 -> Updating your profile picture regularly.
    3 -> Paying the ransom as quickly as possible.
    4 -> Maintaining frequent, offline, and tested 
         backups of your data.
"""

        q4 = """
Question 4) What is 'Ransomware-as-a-Service' (RaaS)?

Select one of the following options:
    1 -> A government program to help victims.
    2 -> A business model where developers lease 
         ransomware tools to other criminals.
    3 -> A subscription to an antivirus software.
    4 -> A tool used by IT to recover lost passwords.
"""

        q5 = """
Question 5) If you discover your files are being encrypted by 
ransomware, what should be your first immediate action?

Select one of the following options:
    1 -> Disconnect the infected device from the 
         network and the internet.
    2 -> Email the hackers to negotiate a lower price.
    3 -> Run a disk defragmentation immediately.
    4 -> Restart the computer and log in as Admin.
"""

        q6 = """
Question 6) What is a 'Decryptor' in the context of a 
ransomware recovery?

Select one of the following options:
    1 -> A person who negotiates with cybercriminals.
    2 -> A type of virus that spreads to servers.
    3 -> A hardware device that prevents phishing.
    4 -> A software tool used to restore encrypted 
         files to their original state.
"""

        q7 = """
Question 7) Why is it generally discouraged by law enforcement 
(like the FBI) to pay the ransom?

Select one of the following options:
    1 -> Paying the ransom causes the computer to explode.
    2 -> There is no guarantee you will get your files 
         back, and it funds future criminal acts.
    3 -> It is technically impossible to pay with crypto.
    4 -> Hackers usually give the files back for free anyway.
"""

        q8 = """
Question 8) Which of the following is a common 'Initial Access' 
vector for ransomware?

Select one of the following options:
    1 -> Having too many desktop icons.
    2 -> Using a high-quality monitor.
    3 -> Exploiting an unprotected Remote Desktop 
         Protocol (RDP) port.
    4 -> Physical security guards.
"""

        q9 = """
Question 9) What is 'Wiper' malware, which is often 
disguised as ransomware?

Select one of the following options:
    1 -> Malware designed to permanently destroy data 
         with no intention of providing a key.
    2 -> Malware that cleans your browser history.
    3 -> A program that updates your drivers.
    4 -> A tool that speeds up your internet connection.
"""

        q10 = """
Question 10) Which term describes a ransomware attack that 
specifically targets an entire organization rather than 
an individual?

Select one of the following options:
    1 -> Big Game Hunting.
    2 -> Adware.
    3 -> Script Kiddie.
    4 -> Gray Hat.
"""
        questions = {
            "q1": [q1, 3, 0],
            "q2": [q2, 1, 0],
            "q3": [q3, 4, 0],
            "q4": [q4, 2, 0],
            "q5": [q5, 1, 0],
            "q6": [q6, 4, 0],
            "q7": [q7, 2, 0],
            "q8": [q8, 3, 0],
            "q9": [q9, 1, 0],
            "q10": [q10, 1, 0]
        }  
        
        game_id = "ranomware"
        total_score = 0
        
        
    elif (selected_questions == 3):
        
        # Dave's Convenience - Cyber Security Quiz
# Strictly formatted for a 60-character maximum line width

        q1 = """Question 1) You receive an email from "Sparkle-Pop
Distribution" asking you to open an attachment and
enter your store credentials to see a price list.
What should you do?

Select one of the following options:
    1 -> Open it; we need those prices immediately.
    2 -> Forward it to the owner's personal email.
    3 -> Hover over the address, notice it's
         'orders@sparkle-p0p.net', and report it.
    4 -> Reply to the email asking, "Is this real?" """

        q2 = """Question 2) Someone calls claiming to be from "Head
Office IT" and asks you to download a remote-access
tool to "patch" a glitch in your register. What is
your response?

Select one of the following options:
    1 -> Ask for name and ID, then hang up and call
         the official IT line to verify.
    2 -> Follow instructions to ensure no crash.
    3 -> Give them your login info to do it.
    4 -> Tell them to call back later. """

        q3 = """Question 3) You find a USB thumb drive on the counter
near the lottery machine with "Q4 Sales Data" written
on it. What is the safest action?

Select one of the following options:
    1 -> Plug it in to see who it belongs to.
    2 -> Put it in the "Lost and Found" bin.
    3 -> Hand it to the owner or IT without
         plugging it in.
    4 -> Try it on your personal laptop first. """

        q4 = """Question 4) A customer claims their digital coupon
isn't working and asks you to scan a QR code on their
phone to "manually verify" them. How do you handle it?

Select one of the following options:
    1 -> Scan it with your personal phone.
    2 -> Scan it with the store inventory scanner.
    3 -> Decline and ask for a physical coupon or
         the manual code number.
    4 -> Type the URL into the main computer. """

        q5 = """Question 5) It’s time to update the store’s WiFi
password. Which of the following represents the
most secure choice?

Select one of the following options:
    1 -> DavesConvenience123
    2 -> A phrase like 'Blue-Icy-Slushie-2026!'
    3 -> 12345678
    4 -> No password (to make it easy for staff). """

        q6 = """Question 6) You notice a social media post: "Win a
$500 Dave’s Gift Card! Click here!" but the store
isn't running a contest. What do you do?

Select one of the following options:
    1 -> Click it to see if it's a new promo.
    2 -> Share the post to the official page.
    3 -> Report the post as a scam and brand
         impersonation.
    4 -> Comment "I hope I win!" to help out. """

        q7 = """Question 7) A delivery driver asks you to "log in" to
his tablet using your store Google account to confirm
an address for a package. What is the risk?

Select one of the following options:
    1 -> Credential harvesting: he may be trying
         to steal your login and password.
    2 -> No risk; it's a standard procedure.
    3 -> The tablet might run out of battery.
    4 -> Using your personal email is 100% safe. """

        q8 = """Question 8) A person in a high-vis vest says they are
here to "check the router" in the back room but has
no work order. What do you do?

Select one of the following options:
    1 -> Let them in; they look official.
    2 -> Tell them to wait while you call the owner
         or provider to confirm.
    3 -> Point them to the back and keep working.
    4 -> Ask them to leave their ID at the desk. """

        q9 = """Question 9) The system is running slow at closing
time. How should you handle the daily transaction
backup?

Select one of the following options:
    1 -> Skip the backup for tonight.
    2 -> Save data to your personal cloud storage.
    3 -> Wait for the secure, authorized store
         backup to finish completely.
    4 -> Copy files to your phone via Bluetooth. """

        q10 = """Question 10) You notice a "Software Update" pop-up
on the register that has spelling errors and looks
"off." What is your best move?

Select one of the following options:
    1 -> Click "Update Now" for the morning shift.
    2 -> Shut down immediately and alert the owner.
    3 -> Click "Remind me later" and keep working.
    4 -> Unplug the computer while it's running. """
        questions = {
            "q1": [q1, 3, 0],
            "q2": [q2, 1, 0],
            "q3": [q3, 3, 0],
            "q4": [q4, 3, 0],
            "q5": [q5, 2, 0],
            "q6": [q6, 3, 0],
            "q7": [q7, 1, 0],
            "q8": [q8, 2, 0],
            "q9": [q9, 3, 0],
            "q10": [q10, 2, 0]
        }
        
        
        game_id = "Dave's Convenience"
        total_score = 0
    elif selected_questions == 4:
        q1 = """Question 1) A person claiming to be "Patient Records"
calls and asks you to verify a patient's Social Security
number over the phone. What should you do?

Select one of the following options:
    1 -> Provide it; they said they are from Records.
    2 -> Ask for their extension and call them back
         via the internal clinic directory.
    3 -> Give them the last four digits only.
    4 -> Tell them the info is on the clipboard. """

        q2 = """Question 2) You receive an email with the subject
"Urgent: Patient Lab Results" containing a .zip file.
The sender is 'labs@urgent-care-results.net'. Your move?

Select one of the following options:
    1 -> Open it immediately; patient care is at stake.
    2 -> Forward it to the attending physician.
    3 -> Verify the sender; 'care-results.net' is not
         our official domain. Report as phishing.
    4 -> Download it to a USB to check it later. """

        q3 = """Question 3) A medical device technician arrives
to "calibrate the X-ray machine" but isn't wearing a
badge and isn't on the schedule. What is the response?

Select one of the following options:
    1 -> Show them to the X-ray room and let them work.
    2 -> Ask them to wait while you verify their ID
         and work order with the Clinic Manager.
    3 -> Ask them to sign the guest book and go in.
    4 -> Tell them the machine is working fine. """

        q4 = """Question 4) You find a patient's printed chart
left in the public waiting area. What is the most
secure way to handle this?

Select one of the following options:
    1 -> Put it in the "Lost and Found" box.
    2 -> Leave it at the front desk for the patient.
    3 -> Place it in the locked PHI shredding bin
         immediately.
    4 -> Throw it in the regular trash can. """

        q5 = """Question 5) A pharmaceutical rep offers to plug
their laptop into the clinic's "Staff Only" network
to show you a new drug presentation. Is this okay?

Select one of the following options:
    1 -> Yes, as long as they have antivirus software.
    2 -> Yes, if they are only using a web browser.
    3 -> No; outside devices should never connect to
         the secure clinic network.
    4 -> Only if the doctor says it is okay. """

        q6 = """Question 6) You are stepping away from the front
desk for a quick 2-minute break. What must you do
with your computer?

Select one of the following options:
    1 -> Leave it as is; you'll be right back.
    2 -> Turn the monitor off but stay logged in.
    3 -> Lock the screen (Win+L) to ensure no one
         can view patient data.
    4 -> Ask a waiting patient to watch the desk. """

        q7 = """Question 7) An employee from a nearby clinic
messages you on Facebook asking for "the scoop" on
a local celebrity who was just treated. What do you do?

Select one of the following options:
    1 -> Tell them "off the record" since they are a peer.
    2 -> Politely decline and report the privacy
         violation to the HIPAA Compliance Officer.
    3 -> Confirm they were there but give no details.
    4 -> Tell them to check the celebrity's Instagram. """

        q8 = """Question 8) You need to send a patient's record to
a specialist. What is the most secure method?

Select one of the following options:
    1 -> Send it via standard Gmail or Yahoo mail.
    2 -> Take a photo and send it via text message.
    3 -> Use the clinic's encrypted portal or a
         secure, verified fax line.
    4 -> Post it to a shared Dropbox link. """

        q9 = """Question 9) You notice a strange "keylogger" device
plugged into the back of the reception computer. What
is the correct action?

Select one of the following options:
    1 -> Unplug it and throw it in the trash.
    2 -> Leave it alone; it's probably for IT.
    3 -> Do not touch it; alert IT and Security
         to preserve evidence of tampering.
    4 -> Try to use it on your own phone. """

        q10 = """Question 10) Which of the following is the most
HIPAA-compliant way to create a password for the
Electronic Health Record (EHR) system?

Select one of the following options:
    1 -> SamUrgentCare2026
    2 -> Your own date of birth.
    3 -> A unique passphrase like 'Green-Apples-
         Doctor-44!' that you don't share.
    4 -> The word 'Password123'. """
        questions = {
        "q1": [q1, 2, 0],
        "q2": [q2, 3, 0],
        "q3": [q3, 2, 0],
        "q4": [q4, 3, 0],
        "q5": [q5, 3, 0],
        "q6": [q6, 3, 0],
        "q7": [q7, 2, 0],
        "q8": [q8, 3, 0],
        "q9": [q9, 3, 0],
        "q10": [q10, 3, 0]
    }
        game_id = "Sam's Urgent Care"
        total_score = 0
    
    elif selected_questions == 5:
    # Mary's Hospital - Cybersecurity & Patient Privacy Quiz
    # Strictly formatted for a 60-character maximum line width
        q1 = """Question 1) You see a doctor leave their workstation
without logging out, and a patient is nearby. What is
the correct action?

Select one of the following options:
    1 -> Do nothing; it's the doctor's responsibility.
    2 -> Use the station to finish your own charting.
    3 -> Gently remind the doctor or lock the screen
         yourself (Win+L) to protect patient data.
    4 -> Turn off the monitor so the patient can't see. """

        q2 = """Question 2) A person wearing a lab coat and a fake-
looking ID badge asks you to hold the door to the
secure "Server Room." What should you do?

Select one of the following options:
    1 -> Hold the door; it's polite to help colleagues.
    2 -> Politely refuse and direct them to the security
         desk to have their badge scanned.
    3 -> Ask them for their name and let them in.
    4 -> Follow them inside to see what they are doing. """

        q3 = """Question 3) You receive an internal email asking you
to "Sync your Hospital Credentials" by clicking a link
to a site called 'marys-hosp-portal.co'. Your move?

Select one of the following options:
    1 -> Click and log in to keep your account active.
    2 -> Forward it to your personal email as a backup.
    3 -> Report the email to the IT Security Team; the
         URL is suspicious (.co instead of .org).
    4 -> Call the number in the email signature. """

        q4 = """Question 4) While cleaning a patient room, you find a
USB drive labeled "Staff Payroll." How do you handle it?

Select one of the following options:
    1 -> Plug it in to see if you got a raise.
    2 -> Leave it on the bedside table for the owner.
    3 -> Hand it directly to IT or Security without
         plugging it into any hospital computer.
    4 -> Put it in the regular lost and found bin. """

        q5 = """Question 5) A patient asks you to take a photo of
them on your personal phone to send to their family.
Is this allowed?

Select one of the following options:
    1 -> Yes, if the patient gives verbal consent.
    2 -> No; hospital policy and HIPAA strictly prohibit
         using personal devices for patient images.
    3 -> Yes, as long as no medical equipment is visible.
    4 -> Only if you delete it immediately after. """

        q6 = """Question 6) You notice a strange device attached to
the credit card reader at the hospital cafeteria.
What should you do?

Select one of the following options:
    1 -> Try to pull it off yourself.
    2 -> Stop using the machine and immediately alert
         Security about a possible "skimmer."
    3 -> Keep it quiet so you don't scare other staff.
    4 -> Pay with cash and ignore the device. """

        q7 = """Question 7) Your supervisor asks you to share your
system password so they can cover your shift while
you are at lunch. What is your response?

Select one of the following options:
    1 -> Give it to them; they are your boss.
    2 -> Write it on a sticky note under the keyboard.
    3 -> Politely decline; passwords must never be
         shared, even with management or IT.
    4 -> Change your password to 'Lunch123' and tell them. """

        q8 = """Question 8) A "Software Update" window appears on the
Life Support Monitor and looks different than usual.
What is the safest step?

Select one of the following options:
    1 -> Click "Accept" to ensure the device is current.
    2 -> Disconnect the machine from the patient first.
    3 -> Do not click anything; call Clinical Engineering
         or IT to verify the update's legitimacy.
    4 -> Restart the machine manually. """

        q9 = """Question 9) You are disposing of a patient's daily
medication schedule printed on paper. Where does it go?

Select one of the following options:
    1 -> The blue recycling bin.
    2 -> The regular trash can in the hallway.
    3 -> A designated, locked HIPAA shredding bin.
    4 -> The biohazard (red) bag. """

        q10 = """Question 10) You receive a call from "Microsoft"
saying your hospital computer has a virus and they
need remote access to fix it. Your response?

Select one of the following options:
    1 -> Give them the access code they ask for.
    2 -> Hang up; tech companies do not call users
         unsolicited to fix local hospital computers.
    3 -> Ask them to call the IT department instead.
    4 -> Follow their instructions to "clean" the PC. """

# Dictionary Mapping
        questions = {
            "q1": [q1, 3, 0],
            "q2": [q2, 2, 0],
            "q3": [q3, 3, 0],
            "q4": [q4, 3, 0],
            "q5": [q5, 2, 0],
            "q6": [q6, 2, 0],
            "q7": [q7, 3, 0],
            "q8": [q8, 3, 0],
            "q9": [q9, 3, 0],
            "q10": [q10, 2, 0]
        }
    
        game_id = "Mary's Hosptial"
        total_score = 0
        
    elif selected_questions == 6:
        # St. Paul's Mental Health - Cybersecurity & Privacy Quiz
# Strictly formatted for a 60-character maximum line width

        q1 = """Question 1) A family member calls asking to confirm if
a specific patient has been admitted. They seem very
distressed. What is your response?

Select one of the following options:
    1 -> Confirm the admission to ease their mind.
    2 -> Neither confirm nor deny; explain that you
         cannot provide any information due to privacy.
    3 -> Tell them the patient is in the dining hall.
    4 -> Transfer the call to the patient's room. """

        q2 = """Question 2) You notice a visitor taking a "selfie" in
the common area where several patients are visible in
the background. What should you do?

Select one of the following options:
    1 -> Ignore it; they are just taking a photo.
    2 -> Ask to be in the photo with them.
    3 -> Politely intervene and explain that photos
         are prohibited to protect patient anonymity.
    4 -> Wait until they post it and then report it. """

        q3 = """Question 3) An email arrives from "Facility Maint"
asking you to click a link to "Update the Ward Access
Code." The link goes to 'st-pauls-login.net'. Move?

Select one of the following options:
    1 -> Click and update the code immediately.
    2 -> Reply with the current access code.
    3 -> Report the email as phishing; legitimate
         security updates are not handled this way.
    4 -> Forward it to all staff in the facility. """

        q4 = """Question 4) You find a handwritten therapy note left
on a chair in the group room. How should you handle it?

Select one of the following options:
    1 -> Read it to see which patient it belongs to.
    2 -> Place it in the locked HIPAA shredding bin.
    3 -> Leave it where it is for the therapist.
    4 -> Pin it to the ward bulletin board. """

        q5 = """Question 5) A person in street clothes says they
are a "Peer Advocate" and asks to use your logged-in
terminal to check a patient's chart. Your response?

Select one of the following options:
    1 -> Let them use it since they are an advocate.
    2 -> Log out and tell them they must use their own
         credentials on a separate terminal.
    3 -> Stand behind them while they look at the data.
    4 -> Give them your password so they can log in. """

        q6 = """Question 6) You are disposing of a damaged patient
wristband that contains a barcode and name. Where
does it go?

Select one of the following options:
    1 -> The regular trash in the nurse's station.
    2 -> The recycling bin for plastic.
    3 -> A secure, locked PHI disposal or shredding bin.
    4 -> Give it to the patient's family as a keepsake. """

        q7 = """Question 7) Your personal phone pings with a friend
asking if a certain "high-profile" resident is at
the facility. How do you respond?

Select one of the following options:
    1 -> Confirm it but tell them to keep it secret.
    2 -> Ignore the message and do not discuss patient
         identities outside of work.
    3 -> Say "I can't tell you, but wink wink."
    4 -> Send them a copy of the daily roster. """

        q8 = """Question 8) A "System Alert" appears on the patient
monitoring screen with a phone number to call for
"Technical Support." What is the risk?

Select one of the following options:
    1 -> It is a tech support scam (vishing) trying to
         gain remote access to your network.
    2 -> It is a standard feature of the software.
    3 -> The screen is just dusty.
    4 -> You should call it to get a free upgrade. """

        q9 = """Question 9) You need to discuss a patient's case
with a doctor. Where should this conversation happen?

Select one of the following options:
    1 -> In the elevator with other visitors present.
    2 -> In the cafeteria while waiting in line.
    3 -> In a private, secure staff area or office.
    4 -> On your public Facebook wall. """

        q10 = """Question 10) Why is it dangerous to use a "Weak"
password like 'StPauls123' for the medication
dispensing system?

Select one of the following options:
    1 -> It is easy for unauthorized people to guess
         and gain access to controlled substances.
    2 -> It makes the system run slower.
    3 -> There is no danger; it's easier to remember.
    4 -> The system will automatically delete itself. """

        # Dictionary Mapping
        questions = {
            "q1": [q1, 2, 0],
            "q2": [q2, 3, 0],
            "q3": [q3, 3, 0],
            "q4": [q4, 2, 0],
            "q5": [q5, 2, 0],
            "q6": [q6, 3, 0],
            "q7": [q7, 2, 0],
            "q8": [q8, 1, 0],
            "q9": [q9, 3, 0],
            "q10": [q10, 1, 0]
        }
        
        game_id = "St Paul's Mental Health Facility"
        total_score = 0
        
        
    elif selected_questions == 7:
        # Edina Public School - Cyber Security & Student Privacy Quiz
# Strictly formatted for a 60-character maximum line width

        q1 = """Question 1) A parent calls asking for the home address
of another student in your class for a "birthday party
invite." What is the correct response?

Select one of the following options:
    1 -> Give the address to be helpful to the parent.
    2 -> Politely decline; student contact info is
         protected by privacy laws (FERPA).
    3 -> Tell them to look it up in the old yearbook.
    4 -> Give them the student's personal cell number. """

        q2 = """Question 2) You find an anonymous USB drive in the
media center labeled "Teacher Answer Keys." What
should you do?

Select one of the following options:
    1 -> Plug it in to see if the answers are real.
    2 -> Give it to a student to return to the office.
    3 -> Hand it directly to the IT department without
         plugging it into any school device.
    4 -> Leave it there for the next person to find. """

        q3 = """Question 3) You receive an email from "District IT"
asking you to "Validate your Gradebook Password" via
a link to 'edina-schools-portal.com'. Move?

Select one of the following options:
    1 -> Click the link and enter your credentials.
    2 -> Forward the email to all other teachers.
    3 -> Report as phishing; the district only uses
         official .edu or .org domains.
    4 -> Delete it and ignore the warning. """

        q4 = """Question 4) A student asks to plug their personal
gaming laptop into the school's wired "Staff" ethernet
port to "reduce lag." Is this allowed?

Select one of the following options:
    1 -> Yes, if they promise not to visit bad sites.
    2 -> No; personal devices can introduce malware to
         the secure administrative network.
    3 -> Only during the student's lunch break.
    4 -> Yes, but only for ten minutes. """

        q5 = """Question 5) You are projecting a lesson on the smart
board and need to check your email. What is the
safest way to do this?

Select one of the following options:
    1 -> Open your email on the projected screen.
    2 -> Freeze the screen on the lesson slide before
         opening your private inbox.
    3 -> Ask a student to come up and check it for you.
    4 -> Just minimize the window quickly. """

        q6 = """Question 6) A "Software Update" pop-up appears on
your school laptop claiming your "Firewall is Expired"
and asks for a credit card. Your move?

Select one of the following options:
    1 -> Pay the fee so you can keep working.
    2 -> Close the window and alert District IT; the
         school handles all security licensing.
    3 -> Restart the computer five times.
    4 -> Call the 1-800 number shown on the screen. """

        q7 = """Question 7) You notice a student's IEP (Individualized
Education Program) paperwork sitting on the copier in
the teacher's lounge. What do you do?

Select one of the following options:
    1 -> Leave it there for the owner to find.
    2 -> Put it in the regular paper recycling bin.
    3 -> Secure the document and hand it to the
         Special Education lead or the Principal.
    4 -> Post a photo of it in the staff group chat. """

        q8 = """Question 8) A student follows you on your personal,
private Instagram account. What is the most
professional response?

Select one of the following options:
    1 -> Follow them back to build a better bond.
    2 -> Do not accept the request and maintain
         professional boundaries on social media.
    3 -> Accept them but hide your stories from them.
    4 -> Send them a DM asking about their homework. """

        q9 = """Question 9) You need to share a large file containing
student grades with a colleague. How should you
transfer it?

Select one of the following options:
    1 -> Send it via an unencrypted personal email.
    2 -> Use the district's secure, approved cloud
         storage (like Google Drive for Education).
    3 -> Text a screenshot of the grades.
    4 -> Upload it to a public file-sharing site. """

        q10 = """Question 10) Why is it important to lock your
computer (Win+L) every time you leave your desk?

Select one of the following options:
    1 -> To save electricity and battery life.
    2 -> To prevent students or visitors from seeing
         private student records or changing grades.
    3 -> Because the IT department can track it.
    4 -> To make the monitor last longer. """

        # Dictionary Mapping
        questions = {
            "q1": [q1, 2, 0],
            "q2": [q2, 3, 0],
            "q3": [q3, 3, 0],
            "q4": [q4, 2, 0],
            "q5": [q5, 2, 0],
            "q6": [q6, 2, 0],
            "q7": [q7, 3, 0],
            "q8": [q8, 2, 0],
            "q9": [q9, 2, 0],
            "q10": [q10, 2, 0]
        }
        
        game_id = "Edina Public School"
        total_score = 0
    
    

    # LoGte all of the questionns lol
    for q_key in questions.keys():
        current_points = add_question_depedent(questions, q_key, game_id, total_score)
        total_score += current_points
        questions[q_key][2] = current_points
    # your score
    os.system("cls")
    if total_score == 10:
        match_status = 0
        while match_status == 0:
            print("Congradulations!")
            print(f"You scored: {total_score}/10")
            # choices
            navigate_ipt = input("Return to menu: y/n")
            if navigate_ipt == "y":
                match_status += 1
                main()
            elif navigate_ipt == "n":
                match_status += 1
                os.system("exit")
            else:
                match_status = 0
                navigate_ipt = input("Return to menu: y/n")
        
    elif total_score >= 7:
        match_status = 0
        while match_status == 0:
            print("Noice!")
            print(f"You scored: {total_score}/10")
            # choices
            navigate_ipt = input("Return to menu: y/n")
            if navigate_ipt == "y":
                match_status += 1
                main()
            elif navigate_ipt == "n":
                match_status += 1
                os.system("exit")
            else:
                match_status = 0
                navigate_ipt = input("Return to menu: y/n")
    else:
        print("Better luck next time!")
        print(f"You scored: {total_score}/10")
        navigate_ipt = input("Retry or Quit: r/q")
# load games
def games(gamemode, name) -> None:
    os.system("cls")
    if gamemode == "trivia":
        if name == "1":
            return_game_header = game_header("phishing", 0)    
            return_game_header
            load_questions(0)                        
        elif name == "2":
            return_game_header = game_header("malware", 1)    
            return_game_header
            load_questions(1) 
            print("malware")
        elif name == "3":
            return_game_header = game_header("ransomware", 2)    
            return_game_header
            load_questions(2) 
    elif gamemode == "simulator":
        if name == "1":            
            # Dave's Convenience
            return_game_header = game_header("Dave's Convenience", 3)    
            return_game_header
            load_questions(3)
        elif name == "2":
            # Sam's Urgent Care
            return_game_header = game_header("Sam's Urgent Care", 4)    
            return_game_header
            load_questions(4)
        elif name == "3":
            # Mary's Hosptial
            return_game_header = game_header("Mary's Hosptial", 5)    
            return_game_header
            load_questions(5)
        elif name == "4":
            # St Paul's Mental Health Facility
            return_game_header = game_header("St Paul's Mental Health Facility", 6)    
            return_game_header
            load_questions(6)
        elif name == "5":
            # Edina Public School
            return_game_header = game_header("Edina Public School", 7)    
            return_game_header
            load_questions(7)

        

def header(page) -> None:
    os.system("cls")
    print("Saadya's SAT -", page)
    print("==================================================")


def load_games(gamemode, x):
    if x == 0:
        # gamemode menu ui
        os.system("cls")
        header("Trivia Mode")
        # load the game options
        counter = 0
        for item in gamemode:
            counter+=1
            print(f"{counter})", item.capitalize(), "Quiz")
        select_game = input("Select: (1-3): ")
        games("trivia", select_game)
    elif x == 1:
        # gamemode menu ui
        header("Simulator Mode")
        # load the game options
        counter = 0
        for item in gamemode:
            counter+=1
            print(f"{counter})", item.capitalize(), "Simulation")
        select_game = input("Select: (1-5): ")
        games("simulator", select_game)



def load_play() -> None:
    games = {
        "trivia": ["phishing", "malware", "ransomware"],
        "simulator": ["Dave's Convenience",
                      "Sam's Urgent Care",
                      "Mary's Hosptial",
                      "St Paul's Mental Health Facility",
                      "Edina Public School"]

    }
    filter_menu_is_open = 0
    search_filters = {
        "gamemode": None,
        "difficulty": None
    }
    # select gamemode
    os.system("cls")
    header("Play")
    print("1) Trivia Mode")
    print("2) Simulator Mode")
    print("3) Exit (back to menu)")
    while(filter_menu_is_open == 0):
        select_gamemode = input("Select Gamemode: ")
        if select_gamemode == "1":
            filter_menu_is_open += 1
            search_filters["gamemode"] = "trivia"
        elif select_gamemode == "2":
            filter_menu_is_open +=2
            search_filters["gamemode"] = "simulator"
        elif select_gamemode == "3":
            filter_menu_is_open += 3 
            main()
        else:
            print("Please select a valid option from the menu.")    
    # print(filter_menu_is_open)
    if filter_menu_is_open == 1:
        if search_filters["gamemode"] == "trivia":
            # Get game options
            load_games(games["trivia"], 0)
    elif filter_menu_is_open == 2:
        if search_filters["gamemode"] == "simulator":
            load_games(games["simulator"], 1) 
        else:
            print("error")
    
def load_credits() -> None:
    os.system("cls")
    print("Created By Saadya Meegan")
    input("Return to menu (enter): ")
    main()
def load_help() -> None:
    os.system("cls")
    print("Read dude.")
    input("Return to menu (enter): ")
    main()
def load_patreon() -> None:
    print("Patreon")
    os.system("start https://patreon.com/AlexIsTripping77?utm_medium=unknown&utm_source=join_link&utm_campaign=creatorshare_creator&utm_content=copyLink")
    print("Opening patreon")
    load_menu = input("Would you like go back to the menu? (0-1): ")
    if load_menu == "0":
        main()
    elif load_menu == "1":
        os.system("exit")
def main() -> None:
    os.system("cls")
    menu_page_is_open = True
    # menu
    print("Saadya's SAT - Security Awareness Training Program")
    print("==================================================")
    print(" 1) Play")
    print(" 2) Credits")
    print(" 3) Help")
    print(" 4) Patreon")
    while menu_page_is_open == True:
        menu_selection = input("Select (1-4): ")
        if (menu_selection == "1"):
            menu_page_is_open = False
            load_play()     
        elif (menu_selection == "2"):
            menu_page_is_open = False
            load_credits()
        elif (menu_selection == "3"):
            menu_page_is_open = False
            load_help()
        elif (menu_selection == "4"):
            menu_page_is_open = False
            load_patreon()
        else:
            print("Please select a valid option from the menu.")
    
    
if __name__ == "__main__":
    main()