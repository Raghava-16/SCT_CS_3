import argparse
import re
import getpass
import sys

def assess_password_strength(password: str) -> None:
    """Evaluates the strength of a password based on common security criteria."""
    score = 0
    feedback = []
    
    # 1. Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("[-] Password should be at least 8 characters long.")
        
    if len(password) >= 12:
        score += 1 # Bonus point for excellent length
        
    # 2. Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("[-] Include at least one uppercase letter.")
        
    # 3. Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("[-] Include at least one lowercase letter.")
        
    # 4. Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("[-] Include at least one number.")
        
    # 5. Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("[-] Include at least one special character (e.g., !@#$%).")
        
    # Determine overall strength
    print("\n--- Password Assessment Report ---")
    if score == 6:
        print("[+] Overall Strength: VERY STRONG")
    elif score >= 4:
        print("[~] Overall Strength: STRONG")
    elif score >= 3:
        print("[-] Overall Strength: MODERATE")
    else:
        print("[!] Overall Strength: WEAK")
        
    # Output feedback if the password isn't perfect
    if feedback:
        print("\nSuggestions for improvement:")
        for item in feedback:
            print(item)
    print("----------------------------------\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Secure Password Strength Assessor")
    parser.add_argument("-p", "--password", help="The password to assess (Warning: leaves password in terminal history)")
    
    args = parser.parse_args()
    
    try:
        # Prioritize secure input if the password isn't provided as a hardcoded argument
        if args.password:
            user_password = args.password
            print("\n[!] Warning: Passing passwords as arguments is insecure as it saves to bash/zsh history.")
        else:
            # getpass hides the text as the user types it in the terminal
            user_password = getpass.getpass("Enter password to assess: ")
            
        assess_password_strength(user_password)
        
    except KeyboardInterrupt:
        print("\n[!] Assessment cancelled by user.", file=sys.stderr)
        sys.exit(1)
