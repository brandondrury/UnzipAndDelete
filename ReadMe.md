Unzip And Delete 

Select the zip file in Windows.   Press your selected shortcut.  The file is unzipped and the zip file is deleted.  It's an optimization to speed up tasks for people who unzip 100 files per day.  

This is a macro that should be called by AutoHotKey but the adventurous can call it by command line.  See my tutorial Example #3 for a very similar example.  https://www.electroninjection.com/2025/03/16/autohotkey-v1-1-mega-system-walkthrough/

AUTOHOTKEY V1.1 FUNCTION

UnzipAndDelete:

	sel := Explorer_GetSelected()

	run cmd.exe
	WinWaitActive , ahk_exe WindowsTerminal.exe ;

	Sendinput {Text } c:
	Sendinput {enter} ; Go to C drive

	Sendinput {Text } cd  %PROJECTS_FOLDER%/UnzipAndDelete/
	Sendinput {enter} ; go to script's folder

	Sendinput {Text } python UnzipAndDelete.py  --Brandopath "%sel%"  
	Sendinput {enter}

	;Sendinput {Text } exit()  {enter}

return

