import os
text = "I set five alarms; my dreams held a meeting and voted to snooze all of them."
print(text)
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w').write(text)





