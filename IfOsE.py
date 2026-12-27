import os
import sys
import platform as pl
import subprocess
from datetime import datetime

LOG_FILE_NAME = "ifose_log.IfOsELOG"


def app_dir():
	if getattr(sys, "frozen", False):
		return os.path.dirname(os.path.abspath(sys.executable))
	return os.path.dirname(os.path.abspath(__file__))


def log_path():
	return os.path.join(app_dir(), LOG_FILE_NAME)


def append_log(text):
	try:
		with open(log_path(), "a", encoding="utf-8", errors="replace") as log_file:
			log_file.write(text)
			if text and not text.endswith("\n"):
				log_file.write("\n")
	except OSError as error:
		print("Could not write log file:", error)


def run_logged(command, title):
	append_log("\n--- " + title + " ---\n")
	output_lines = []
	try:
		process = subprocess.Popen(
			command,
			shell=True,
			stdout=subprocess.PIPE,
			stderr=subprocess.STDOUT,
			text=True,
			errors="replace",
			bufsize=1,
		)
		if process.stdout is not None:
			for line in process.stdout:
				print(line, end="")
				output_lines.append(line)
		exit_code = process.wait()
	except OSError as error:
		message = "Could not run debug command: " + str(error)
		print(message)
		output_lines.append(message + "\n")
		exit_code = 1
	append_log("".join(output_lines))
	append_log("[exit code: " + str(exit_code) + "]\n")
	return exit_code


