def check_spam(message):
    # Convert input to lowercase for consistency
    message = message.lower()

    # List of common spam keywords used in AI classification
    spam_keywords = ["win", "free", "prize", "lottery", "cash", "click here", "subscribe", "gift"]

    # Search for keywords in the message
    is_spam = False
    for word in spam_keywords:
        if word in message:
            is_spam = True
            break

    # Final Classification
    if is_spam:
        return "🚨 SPAM DETECTED: This message looks suspicious."
    else:
        return "✅ HAM: This message is safe."

# --- Main Driver Code ---
print("--- SoftGrowTech AI Spam Filter ---")
print("(Type 'exit' to quit)")

while True:
    user_input = input("\nEnter message to scan: ")
    
    if user_input.lower() == 'exit':
        print("Exiting Detector...")
        break
        
    result = check_spam(user_input)
    print("Result:", result)