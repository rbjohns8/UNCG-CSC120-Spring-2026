# Advanced Parsing (The Double Split)
# In the slides we used split() to grab email domains. You can use this similar logic to parse a simple log entry or a timestamp, which is a common task in data processing.

# A common log format: "Level: Timestamp: Message"
log_entry = "ERROR: 2026-03-18 11:59:08: Database connection failed"

# First split: Get the main parts
parts = log_entry.split(': ')
level = parts[0]
timestamp = parts[1]

# Second split: Extract just the year from the timestamp
time_pieces = timestamp.split('-') # 
year = time_pieces[0]

print('Alert Level:', level)
print('Incident Year:', year)