print("Welcome to IfOsE debug! Choose an option:\nNo 1: Microphone\nNo 2: Speaker\nNo 3: Camera\nNo 4: Stereo Mix\nNo 5: All\nNo 0: Exit")
isletim_sistemi = pl.system()
append_log("\n========================================\n")
append_log("IfOsE session\n")
append_log("Time: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
append_log("OS: " + isletim_sistemi + "\n")
append_log("Log file: " + log_path() + "\n")
append_log("========================================\n")
while True:
	inp = input("Enter a number: ")
	append_log("Selected option: " + inp + "\n")
	if inp == "1" or inp == "5":
		print("Starting microphone debug...")
		append_log("Starting microphone debug...\n")
		#break
		if isletim_sistemi == "Windows":
			run_logged(
	'echo === 1. MICROPHONE SCAN === '
	'& (powershell -Command "Get-PnpDevice -Class AudioEndpoint | Where-Object {$_.FriendlyName -match \'Mic|Mikrofon|Input\'} | Format-Table Status, FriendlyName -AutoSize" '
	'|| powershell -Command "Get-PnpDevice -Class AudioEndpoint | Format-Table Status, FriendlyName -AutoSize" '
	'|| wmic sounddev get name,status '
	'|| echo Could not list microphones) '
	'& echo === 2. RESTARTING AUDIO SERVICE (ADMIN) === '
	'& (powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList \'-Command Restart-Service Audiosrv -Force\'" '
	'|| (echo Permission denied, opening microphone permissions... & start ms-settings:privacy-microphone) '
	'|| control mmsys.cpl,,1)',
				"Microphone debug (Windows)",
	)
		elif isletim_sistemi == "Linux":
			run_logged(
		'echo "=== 1. MICROPHONE SCAN ===" ; '
		'(arecord -l || pactl list short sources || wpctl status || echo "No microphone found") ; '
		'echo "=== 2. RESTARTING AUDIO SERVICE ===" ; '
		'(systemctl --user restart pipewire pipewire-pulse wireplumber '
		'|| (pulseaudio -k; pulseaudio --start) '
		'|| echo "Could not restart audio service") ; '
		'echo "=== 3. MICROPHONE VOLUME/MUTE STATUS ===" ; '
		'(wpctl get-volume @DEFAULT_AUDIO_SOURCE@ || pactl get-source-mute @DEFAULT_SOURCE@ || echo "Could not read volume level")',
				"Microphone debug (Linux)",
	)
		elif isletim_sistemi == "Darwin":
			run_logged(
		'echo "=== 1. MICROPHONE SCAN ===" ; '
		'(system_profiler SPAudioDataType || echo "Could not list audio devices") ; '
		'echo "=== 2. RESTARTING AUDIO SERVICE ===" ; '
		'(sudo killall coreaudiod '
		'|| open "x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone" '
		'|| open "x-apple.systempreferences:com.apple.Sound-Settings.extension")',
				"Microphone debug (Darwin)",
	)
		else:
			print("Unsupported operating system.")
			append_log("Unsupported operating system.\n")
			os.system("pause")
	if inp == "2" or inp == "5":
		print("Starting speaker debug...")
		append_log("Starting speaker debug...\n")
		#break
		if isletim_sistemi == "Windows":
			run_logged(
	'echo === 1. SPEAKER SCAN === '
	'& (powershell -Command "Get-PnpDevice -Class AudioEndpoint | Where-Object {$_.FriendlyName -match \'Speaker|Hoparlor|Headphone|Kulaklik|Output\'} | Format-Table Status, FriendlyName -AutoSize" '
	'|| powershell -Command "Get-PnpDevice -Class AudioEndpoint | Format-Table Status, FriendlyName -AutoSize") '
	'& echo === 2. PLAYING TEST SOUND === '
	'& (powershell -Command "[console]::beep(800, 600)" || echo Could not play test sound) '
	'& echo === 3. AUDIO SERVICE / SETTINGS === '
	'& (sc query Audiosrv | find "RUNNING" '
	'|| powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList \'-Command Restart-Service Audiosrv -Force\'" '
	'|| start ms-settings:sound '
	'|| control mmsys.cpl,,0)',
				"Speaker debug (Windows)",
	)
		elif isletim_sistemi == "Linux":
			run_logged(
	'echo "=== 1. SPEAKER SCAN ===" ; '
	'(aplay -l || pactl list short sinks || wpctl status || echo "No speaker found") ; '
	'echo "=== 2. VOLUME / MUTE STATUS ===" ; '
	'(wpctl get-volume @DEFAULT_AUDIO_SINK@ || pactl get-sink-mute @DEFAULT_SINK@ || echo "Could not read volume") ; '
	'echo "=== 3. PLAYING TEST SOUND ===" ; '
	'(speaker-test -t sine -f 600 -l 1 || paplay /usr/share/sounds/freedesktop/stereo/complete.oga || echo "Could not play test sound")',
				"Speaker debug (Linux)",
	)
		elif isletim_sistemi == "Darwin":
			run_logged(
	'echo "=== 1. SPEAKER SCAN ===" ; '
	'(system_profiler SPAudioDataType || echo "Could not list devices") ; '
	'echo "=== 2. PLAYING TEST SOUND ===" ; '
	'(afplay /System/Library/Sounds/Ping.aiff || say "Test" || echo "Could not play test sound")',
				"Speaker debug (Darwin)",
	)
		else:
			print("Unsupported operating system.")
			append_log("Unsupported operating system.\n")
			os.system("pause")
	
	if inp == "3" or inp == "5":
		print("Starting camera debug...")
		append_log("Starting camera debug...\n")
		#break
		if isletim_sistemi == "Windows":
			run_logged(
	'echo === 1. CAMERA SCAN === '
	'& (powershell -Command "Get-PnpDevice -Class Camera, Image | Format-Table Status, FriendlyName -AutoSize" '
	'|| wmic path Win32_PnPEntity where "Caption like \'%Camera%\' or Caption like \'%Webcam%\'" get Caption,Status '
	'|| echo No camera found) '
	'& echo === 2. CAMERA SERVICE AND PERMISSIONS === '
	'& (powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList \'-Command Restart-Service FrameServer -Force\'" '
	'|| (echo Permission denied, opening camera settings... & start ms-settings:privacy-webcam)) '
	'& echo === 3. OPENING CAMERA TEST APP === '
	'& (start microsoft.windows.camera: || start ms-settings:privacy-webcam)',
				"Camera debug (Windows)",
	)
		elif isletim_sistemi == "Linux":
			run_logged(
	'echo "=== 1. CAMERA SCAN ===" ; '
	'(v4l2-ctl --list-devices || ls -l /dev/video* || lsusb | grep -iE "cam|video|webcam" || echo "No camera found") ; '
	'echo "=== 2. DRIVER (uvcvideo) CHECK ===" ; '
	'(lsmod | grep uvcvideo || echo "uvcvideo driver is not loaded") ; '
	'echo "=== 3. CHECKING IF ANOTHER PROGRAM IS USING THE CAMERA ===" ; '
	'(fuser -v /dev/video0 2>&1 || echo "No other program is using the camera")',
				"Camera debug (Linux)",
	)
		elif isletim_sistemi == "Darwin":
			run_logged(
	'echo "=== 1. CAMERA SCAN ===" ; '
	'(system_profiler SPCameraDataType || echo "No camera found") ; '
	'echo "=== 2. CAMERA SERVICE / PERMISSIONS ===" ; '
	'(sudo killall VDCAssistant AppleCameraAssistant '
	'|| open "x-apple.systempreferences:com.apple.preference.security?Privacy_Camera")',
				"Camera debug (Darwin)",
	)
		else:
			print("Unsupported operating system.")
			append_log("Unsupported operating system.\n")
			os.system("pause")
	if inp == "4" or inp == "5":
		print("Starting Stereo Mix debug...")
		append_log("Starting Stereo Mix debug...\n")
		#break
		if isletim_sistemi == "Windows":
			run_logged("""echo === STEREO MIX DEBUG === & powershell -Command "Start-Process powershell -Verb RunAs -Wait -ArgumentList '-Command Get-PnpDevice -Class AudioEndpoint | Where-Object FriendlyName -match Stereo | Enable-PnpDevice -Confirm:$false; Restart-Service Audiosrv -Force'" || control mmsys.cpl,,1 || start ms-settings:sound""", "Stereo Mix debug (Windows)")
		elif isletim_sistemi == "Linux":
			run_logged("(wpctl set-mute @DEFAULT_AUDIO_SOURCE@ 0 || pactl set-source-mute @DEFAULT_SOURCE@ 0) && (systemctl --user restart pipewire pipewire-pulse wireplumber || (pulseaudio -k; pulseaudio --start)) || echo \"Automatic repair failed\"", "Stereo Mix debug (Linux)")
			#os.system("echo === STEREO MIX DEBUG === ; systemctl --sr.Microphone.list_microphone_names()user restart pipewire pipewire-pulse wireplumber && (wpctl set-mute @DEFAULT_AUDIO_SOURCE@ 0 || pactl set-source-mute @DEFAULT_SOURCE@ 0) || echo "Automatic repair failed"")
		elif isletim_sistemi == "Darwin":
			run_logged("echo === STEREO MIX DEBUG === ; sudo killall coreaudiod || open \"x-apple.systempreferences:com.apple.preference.security?Privacy_Microphone\" || open \"x-apple.systempreferences:com.apple.Sound-Settings.extension\"", "Stereo Mix debug (Darwin)")
	elif inp not in ["1", "2", "3", "4", "5", "0"]:
		print("Invalid option!")
		append_log("Invalid option!\n")
		os.system("pause")
		

	if inp == "0":
		print("Exiting...")
		append_log("Exiting...\n")
		os._exit(0)
	
