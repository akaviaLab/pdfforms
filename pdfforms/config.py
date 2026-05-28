import os
import pathlib
import platform

global PDFTK_COMMAND

if platform.system() == 'Windows':
    PDFTK_COMMAND = pathlib.Path(os.environ['PROGRAMFILES(X86)'], 'PDFtk', 'bin', 'pdftk.exe')
else:
    PDFTK_COMMAND = 'pdftk'