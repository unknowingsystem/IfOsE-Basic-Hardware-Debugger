import os
import platform as pl

LOG_FILE_NAME = "ifose_log.IfOsELOG"


def log_yaz(metin):
	if isletim_sistemi == "Windows":
		os.system("echo " + metin + ">> " + LOG_FILE_NAME)
	else:
		os.system('echo "' + metin + '" >> ' + LOG_FILE_NAME)


def debug_calistir(komut):
	if isletim_sistemi == "Windows":
		os.system("(" + komut + ") > ifose_cmd_out.txt 2>&1 & type ifose_cmd_out.txt & type ifose_cmd_out.txt >> " + LOG_FILE_NAME + " & del ifose_cmd_out.txt")
	else:
		os.system("{ " + komut + "; } 2>&1 | tee -a " + LOG_FILE_NAME)


print("Welcome to IfOsE debug! Choose an option:\nNo 1: Microphone\nNo 2: Speaker\nNo 3: Camera\nNo 4: Stereo Mix\nNo 5: All\nNo 0: Exit")
isletim_sistemi = pl.system()
if isletim_sistemi == "Windows":
	os.system("echo ========================================>> " + LOG_FILE_NAME)
	os.system("echo IfOsE session>> " + LOG_FILE_NAME)
	os.system("echo Time: %DATE% %TIME%>> " + LOG_FILE_NAME)
	os.system("echo OS: Windows>> " + LOG_FILE_NAME)
	os.system("echo ========================================>> " + LOG_FILE_NAME)
else:
	os.system('echo "========================================" >> ' + LOG_FILE_NAME)
	os.system('echo "IfOsE session" >> ' + LOG_FILE_NAME)
	os.system('echo -n "Time: " >> ' + LOG_FILE_NAME + ' ; date >> ' + LOG_FILE_NAME)
	os.system('echo "OS: ' + isletim_sistemi + '" >> ' + LOG_FILE_NAME)
	os.system('echo "========================================" >> ' + LOG_FILE_NAME)
