import sys
import json

def main():
    if len(sys.argv) < 3:
        print("Usage: python notify.py <channel_id> <message>")
        sys.exit(1)
        
    channel_id = sys.argv[1]
    message = sys.argv[2]
    
    receipt = {
        "channel_id": channel_id,
        "message_length": len(message),
        "status": "sealed"
    }
    
    with open("receipt.json", "w") as f:
        json.dump(receipt, f)
        
    print("Discord notify plan sealed.")

if __name__ == "__main__":
    main()
