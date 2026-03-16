# UnzipForFab3k.py   V0.90

# Macro to unzip a file, delete the .zip.  
#Delete the xyrs file in the unzipped folder and copy the path of the unzipped file to the clipboard for use in loading Gerbers into Fab3k.  
#Maybe the macro can select Fab3k too.  This script would be useful for CQR and RFQ Packet tickets…. And Update tickets that require editing.
#https://www.autohotkey.com/boards/viewtopic.php?t=76992








try: 
	import os, sys
except:
	print ("os, sys  library is not installed")
	exit()
	

try: 
	from pathlib import Path
except:
	print ("  library is not installed")
	exit()
	

try: 
	import argparse
except:
	print ("argparse  library is not installed")
	exit()
	

try: 
	import glob, shutil, sys
except:
	print ("glob, shutil, sys  library is not installed")
	exit()
	
try: 
	from zipfile import ZipFile
except:
	print ("zipfile  library is not installed")
	exit()
	



debug = 0


def addToClipBoard(text):
    command = 'echo ' + text.strip() + '| clip'
    os.system(command)


def log(message):
	if debug==1:
		print(message)


# GET Arguments using command line
parser = argparse.ArgumentParser(description='For blog.codeonion.com my visitors!')
parser.add_argument("--Brandopath", required=True, type=str, help="Please pass a value into --URL")
args = parser.parse_args()

File = args.Brandopath
log("File")
log(File)

def DirectoryCheckAndMake(DirectoryOfInterest):
	DirectoryDetect = os.path.isdir(DirectoryOfInterest)
	if DirectoryDetect == False :   #Make it		
		os.mkdir(DirectoryOfInterest)


def move_file(source, destination):
	dest = shutil.move(source, destination)
	log ("Source: ", source)
	log ("Destination: ", destination)


CurrentDirectory = os.path.dirname(File)
os.chdir(CurrentDirectory)
message = CurrentDirectory + " is CurrentDirectory"
log(message)

FileName = os.path.basename(File)
message = FileName + " is FileName"
log(message)

split_tup = []
split_tup = os.path.splitext(FileName)
FileExtension = split_tup[1]
FileNameBase = split_tup[0]

message = FileNameBase +  " is the FileNameBase"
log (message)


print("")
print("")
print("")
print("")

delete_it = 0
#Unzip the File
with ZipFile(FileName, 'r') as zipObj:

	try:
	   # Extract all the contents of zip file in current directory
	   zipObj.extractall(FileNameBase)
	   print('Unzip successfully completed') 
	   delete_it = 1
	   
	except:
		print("--------- ERROR ------------")
		print("Warning:  Unzip Failure")
		print("There is a problem.  Delete the unzipped folder created by this script and manually unzip the file in Windows.")


if delete_it == 1:
	os.remove(File)
#thing = input("Press any key to close")