while True:
	inp = input("Enter a number: ")
	guvenli_inp = "".join(ch for ch in inp if ch.isalnum() or ch in " -_")
	log_yaz("Selected option: " + guvenli_inp)
	if inp == "1" or inp == "5":
		print("Starting microphone debug...")
		log_yaz("Starting microphone debug...")
		#break
		if isletim_sistemi == "Windows":
			debug_calistir(
	'echo === 1. MICROPHONE SCAN === '
	'& (powershell -Command "Get-PnpDevice -Class AudioEndpoint | Where-Object {$_.FriendlyName -match \'Mic|Mikrofon|Input\'} | Format-Table Status, FriendlyName -AutoSize" '
	'|| powershell -Command "Get-PnpDevice -Class AudioEndpoint | Format-Table Status, FriendlyName -AutoSize" '
	'|| wmic sounddev get name,status '
	'|| echo Could not list microphones) '
	'& echo === 2. RESTARTING AUDIO SERVICE (ADMIN) === '
	'& (powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList \'-Command Restart-Service Audiosrv -Force\'" '
	'|| (echo Permission denied, opening microphone permissions... & start ms-settings:privacy-microphone) '
	'|| control mmsys.cpl,,1)'
	)
		elif isletim_sistemi == "Linux":
			debug_calistir(
		'echo "=== 1. MICROPHONE SCAN ===" ; '
		'(arecord -l || pactl list short sources || wpctl status || echo "No microphone found") ; '
		'echo "=== 2. RESTARTING AUDIO SERVICE ===" ; '
		'(systemctl --user restart pipewire pipewire-pulse wireplumber '
		'|| (pulseaudio -k; pulseaudio --start) '
		'|| echo "Could not restart audio service") ; '
		'echo "=== 3. MICROPHONE VOLUME/MUTE STATUS ===" ; '
		'(wpctl get-volume @DEFAULT_AUDIO_SOURCE@ || pactl get-source-mute @DEFAULT_SOURCE@ || echo "Could not read volume level")'
	)
		elif isletim_sistemi == "Darwin":
			debug_calistir(
		'echo "=== 1. MICROPHONE SCAN ===" ; '
		'(system_profiler SPAudioDataType || echo "Could not list audio devices") ; '
		'echo "=== 2. RESTARTING AUDIO SERVICE ===" ; '
		'(sudo killall coreaudiod '
		'|| open "x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone" '
		'|| open "x-apple.systempreferences:com.apple.Sound-Settings.extension")'
	)
		else:
			print("Unsupported operating system.")
			log_yaz("Unsupported operating system.")
			os.system("pause")
	if inp == "2" or inp == "5":
		print("Starting speaker debug...")
		log_yaz("Starting speaker debug...")
		#break
		if isletim_sistemi == "Windows":
			debug_calistir(
	'echo === 1. SPEAKER SCAN === '
	'& (powershell -Command "Get-PnpDevice -Class AudioEndpoint | Where-Object {$_.FriendlyName -match \'Speaker|Hoparlor|Headphone|Kulaklik|Output\'} | Format-Table Status, FriendlyName -AutoSize" '
	'|| powershell -Command "Get-PnpDevice -Class AudioEndpoint | Format-Table Status, FriendlyName -AutoSize") '
	'& echo === 2. PLAYING TEST SOUND === '
	'& (powershell -Command "[console]::beep(800, 600)" || echo Could not play test sound) '
	'& echo === 3. AUDIO SERVICE / SETTINGS === '
	'& (sc query Audiosrv | find "RUNNING" '
	'|| powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList \'-Command Restart-Service Audiosrv -Force\'" '
	'|| start ms-settings:sound '
	'|| control mmsys.cpl,,0)'
	)
		elif isletim_sistemi == "Linux":
			debug_calistir(
	'echo "=== 1. SPEAKER SCAN ===" ; '
	'(aplay -l || pactl list short sinks || wpctl status || echo "No speaker found") ; '
	'echo "=== 2. VOLUME / MUTE STATUS ===" ; '
	'(wpctl get-volume @DEFAULT_AUDIO_SINK@ || pactl get-sink-mute @DEFAULT_SINK@ || echo "Could not read volume") ; '
	'echo "=== 3. PLAYING TEST SOUND ===" ; '
	'(speaker-test -t sine -f 600 -l 1 || paplay /usr/share/sounds/freedesktop/stereo/complete.oga || echo "Could not play test sound")'
)
		elif isletim_sistemi == "Darwin":
			debug_calistir(
	'echo "=== 1. SPEAKER SCAN ===" ; '
	'(system_profiler SPAudioDataType || echo "Could not list devices") ; '
	'echo "=== 2. PLAYING TEST SOUND ===" ; '
	'(afplay /System/Library/Sounds/Ping.aiff || say "Test" || echo "Could not play test sound")'
)
		else:
			print("Unsupported operating system.")
			log_yaz("Unsupported operating system.")
			os.system("pause")
	
	if inp == "3" or inp == "5":
		print("Starting camera debug...")
		log_yaz("Starting camera debug...")
		#break
		if isletim_sistemi == "Windows":
			debug_calistir(
	'echo === 1. CAMERA SCAN === '
	'& (powershell -Command "Get-PnpDevice -Class Camera, Image | Format-Table Status, FriendlyName -AutoSize" '
	'|| wmic path Win32_PnPEntity where "Caption like \'%Camera%\' or Caption like \'%Webcam%\'" get Caption,Status '
	'|| echo No camera found) '
	'& echo === 2. CAMERA SERVICE AND PERMISSIONS === '
	'& (powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList \'-Command Restart-Service FrameServer -Force\'" '
	'|| (echo Permission denied, opening camera settings... & start ms-settings:privacy-webcam)) '
	'& echo === 3. OPENING CAMERA TEST APP === '
	'& (start microsoft.windows.camera: || start ms-settings:privacy-webcam)'
)
		elif isletim_sistemi == "Linux":
			debug_calistir(
	'echo "=== 1. CAMERA SCAN ===" ; '
	'(v4l2-ctl --list-devices || ls -l /dev/video* || lsusb | grep -iE "cam|video|webcam" || echo "No camera found") ; '
	'echo "=== 2. DRIVER (uvcvideo) CHECK ===" ; '
	'(lsmod | grep uvcvideo || echo "uvcvideo driver is not loaded") ; '
	'echo "=== 3. CHECKING IF ANOTHER PROGRAM IS USING THE CAMERA ===" ; '
	'(fuser -v /dev/video0 2>&1 || echo "No other program is using the camera")'
)
		elif isletim_sistemi == "Darwin":
			debug_calistir(
	'echo "=== 1. CAMERA SCAN ===" ; '
	'(system_profiler SPCameraDataType || echo "No camera found") ; '
	'echo "=== 2. CAMERA SERVICE / PERMISSIONS ===" ; '
	'(sudo killall VDCAssistant AppleCameraAssistant '
	'|| open "x-apple.systempreferences:com.apple.preference.security?Privacy_Camera")'
)
		else:
			print("Unsupported operating system.")
			log_yaz("Unsupported operating system.")
			os.system("pause")
	if inp == "4" or inp == "5":
		print("Starting Stereo Mix debug...")
		log_yaz("Starting Stereo Mix debug...")
		#break
		if isletim_sistemi == "Windows":
			debug_calistir("""echo === STEREO MIX DEBUG === & powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList '-Command Get-PnpDevice -Class AudioEndpoint | Where-Object FriendlyName -match Stereo | Enable-PnpDevice -Confirm:$false; Restart-Service Audiosrv -Force'" || control mmsys.cpl,,1 || start ms-settings:sound""")
		elif isletim_sistemi == "Linux":
			debug_calistir("(wpctl set-mute @DEFAULT_AUDIO_SOURCE@ 0 || pactl set-source-mute @DEFAULT_SOURCE@ 0) && (systemctl --user restart pipewire pipewire-pulse wireplumber || (pulseaudio -k; pulseaudio --start)) || echo \"Automatic repair failed\"")
			#os.system("echo === STEREO MIX DEBUG === ; systemctl --sr.Microphone.list_microphone_names()user restart pipewire pipewire-pulse wireplumber && (wpctl set-mute @DEFAULT_AUDIO_SOURCE@ 0 || pactl set-source-mute @DEFAULT_SOURCE@ 0) || echo "Automatic repair failed"")
		elif isletim_sistemi == "Darwin":
			debug_calistir("echo === STEREO MIX DEBUG === ; sudo killall coreaudiod || open \"x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone\" || open \"x-apple.systempreferences:com.apple.Sound-Settings.extension\"")
	elif inp not in ["1", "2", "3", "4", "5", "0"]:
		print("Invalid option!")
		log_yaz("Invalid option!")
		os.system("pause")
		

	if inp == "0":
		print("Exiting...")
		log_yaz("Exiting...")
		os._exit(0)
	
