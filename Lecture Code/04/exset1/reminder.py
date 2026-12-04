# The "Auto-Texter" (Basic Void Function)
# This example shows how a function can "name" a repetitive action.
# Concept: You are organizing code into a "paragraph" that captures a complete thought.
# Board Tip: Draw a box around the def block to show it is "stored" and arrows from the function calls to show it "reusing" that block.

def send_reminder():
    print('--- SYSTEM ALERT ---')
    print('Please check your email.')
    print('--- END OF ALERT ---')

# The code above is stored, 
# but nothing happens until we call it
send_reminder()
print('Processing next user...')
send_reminder()
