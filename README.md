# sd-flasher-lite

this is just a small script i was working on to automate flashing .img files to sd cards for my python course. 

### ⚠️ dont use this ⚠️
the script is currently broken and dangerous. there is a major bug in how it finds the sd card. if you have anything else plugged into usb (like a phone or a backup drive), the script might pick that instead.

### what happened
i ran this today (jan 13) while my note 8 was plugged in to charge. the script thought the phone was the sd card and started writing the image to it. it wiped the phone's security headers before it crashed. now the phone is stuck in a boot loop. project is on hold until i can figure out how to fix the device detection.

### requirements
- you need to run this as root/sudo or it wont work
- linux only for now
- python 3.8 or higher

### to-do (if i ever fix this)
- stop picking the wrong drive
- add a way to see the device name before it starts wiping stuff
- fix the buffer overflow error that makes the script close randomly
