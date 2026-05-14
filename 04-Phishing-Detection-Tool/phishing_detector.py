import email

def analyze_email_file(file_path):
    with open(file_path, 'r') as f:
        msg = email.message_from_file(f)
    
    from_header = msg.get('From', '')
    return_path = msg.get('Return-Path', '')
    
    print(f"[*] Analyzing: {file_path}")
    print(f"[+] From: {from_header}")
    print(f"[+] Return-Path: {return_path}")
    
    # Extract domains
    from_domain = from_header.split('@')[-1].strip('>')
    return_path_domain = return_path.split('@')[-1].strip('>')
    
    # Logic: If domains don't match, it's highly suspicious
    if from_domain.lower() != return_path_domain.lower():
        print("[!!!] PHISHING ALERT: Domain Mismatch!")
        print(f"ALERT: Sender claims to be from {from_domain}, but Return-Path is {return_path_domain}")
    else:
        print("[*] Domain check passed.")

analyze_email_file('phish_test.eml')